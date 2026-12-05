# Матрицы и системы уравнений — 1

Матрицы и системы уравнений — библиотека cglm.

[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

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

| Аргументы | Назначение и использование |
| --- | --- |
| `m`, `mat`, `src`, `m1`, `m2` | Матрицы cglm хранят столбцы: `matCxR` содержит C столбцов по R элементов. При умножении `m1 × m2` число столбцов первой совпадает с числом строк второй. |
| `dest` | Место для результата соответствующего размера. `glms_*` возвращает матрицу-структуру значением; транспонирование без отдельного назначения меняет исходную квадратную матрицу. |
| `v`, `s` | `v` — входной вектор, `s` — скаляр масштаба; `last` дополняет vec3 четвёртым компонентом при умножении на mat4. |
| `mats`, `count` | Массив матриц и число матриц для пакетной инициализации или последовательного умножения. |
| `col1`, `col2`, `row1`, `row2` | Индексы переставляемых столбцов или строк, начиная с нуля. |
| `r`, `c` | В `rmc` — входные векторы строки и столбца: возвращается скаляр `r × m × c`. |

- [`math\linear\glm_mat2_copy`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24471) — Скопировать `mat2 mat` в `mat2 dest`.
- [`math\linear\glm_mat2_det`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24484)
- [`math\linear\glm_mat2_identity`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24496) — Сделать матрицу `mat2 m` единичной.
- [`math\linear\glm_mat2_identity_array`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24508) — Сделать единичной каждую матрицу массива `mat2 mats`.
- [`math\linear\glm_mat2_inv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24521) — Вычислить обратную матрицу `mat2 mat` и сохранить в `mat2 dest`.
- [`math\linear\glm_mat2_make`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24534) — Создать `mat2 dest` из данных по указателю `src`.
- [`math\linear\glm_mat2_mul`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24547) — Умножить `mat2 m1` на `mat2 m2` и сохранить в `mat2 dest`.
- [`math\linear\glm_mat2_mulv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24561) — Умножить `mat2 m` на `vec2 v` и сохранить в `vec2 dest`.
- [`math\linear\glm_mat2_print`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24575)
- [`math\linear\glm_mat2_rmc`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24588) — Вычислить `R * M * C`, где `R` — вектор-строка, `M` — матрица, `C` — вектор-столбец.
- [`math\linear\glm_mat2_scale`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24602) — Умножить `mat2 m` на скаляр `s`.
- [`math\linear\glm_mat2_swap_col`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24615) — Поменять местами два столбца `mat2 mat` в той же матрице.
- [`math\linear\glm_mat2_swap_row`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24629) — Поменять местами две строки `mat2 mat` в той же матрице.
- [`math\linear\glm_mat2_trace`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24643) — Получить след матрицы.
- [`math\linear\glm_mat2_transpose`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24655) — Транспонировать `mat2 m` в той же матрице.
- [`math\linear\glm_mat2_transpose_to`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24667) — Транспонировать `mat2 mat` в `mat2 dest`.
- [`math\linear\glm_mat2_zero`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24680) — Обнулить `mat2 m`.
- [`math\linear\glmc_mat2_copy`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34895)
- [`math\linear\glmc_mat2_det`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34908)
- [`math\linear\glmc_mat2_identity`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34920)
- [`math\linear\glmc_mat2_identity_array`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34932)
- [`math\linear\glmc_mat2_inv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34945)
- [`math\linear\glmc_mat2_make`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34958)
- [`math\linear\glmc_mat2_mul`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34971)
- [`math\linear\glmc_mat2_mulv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34985)
- [`math\linear\glmc_mat2_rmc`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34999)
- [`math\linear\glmc_mat2_scale`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35013)
- [`math\linear\glmc_mat2_swap_col`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35026)
- [`math\linear\glmc_mat2_swap_row`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35040)
- [`math\linear\glmc_mat2_trace`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35054)
- [`math\linear\glmc_mat2_transpose`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35066)
- [`math\linear\glmc_mat2_transpose_to`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35078)
- [`math\linear\glmc_mat2_zero`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35091)
- [`math\linear\glms_mat2_`](../../docs/core_catalog/bindings/extras_cglm.lm3#L44751)
- [`math\linear\glms_mat2_det`](../../docs/core_catalog/bindings/extras_cglm.lm3#L44763)
- [`math\linear\glms_mat2_identity`](../../docs/core_catalog/bindings/extras_cglm.lm3#L44775)
- [`math\linear\glms_mat2_identity_array`](../../docs/core_catalog/bindings/extras_cglm.lm3#L44786)
- [`math\linear\glms_mat2_inv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L44799)
- [`math\linear\glms_mat2_make`](../../docs/core_catalog/bindings/extras_cglm.lm3#L44811)
- [`math\linear\glms_mat2_mul`](../../docs/core_catalog/bindings/extras_cglm.lm3#L44823)
- [`math\linear\glms_mat2_mulv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L44836)
- [`math\linear\glms_mat2_rmc`](../../docs/core_catalog/bindings/extras_cglm.lm3#L44849)
- [`math\linear\glms_mat2_scale`](../../docs/core_catalog/bindings/extras_cglm.lm3#L44863)
- [`math\linear\glms_mat2_swap_col`](../../docs/core_catalog/bindings/extras_cglm.lm3#L44876)
- [`math\linear\glms_mat2_swap_row`](../../docs/core_catalog/bindings/extras_cglm.lm3#L44890)
- [`math\linear\glms_mat2_trace`](../../docs/core_catalog/bindings/extras_cglm.lm3#L44904)
- [`math\linear\glms_mat2_transpose`](../../docs/core_catalog/bindings/extras_cglm.lm3#L44916)
- [`math\linear\glms_mat2_zero`](../../docs/core_catalog/bindings/extras_cglm.lm3#L44928)


<a id="family-rectangular"></a>
### Прямоугольные матрицы

| Аргументы | Назначение и использование |
| --- | --- |
| `m`, `src`, `m1`, `m2` | Матрицы cglm хранят столбцы: `matCxR` содержит C столбцов по R элементов. При умножении `m1 × m2` число столбцов первой совпадает с числом строк второй. |
| `dest` | Место для результата соответствующего размера. `glms_*` возвращает матрицу-структуру значением; транспонирование без отдельного назначения меняет исходную квадратную матрицу. |
| `v`, `s` | `v` — входной вектор, `s` — скаляр масштаба; `last` дополняет vec3 четвёртым компонентом при умножении на mat4. |

- [`math\linear\glm_mat2x3_copy`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24692) — Скопировать `mat2x3 src` в `mat2x3 dest`.
- [`math\linear\glm_mat2x3_make`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24705) — Создать `mat2x3 dest` из данных по указателю `src`.
- [`math\linear\glm_mat2x3_mul`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24718) — Умножить `mat2x3 m1` на `mat3x2 m2` и сохранить в `mat3 dest`.
- [`math\linear\glm_mat2x3_mulv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24732) — Умножить `mat2x3 m` на `vec2 v` и сохранить в `vec3 dest`.
- [`math\linear\glm_mat2x3_scale`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24746) — Умножить `mat2x3 m` на скаляр `s`.
- [`math\linear\glm_mat2x3_transpose`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24759) — Транспонировать `mat2x3 src` в `mat3x2 dest`.
- [`math\linear\glm_mat2x3_zero`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24772) — Обнулить `mat2x3 m`.
- [`math\linear\glm_mat2x4_copy`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24784) — Скопировать `mat2x4 src` в `mat2x4 dest`.
- [`math\linear\glm_mat2x4_make`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24797) — Создать `mat2x4 dest` из данных по указателю `src`.
- [`math\linear\glm_mat2x4_mul`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24810) — Умножить `mat2x4 m1` на `mat4x2 m2` и сохранить в `mat4 dest`.
- [`math\linear\glm_mat2x4_mulv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24824) — Умножить `mat2x4 m` на `vec2 v` и сохранить в `vec4 dest`.
- [`math\linear\glm_mat2x4_scale`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24838) — Умножить `mat2x4 m` на скаляр `s`.
- [`math\linear\glm_mat2x4_transpose`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24851) — Транспонировать `mat2x4 src` в `mat4x2 dest`.
- [`math\linear\glm_mat2x4_zero`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24864) — Обнулить `mat2x4 m`.
- [`math\linear\glm_mat3x2_copy`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25139) — Скопировать `mat3x2 src` в `mat3x2 dest`.
- [`math\linear\glm_mat3x2_make`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25152) — Создать `mat3x2 dest` из данных по указателю `src`.
- [`math\linear\glm_mat3x2_mul`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25165) — Умножить `mat3x2 m1` на `mat2x3 m2` и сохранить в `mat2 dest`.
- [`math\linear\glm_mat3x2_mulv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25179) — Умножить `mat3x2 m` на `vec3 v` и сохранить в `vec2 dest`.
- [`math\linear\glm_mat3x2_scale`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25193) — Умножить `mat3x2 m` на скаляр `s`.
- [`math\linear\glm_mat3x2_transpose`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25206) — Транспонировать `mat3x2 src` в `mat2x3 dest`.
- [`math\linear\glm_mat3x2_zero`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25219) — Обнулить `mat3x2 m`.
- [`math\linear\glm_mat3x4_copy`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25231) — Скопировать `mat3x4 src` в `mat3x4 dest`.
- [`math\linear\glm_mat3x4_make`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25244) — Создать `mat3x4 dest` из данных по указателю `src`.
- [`math\linear\glm_mat3x4_mul`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25257) — Умножить `mat3x4 m1` на `mat4x3 m2` и сохранить в `mat4 dest`.
- [`math\linear\glm_mat3x4_mulv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25271) — Умножить `mat3x4 m` на `vec3 v` и сохранить в `vec4 dest`.
- [`math\linear\glm_mat3x4_scale`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25285) — Умножить `mat3x4 m` на скаляр `s`.
- [`math\linear\glm_mat3x4_transpose`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25298) — Транспонировать `mat3x4 src` в `mat4x3 dest`.
- [`math\linear\glm_mat3x4_zero`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25311) — Обнулить `mat3x4 m`.
- [`math\linear\glm_mat4x2_copy`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25705) — Скопировать `mat4x2 src` в `mat4x2 dest`.
- [`math\linear\glm_mat4x2_make`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25718) — Создать `mat4x2 dest` из данных по указателю `src`.
- [`math\linear\glm_mat4x2_mul`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25731) — Умножить `mat4x2 m1` на `mat2x4 m2` и сохранить в `mat2 dest`.
- [`math\linear\glm_mat4x2_mulv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25745) — Умножить `mat4x2 m` на `vec4 v` и сохранить в `vec2 dest`.
- [`math\linear\glm_mat4x2_scale`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25759) — Умножить `mat4x2 m` на скаляр `s`.
- [`math\linear\glm_mat4x2_transpose`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25772) — Транспонировать `mat4x2 src` в `mat2x4 dest`.
- [`math\linear\glm_mat4x2_zero`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25785) — Обнулить `mat4x2 m`.
- [`math\linear\glm_mat4x3_copy`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25797) — Скопировать `mat4x3 src` в `mat4x3 dest`.
- [`math\linear\glm_mat4x3_make`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25810) — Создать `mat4x3 dest` из данных по указателю `src`.
- [`math\linear\glm_mat4x3_mul`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25823) — Умножить `mat4x3 m1` на `mat3x4 m2` и сохранить в `mat3 dest`.
- [`math\linear\glm_mat4x3_mulv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25837) — Умножить `mat4x3 m` на `vec4 v` и сохранить в `vec3 dest`.
- [`math\linear\glm_mat4x3_scale`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25851) — Умножить `mat4x3 m` на скаляр `s`.
- [`math\linear\glm_mat4x3_transpose`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25864) — Транспонировать `mat4x3 src` в `mat3x4 dest`.
- [`math\linear\glm_mat4x3_zero`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25877) — Обнулить `mat4x3 m`.
- [`math\linear\glmc_mat2x3_copy`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35103)
- [`math\linear\glmc_mat2x3_make`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35116)
- [`math\linear\glmc_mat2x3_mul`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35129)
- [`math\linear\glmc_mat2x3_mulv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35143)
- [`math\linear\glmc_mat2x3_scale`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35157)
- [`math\linear\glmc_mat2x3_transpose`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35170)
- [`math\linear\glmc_mat2x3_zero`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35183)
- [`math\linear\glmc_mat2x4_copy`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35195)
- [`math\linear\glmc_mat2x4_make`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35208)
- [`math\linear\glmc_mat2x4_mul`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35221)
- [`math\linear\glmc_mat2x4_mulv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35235)
- [`math\linear\glmc_mat2x4_scale`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35249)
- [`math\linear\glmc_mat2x4_transpose`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35262)
- [`math\linear\glmc_mat2x4_zero`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35275)
- [`math\linear\glmc_mat3x2_copy`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35538)
- [`math\linear\glmc_mat3x2_make`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35551)
- [`math\linear\glmc_mat3x2_mul`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35564)
- [`math\linear\glmc_mat3x2_mulv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35578)
- [`math\linear\glmc_mat3x2_scale`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35592)
- [`math\linear\glmc_mat3x2_transpose`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35605)
- [`math\linear\glmc_mat3x2_zero`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35618)
- [`math\linear\glmc_mat3x4_copy`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35630)
- [`math\linear\glmc_mat3x4_make`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35643)
- [`math\linear\glmc_mat3x4_mul`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35656)
- [`math\linear\glmc_mat3x4_mulv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35670)
- [`math\linear\glmc_mat3x4_scale`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35684)
- [`math\linear\glmc_mat3x4_transpose`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35697)
- [`math\linear\glmc_mat3x4_zero`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35710)
- [`math\linear\glmc_mat4x2_copy`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36105)
- [`math\linear\glmc_mat4x2_make`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36118)
- [`math\linear\glmc_mat4x2_mul`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36131)
- [`math\linear\glmc_mat4x2_mulv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36145)
- [`math\linear\glmc_mat4x2_scale`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36159)
- [`math\linear\glmc_mat4x2_transpose`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36172)
- [`math\linear\glmc_mat4x2_zero`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36185)
- [`math\linear\glmc_mat4x3_copy`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36197)
- [`math\linear\glmc_mat4x3_make`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36210)
- [`math\linear\glmc_mat4x3_mul`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36223)
- [`math\linear\glmc_mat4x3_mulv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36237)
- [`math\linear\glmc_mat4x3_scale`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36251)
- [`math\linear\glmc_mat4x3_transpose`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36264)
- [`math\linear\glmc_mat4x3_zero`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36277)
- [`math\linear\glms_mat2x3_`](../../docs/core_catalog/bindings/extras_cglm.lm3#L44939)
- [`math\linear\glms_mat2x3_make`](../../docs/core_catalog/bindings/extras_cglm.lm3#L44951)
- [`math\linear\glms_mat2x3_mul`](../../docs/core_catalog/bindings/extras_cglm.lm3#L44963)
- [`math\linear\glms_mat2x3_mulv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L44976)
- [`math\linear\glms_mat2x3_scale`](../../docs/core_catalog/bindings/extras_cglm.lm3#L44989)
- [`math\linear\glms_mat2x3_transpose`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45002)
- [`math\linear\glms_mat2x3_zero`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45014)
- [`math\linear\glms_mat2x4_`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45025)
- [`math\linear\glms_mat2x4_make`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45037)
- [`math\linear\glms_mat2x4_mul`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45049)
- [`math\linear\glms_mat2x4_mulv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45062)
- [`math\linear\glms_mat2x4_scale`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45075)
- [`math\linear\glms_mat2x4_transpose`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45088)
- [`math\linear\glms_mat2x4_zero`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45100)
- [`math\linear\glms_mat3x2_`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45352)
- [`math\linear\glms_mat3x2_make`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45364)
- [`math\linear\glms_mat3x2_mul`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45376)
- [`math\linear\glms_mat3x2_mulv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45389)
- [`math\linear\glms_mat3x2_scale`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45402)
- [`math\linear\glms_mat3x2_transpose`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45415)
- [`math\linear\glms_mat3x2_zero`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45427)
- [`math\linear\glms_mat3x4_`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45438)
- [`math\linear\glms_mat3x4_make`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45450)
- [`math\linear\glms_mat3x4_mul`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45462)
- [`math\linear\glms_mat3x4_mulv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45475)
- [`math\linear\glms_mat3x4_scale`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45488)
- [`math\linear\glms_mat3x4_transpose`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45501)
- [`math\linear\glms_mat3x4_zero`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45513)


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

- [`math\linear\glm_mat3_applesimd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24876) — Преобразовать `mat3` в тип Apple SIMD `simd_float3x3`.
- [`math\linear\glm_mat3_copy`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24888) — Скопировать все компоненты `mat` в `dest`.
- [`math\linear\glm_mat3_det`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24901)
- [`math\linear\glm_mat3_identity`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24913)
- [`math\linear\glm_mat3_identity_array`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24925) — Заполнить массив матриц единичными матрицами.
- [`math\linear\glm_mat3_inv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24938) — Обратить `mat3` и записать результат в `dest`.
- [`math\linear\glm_mat3_make`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24951) — Создать матрицу `mat3` из данных по указателю.
- [`math\linear\glm_mat3_mul`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24964) — Перемножить `m1` и `m2`, записав результат в `dest`.
- [`math\linear\glm_mat3_mulv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24978) — Умножить `mat3` на вектор-столбец `vec3` и записать в вектор `dest`.
- [`math\linear\glm_mat3_print`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24992)
- [`math\linear\glm_mat3_rmc`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25018) — Вычислить `R * M * C`, где R — вектор-строка, M — матрица, C — вектор-столбец.
- [`math\linear\glm_mat3_scale`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25032) — Умножить матрицу на скаляр.
- [`math\linear\glm_mat3_swap_col`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25045) — Поменять местами два столбца матрицы.
- [`math\linear\glm_mat3_swap_row`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25059) — Поменять местами две строки матрицы.
- [`math\linear\glm_mat3_textrans`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25073) — Создать матрицу `mat3` из параметров преобразования текстуры.
- [`math\linear\glm_mat3_trace`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25090)
- [`math\linear\glm_mat3_transpose`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25102) — Транспонировать `mat3` на месте.
- [`math\linear\glm_mat3_transpose_to`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25114) — Транспонировать `mat3` и записать результат в `dest`.
- [`math\linear\glm_mat3_zero`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25127) — Обнулить указанную матрицу.
- [`math\linear\glmc_mat3_copy`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35287)
- [`math\linear\glmc_mat3_det`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35300)
- [`math\linear\glmc_mat3_identity`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35312)
- [`math\linear\glmc_mat3_identity_array`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35324)
- [`math\linear\glmc_mat3_inv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35337)
- [`math\linear\glmc_mat3_make`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35350)
- [`math\linear\glmc_mat3_mul`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35363)
- [`math\linear\glmc_mat3_mulv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35377)
- [`math\linear\glmc_mat3_print`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35391)
- [`math\linear\glmc_mat3_rmc`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35417)
- [`math\linear\glmc_mat3_scale`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35431)
- [`math\linear\glmc_mat3_swap_col`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35444)
- [`math\linear\glmc_mat3_swap_row`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35458)
- [`math\linear\glmc_mat3_textrans`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35472)
- [`math\linear\glmc_mat3_trace`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35489)
- [`math\linear\glmc_mat3_transpose`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35501)
- [`math\linear\glmc_mat3_transpose_to`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35513)
- [`math\linear\glmc_mat3_zero`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35526)
- [`math\linear\glms_mat3_`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45111)
- [`math\linear\glms_mat3_copy`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45123)
- [`math\linear\glms_mat3_det`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45135)
- [`math\linear\glms_mat3_identity`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45147)
- [`math\linear\glms_mat3_identity_array`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45158)
- [`math\linear\glms_mat3_inv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45171)
- [`math\linear\glms_mat3_make`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45183)
- [`math\linear\glms_mat3_mul`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45195)
- [`math\linear\glms_mat3_mulv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45208)
- [`math\linear\glms_mat3_print`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45221)
- [`math\linear\glms_mat3_rmc`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45246)
- [`math\linear\glms_mat3_scale`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45260)
- [`math\linear\glms_mat3_swap_col`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45273)
- [`math\linear\glms_mat3_swap_row`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45287)
- [`math\linear\glms_mat3_textrans`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45301)
- [`math\linear\glms_mat3_trace`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45317)
- [`math\linear\glms_mat3_transpose`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45329)
- [`math\linear\glms_mat3_zero`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45341)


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

- [`math\linear\glm_mat4_applesimd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25323) — Преобразовать `mat4` в тип Apple SIMD `simd_float4x4`.
- [`math\linear\glm_mat4_copy`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25335) — Скопировать все компоненты `mat` в `dest`.
- [`math\linear\glm_mat4_det`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25348)
- [`math\linear\glm_mat4_identity`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25360)
- [`math\linear\glm_mat4_identity_array`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25372) — Заполнить массив матриц единичными матрицами.
- [`math\linear\glm_mat4_ins3`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25385) — Скопировать `mat3` в верхнюю левую часть `mat4`.
- [`math\linear\glm_mat4_inv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25398) — Обратить `mat4` и записать результат в `dest`.
- [`math\linear\glm_mat4_inv_fast`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25411) — Обратить `mat4` и записать результат в `dest`.
- [`math\linear\glm_mat4_make`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25424) — Создать матрицу `mat4` из данных по указателю.
- [`math\linear\glm_mat4_mul`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25437) — Перемножить `m1` и `m2`, записав результат в `dest`.
- [`math\linear\glm_mat4_mulN`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25451) — Перемножить N матриц `mat4` и записать результат в `dest`.
- [`math\linear\glm_mat4_mulv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25465) — Умножить `mat4` на вектор-столбец `vec4` и записать в вектор `dest`.
- [`math\linear\glm_mat4_mulv3`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25479) — Умножить вектор на `mat4`.
- [`math\linear\glm_mat4_pick3`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25494) — Скопировать верхнюю левую часть `mat4` в `mat3`.
- [`math\linear\glm_mat4_pick3t`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25507) — Скопировать верхнюю левую часть `mat4` в `mat3` с транспонированием.
- [`math\linear\glm_mat4_print`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25520)
- [`math\linear\glm_mat4_rmc`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25546) — Вычислить `R * M * C`, где R — вектор-строка, M — матрица, C — вектор-столбец.
- [`math\linear\glm_mat4_scale`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25560) — Умножить матрицу на скаляр.
- [`math\linear\glm_mat4_scale_p`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25573) — Умножить матрицу на скаляр без SIMD-оптимизации.
- [`math\linear\glm_mat4_swap_col`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25586) — Поменять местами два столбца матрицы.
- [`math\linear\glm_mat4_swap_row`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25600) — Поменять местами две строки матрицы.
- [`math\linear\glm_mat4_textrans`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25614) — Создать матрицу `mat4` из параметров преобразования текстуры.
- [`math\linear\glm_mat4_trace`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25631)
- [`math\linear\glm_mat4_trace3`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25643) — След вращательной части матрицы.
- [`math\linear\glm_mat4_transpose`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25655) — Транспонировать `mat4` на месте.
- [`math\linear\glm_mat4_transpose_to`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25667) — Транспонировать `mat4` и записать результат в `dest`.
- [`math\linear\glm_mat4_ucopy`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25680) — Скопировать все компоненты `mat` в `dest`.
- [`math\linear\glm_mat4_zero`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25693) — Обнулить указанную матрицу.
- [`math\linear\glm_pickmatrix`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27562) — Задать область выбора.
- [`math\linear\glmc_mat4_copy`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35722)
- [`math\linear\glmc_mat4_det`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35735)
- [`math\linear\glmc_mat4_identity`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35747)
- [`math\linear\glmc_mat4_identity_array`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35759)
- [`math\linear\glmc_mat4_ins3`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35772)
- [`math\linear\glmc_mat4_inv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35785)
- [`math\linear\glmc_mat4_inv_fast`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35798)
- [`math\linear\glmc_mat4_inv_precise`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35811)
- [`math\linear\glmc_mat4_make`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35824)
- [`math\linear\glmc_mat4_mul`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35837)
- [`math\linear\glmc_mat4_mulN`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35851)
- [`math\linear\glmc_mat4_mulv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35865)
- [`math\linear\glmc_mat4_mulv3`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35879)
- [`math\linear\glmc_mat4_pick3`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35894)
- [`math\linear\glmc_mat4_pick3t`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35907)
- [`math\linear\glmc_mat4_print`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35920)
- [`math\linear\glmc_mat4_rmc`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35946)
- [`math\linear\glmc_mat4_scale`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35960)
- [`math\linear\glmc_mat4_scale_p`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35973)
- [`math\linear\glmc_mat4_swap_col`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35986)
- [`math\linear\glmc_mat4_swap_row`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36000)
- [`math\linear\glmc_mat4_textrans`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36014)
- [`math\linear\glmc_mat4_trace`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36031)
- [`math\linear\glmc_mat4_trace3`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36043)
- [`math\linear\glmc_mat4_transpose`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36055)
- [`math\linear\glmc_mat4_transpose_to`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36067)
- [`math\linear\glmc_mat4_ucopy`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36080)
- [`math\linear\glmc_mat4_zero`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36093)
- [`math\linear\glmc_pickmatrix`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37719)
- [`math\linear\glms_mat4_`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45524)
- [`math\linear\glms_mat4_copy`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45536)
- [`math\linear\glms_mat4_det`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45548)
- [`math\linear\glms_mat4_identity`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45560)
- [`math\linear\glms_mat4_identity_array`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45571)
- [`math\linear\glms_mat4_ins3`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45584)
- [`math\linear\glms_mat4_inv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45597)
- [`math\linear\glms_mat4_inv_fast`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45609)
- [`math\linear\glms_mat4_make`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45621)
- [`math\linear\glms_mat4_mul`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45633)
- [`math\linear\glms_mat4_mulN`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45646)
- [`math\linear\glms_mat4_mulv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45659)
- [`math\linear\glms_mat4_mulv3`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45672)
- [`math\linear\glms_mat4_pick3`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45686)
- [`math\linear\glms_mat4_pick3t`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45698)
- [`math\linear\glms_mat4_print`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45710)
- [`math\linear\glms_mat4_rmc`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45735)
- [`math\linear\glms_mat4_scale`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45749)
- [`math\linear\glms_mat4_scale_p`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45762)
- [`math\linear\glms_mat4_swap_col`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45775)
- [`math\linear\glms_mat4_swap_row`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45789)
- [`math\linear\glms_mat4_textrans`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45803)
- [`math\linear\glms_mat4_trace`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45819)
- [`math\linear\glms_mat4_trace3`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45831)
- [`math\linear\glms_mat4_transpose`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45843)
- [`math\linear\glms_mat4_ucopy`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45855)
- [`math\linear\glms_mat4_zero`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45867)


[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)
