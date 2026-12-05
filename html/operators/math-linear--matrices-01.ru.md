# Матрицы и системы уравнений — 1

Матрицы и системы уравнений — библиотека cglm.

[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `math\linear`.

Размер матрицы выбирается явно. В именах cglm `matCxR` означает C столбцов и R строк; `mat4` — матрицу 4 × 4. Матричное умножение учитывает внутренний размер и порядок множителей; транспонирование меняет местами строки и столбцы.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| cglm | [Справка](../../docs/core_catalog/bindings/extras_cglm.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/math.lm2#L8117) | Векторы, матрицы, кватернионы и преобразования для графики. |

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

- [`math\linear\mat2_copy`](../../docs/core_catalog/bindings/math.lm2#L18677) — Скопировать `mat2 mat` в `mat2 dest`.
- [`math\linear\mat2_det`](../../docs/core_catalog/bindings/math.lm2#L17683)
- [`math\linear\mat2_identity`](../../docs/core_catalog/bindings/math.lm2#L17688) — Сделать матрицу `mat2 m` единичной.
- [`math\linear\mat2_identity_array`](../../docs/core_catalog/bindings/math.lm2#L13811) — Сделать единичной каждую матрицу массива `mat2 mats`.
- [`math\linear\mat2_inv`](../../docs/core_catalog/bindings/math.lm2#L18682) — Вычислить обратную матрицу `mat2 mat` и сохранить в `mat2 dest`.
- [`math\linear\mat2_make`](../../docs/core_catalog/bindings/math.lm2#L13667) — Создать `mat2 dest` из данных по указателю `src`.
- [`math\linear\mat2_mul`](../../docs/core_catalog/bindings/math.lm2#L17901) — Умножить `mat2 m1` на `mat2 m2` и сохранить в `mat2 dest`.
- [`math\linear\mat2_mulv`](../../docs/core_catalog/bindings/math.lm2#L18396) — Умножить `mat2 m` на `vec2 v` и сохранить в `vec2 dest`.
- [`math\linear\mat2_print`](../../docs/core_catalog/bindings/math.lm2#L12967)
- [`math\linear\mat2_rmc`](../../docs/core_catalog/bindings/math.lm2#L19545) — Вычислить `R * M * C`, где `R` — вектор-строка, `M` — матрица, `C` — вектор-столбец.
- [`math\linear\mat2_scale`](../../docs/core_catalog/bindings/math.lm2#L10254) — Умножить `mat2 m` на скаляр `s`.
- [`math\linear\mat2_swap_col`](../../docs/core_catalog/bindings/math.lm2#L11732) — Поменять местами два столбца `mat2 mat` в той же матрице.
- [`math\linear\mat2_swap_row`](../../docs/core_catalog/bindings/math.lm2#L11784) — Поменять местами две строки `mat2 mat` в той же матрице.
- [`math\linear\mat2_trace`](../../docs/core_catalog/bindings/math.lm2#L17693) — Получить след матрицы.
- [`math\linear\mat2_transpose`](../../docs/core_catalog/bindings/math.lm2#L17698) — Транспонировать `mat2 m` в той же матрице.
- [`math\linear\mat2_transpose_to`](../../docs/core_catalog/bindings/math.lm2#L18687) — Транспонировать `mat2 mat` в `mat2 dest`.
- [`math\linear\mat2_zero`](../../docs/core_catalog/bindings/math.lm2#L17703) — Обнулить `mat2 m`.
- [`math\linear\glmc_mat2_copy`](../../docs/core_catalog/bindings/math.lm2#L18607)
- [`math\linear\glmc_mat2_det`](../../docs/core_catalog/bindings/math.lm2#L17493)
- [`math\linear\glmc_mat2_identity`](../../docs/core_catalog/bindings/math.lm2#L17498)
- [`math\linear\glmc_mat2_identity_array`](../../docs/core_catalog/bindings/math.lm2#L13801)
- [`math\linear\glmc_mat2_inv`](../../docs/core_catalog/bindings/math.lm2#L18612)
- [`math\linear\glmc_mat2_make`](../../docs/core_catalog/bindings/math.lm2#L13602)
- [`math\linear\glmc_mat2_mul`](../../docs/core_catalog/bindings/math.lm2#L17846)
- [`math\linear\glmc_mat2_mulv`](../../docs/core_catalog/bindings/math.lm2#L18316)
- [`math\linear\glmc_mat2_rmc`](../../docs/core_catalog/bindings/math.lm2#L19515)
- [`math\linear\glmc_mat2_scale`](../../docs/core_catalog/bindings/math.lm2#L10134)
- [`math\linear\glmc_mat2_swap_col`](../../docs/core_catalog/bindings/math.lm2#L11702)
- [`math\linear\glmc_mat2_swap_row`](../../docs/core_catalog/bindings/math.lm2#L11754)
- [`math\linear\glmc_mat2_trace`](../../docs/core_catalog/bindings/math.lm2#L17503)
- [`math\linear\glmc_mat2_transpose`](../../docs/core_catalog/bindings/math.lm2#L17508)
- [`math\linear\glmc_mat2_transpose_to`](../../docs/core_catalog/bindings/math.lm2#L18617)
- [`math\linear\glmc_mat2_zero`](../../docs/core_catalog/bindings/math.lm2#L17513)
- [`math\linear\glms_mat2_`](../../docs/core_catalog/bindings/math.lm2#L16889)
- [`math\linear\glms_mat2_det`](../../docs/core_catalog/bindings/math.lm2#L17593)
- [`math\linear\glms_mat2_identity`](../../docs/core_catalog/bindings/math.lm2#L13872)
- [`math\linear\glms_mat2_identity_array`](../../docs/core_catalog/bindings/math.lm2#L13806)
- [`math\linear\glms_mat2_inv`](../../docs/core_catalog/bindings/math.lm2#L17598)
- [`math\linear\glms_mat2_make`](../../docs/core_catalog/bindings/math.lm2#L21106)
- [`math\linear\glms_mat2_mul`](../../docs/core_catalog/bindings/math.lm2#L17784)
- [`math\linear\glms_mat2_mulv`](../../docs/core_catalog/bindings/math.lm2#L18174)
- [`math\linear\glms_mat2_rmc`](../../docs/core_catalog/bindings/math.lm2#L19530)
- [`math\linear\glms_mat2_scale`](../../docs/core_catalog/bindings/math.lm2#L10194)
- [`math\linear\glms_mat2_swap_col`](../../docs/core_catalog/bindings/math.lm2#L11717)
- [`math\linear\glms_mat2_swap_row`](../../docs/core_catalog/bindings/math.lm2#L11769)
- [`math\linear\glms_mat2_trace`](../../docs/core_catalog/bindings/math.lm2#L17603)
- [`math\linear\glms_mat2_transpose`](../../docs/core_catalog/bindings/math.lm2#L17608)
- [`math\linear\glms_mat2_zero`](../../docs/core_catalog/bindings/math.lm2#L13877)


<a id="family-rectangular"></a>
### Прямоугольные матрицы

| Аргументы | Назначение и использование |
| --- | --- |
| `m`, `src`, `m1`, `m2` | Матрицы cglm хранят столбцы: `matCxR` содержит C столбцов по R элементов. При умножении `m1 × m2` число столбцов первой совпадает с числом строк второй. |
| `dest` | Место для результата соответствующего размера. `glms_*` возвращает матрицу-структуру значением; транспонирование без отдельного назначения меняет исходную квадратную матрицу. |
| `v`, `s` | `v` — входной вектор, `s` — скаляр масштаба; `last` дополняет vec3 четвёртым компонентом при умножении на mat4. |

- [`math\linear\mat2x3_copy`](../../docs/core_catalog/bindings/math.lm2#L19753) — Скопировать `mat2x3 src` в `mat2x3 dest`.
- [`math\linear\mat2x3_make`](../../docs/core_catalog/bindings/math.lm2#L13672) — Создать `mat2x3 dest` из данных по указателю `src`.
- [`math\linear\mat2x3_mul`](../../docs/core_catalog/bindings/math.lm2#L17906) — Умножить `mat2x3 m1` на `mat3x2 m2` и сохранить в `mat3 dest`.
- [`math\linear\mat2x3_mulv`](../../docs/core_catalog/bindings/math.lm2#L18401) — Умножить `mat2x3 m` на `vec2 v` и сохранить в `vec3 dest`.
- [`math\linear\mat2x3_scale`](../../docs/core_catalog/bindings/math.lm2#L10259) — Умножить `mat2x3 m` на скаляр `s`.
- [`math\linear\mat2x3_transpose`](../../docs/core_catalog/bindings/math.lm2#L19758) — Транспонировать `mat2x3 src` в `mat3x2 dest`.
- [`math\linear\mat2x3_zero`](../../docs/core_catalog/bindings/math.lm2#L17708) — Обнулить `mat2x3 m`.
- [`math\linear\mat2x4_copy`](../../docs/core_catalog/bindings/math.lm2#L19763) — Скопировать `mat2x4 src` в `mat2x4 dest`.
- [`math\linear\mat2x4_make`](../../docs/core_catalog/bindings/math.lm2#L13677) — Создать `mat2x4 dest` из данных по указателю `src`.
- [`math\linear\mat2x4_mul`](../../docs/core_catalog/bindings/math.lm2#L17911) — Умножить `mat2x4 m1` на `mat4x2 m2` и сохранить в `mat4 dest`.
- [`math\linear\mat2x4_mulv`](../../docs/core_catalog/bindings/math.lm2#L18406) — Умножить `mat2x4 m` на `vec2 v` и сохранить в `vec4 dest`.
- [`math\linear\mat2x4_scale`](../../docs/core_catalog/bindings/math.lm2#L10264) — Умножить `mat2x4 m` на скаляр `s`.
- [`math\linear\mat2x4_transpose`](../../docs/core_catalog/bindings/math.lm2#L19768) — Транспонировать `mat2x4 src` в `mat4x2 dest`.
- [`math\linear\mat2x4_zero`](../../docs/core_catalog/bindings/math.lm2#L17713) — Обнулить `mat2x4 m`.
- [`math\linear\mat3x2_copy`](../../docs/core_catalog/bindings/math.lm2#L19773) — Скопировать `mat3x2 src` в `mat3x2 dest`.
- [`math\linear\mat3x2_make`](../../docs/core_catalog/bindings/math.lm2#L13687) — Создать `mat3x2 dest` из данных по указателю `src`.
- [`math\linear\mat3x2_mul`](../../docs/core_catalog/bindings/math.lm2#L17921) — Умножить `mat3x2 m1` на `mat2x3 m2` и сохранить в `mat2 dest`.
- [`math\linear\mat3x2_mulv`](../../docs/core_catalog/bindings/math.lm2#L18416) — Умножить `mat3x2 m` на `vec3 v` и сохранить в `vec2 dest`.
- [`math\linear\mat3x2_scale`](../../docs/core_catalog/bindings/math.lm2#L10274) — Умножить `mat3x2 m` на скаляр `s`.
- [`math\linear\mat3x2_transpose`](../../docs/core_catalog/bindings/math.lm2#L19778) — Транспонировать `mat3x2 src` в `mat2x3 dest`.
- [`math\linear\mat3x2_zero`](../../docs/core_catalog/bindings/math.lm2#L17733) — Обнулить `mat3x2 m`.
- [`math\linear\mat3x4_copy`](../../docs/core_catalog/bindings/math.lm2#L19783) — Скопировать `mat3x4 src` в `mat3x4 dest`.
- [`math\linear\mat3x4_make`](../../docs/core_catalog/bindings/math.lm2#L13692) — Создать `mat3x4 dest` из данных по указателю `src`.
- [`math\linear\mat3x4_mul`](../../docs/core_catalog/bindings/math.lm2#L17926) — Умножить `mat3x4 m1` на `mat4x3 m2` и сохранить в `mat4 dest`.
- [`math\linear\mat3x4_mulv`](../../docs/core_catalog/bindings/math.lm2#L18421) — Умножить `mat3x4 m` на `vec3 v` и сохранить в `vec4 dest`.
- [`math\linear\mat3x4_scale`](../../docs/core_catalog/bindings/math.lm2#L10279) — Умножить `mat3x4 m` на скаляр `s`.
- [`math\linear\mat3x4_transpose`](../../docs/core_catalog/bindings/math.lm2#L19788) — Транспонировать `mat3x4 src` в `mat4x3 dest`.
- [`math\linear\mat3x4_zero`](../../docs/core_catalog/bindings/math.lm2#L17738) — Обнулить `mat3x4 m`.
- [`math\linear\mat4x2_copy`](../../docs/core_catalog/bindings/math.lm2#L19793) — Скопировать `mat4x2 src` в `mat4x2 dest`.
- [`math\linear\mat4x2_make`](../../docs/core_catalog/bindings/math.lm2#L13702) — Создать `mat4x2 dest` из данных по указателю `src`.
- [`math\linear\mat4x2_mul`](../../docs/core_catalog/bindings/math.lm2#L17936) — Умножить `mat4x2 m1` на `mat2x4 m2` и сохранить в `mat2 dest`.
- [`math\linear\mat4x2_mulv`](../../docs/core_catalog/bindings/math.lm2#L18431) — Умножить `mat4x2 m` на `vec4 v` и сохранить в `vec2 dest`.
- [`math\linear\mat4x2_scale`](../../docs/core_catalog/bindings/math.lm2#L10294) — Умножить `mat4x2 m` на скаляр `s`.
- [`math\linear\mat4x2_transpose`](../../docs/core_catalog/bindings/math.lm2#L18012) — Транспонировать `mat4x2 src` в `mat2x4 dest`.
- [`math\linear\mat4x2_zero`](../../docs/core_catalog/bindings/math.lm2#L17763) — Обнулить `mat4x2 m`.
- [`math\linear\mat4x3_copy`](../../docs/core_catalog/bindings/math.lm2#L19798) — Скопировать `mat4x3 src` в `mat4x3 dest`.
- [`math\linear\mat4x3_make`](../../docs/core_catalog/bindings/math.lm2#L13707) — Создать `mat4x3 dest` из данных по указателю `src`.
- [`math\linear\mat4x3_mul`](../../docs/core_catalog/bindings/math.lm2#L17941) — Умножить `mat4x3 m1` на `mat3x4 m2` и сохранить в `mat3 dest`.
- [`math\linear\mat4x3_mulv`](../../docs/core_catalog/bindings/math.lm2#L18436) — Умножить `mat4x3 m` на `vec4 v` и сохранить в `vec3 dest`.
- [`math\linear\mat4x3_scale`](../../docs/core_catalog/bindings/math.lm2#L10299) — Умножить `mat4x3 m` на скаляр `s`.
- [`math\linear\mat4x3_transpose`](../../docs/core_catalog/bindings/math.lm2#L19803) — Транспонировать `mat4x3 src` в `mat3x4 dest`.
- [`math\linear\mat4x3_zero`](../../docs/core_catalog/bindings/math.lm2#L17768) — Обнулить `mat4x3 m`.
- [`math\linear\glmc_mat2x3_copy`](../../docs/core_catalog/bindings/math.lm2#L19693)
- [`math\linear\glmc_mat2x3_make`](../../docs/core_catalog/bindings/math.lm2#L13607)
- [`math\linear\glmc_mat2x3_mul`](../../docs/core_catalog/bindings/math.lm2#L17851)
- [`math\linear\glmc_mat2x3_mulv`](../../docs/core_catalog/bindings/math.lm2#L18321)
- [`math\linear\glmc_mat2x3_scale`](../../docs/core_catalog/bindings/math.lm2#L10139)
- [`math\linear\glmc_mat2x3_transpose`](../../docs/core_catalog/bindings/math.lm2#L19698)
- [`math\linear\glmc_mat2x3_zero`](../../docs/core_catalog/bindings/math.lm2#L17518)
- [`math\linear\glmc_mat2x4_copy`](../../docs/core_catalog/bindings/math.lm2#L19703)
- [`math\linear\glmc_mat2x4_make`](../../docs/core_catalog/bindings/math.lm2#L13612)
- [`math\linear\glmc_mat2x4_mul`](../../docs/core_catalog/bindings/math.lm2#L17856)
- [`math\linear\glmc_mat2x4_mulv`](../../docs/core_catalog/bindings/math.lm2#L18326)
- [`math\linear\glmc_mat2x4_scale`](../../docs/core_catalog/bindings/math.lm2#L10144)
- [`math\linear\glmc_mat2x4_transpose`](../../docs/core_catalog/bindings/math.lm2#L19708)
- [`math\linear\glmc_mat2x4_zero`](../../docs/core_catalog/bindings/math.lm2#L17523)
- [`math\linear\glmc_mat3x2_copy`](../../docs/core_catalog/bindings/math.lm2#L19713)
- [`math\linear\glmc_mat3x2_make`](../../docs/core_catalog/bindings/math.lm2#L13622)
- [`math\linear\glmc_mat3x2_mul`](../../docs/core_catalog/bindings/math.lm2#L17866)
- [`math\linear\glmc_mat3x2_mulv`](../../docs/core_catalog/bindings/math.lm2#L18336)
- [`math\linear\glmc_mat3x2_scale`](../../docs/core_catalog/bindings/math.lm2#L10154)
- [`math\linear\glmc_mat3x2_transpose`](../../docs/core_catalog/bindings/math.lm2#L19718)
- [`math\linear\glmc_mat3x2_zero`](../../docs/core_catalog/bindings/math.lm2#L17538)
- [`math\linear\glmc_mat3x4_copy`](../../docs/core_catalog/bindings/math.lm2#L19723)
- [`math\linear\glmc_mat3x4_make`](../../docs/core_catalog/bindings/math.lm2#L13627)
- [`math\linear\glmc_mat3x4_mul`](../../docs/core_catalog/bindings/math.lm2#L17871)
- [`math\linear\glmc_mat3x4_mulv`](../../docs/core_catalog/bindings/math.lm2#L18341)
- [`math\linear\glmc_mat3x4_scale`](../../docs/core_catalog/bindings/math.lm2#L10159)
- [`math\linear\glmc_mat3x4_transpose`](../../docs/core_catalog/bindings/math.lm2#L19728)
- [`math\linear\glmc_mat3x4_zero`](../../docs/core_catalog/bindings/math.lm2#L17543)
- [`math\linear\glmc_mat4x2_copy`](../../docs/core_catalog/bindings/math.lm2#L19733)
- [`math\linear\glmc_mat4x2_make`](../../docs/core_catalog/bindings/math.lm2#L13637)
- [`math\linear\glmc_mat4x2_mul`](../../docs/core_catalog/bindings/math.lm2#L17881)
- [`math\linear\glmc_mat4x2_mulv`](../../docs/core_catalog/bindings/math.lm2#L18351)
- [`math\linear\glmc_mat4x2_scale`](../../docs/core_catalog/bindings/math.lm2#L10174)
- [`math\linear\glmc_mat4x2_transpose`](../../docs/core_catalog/bindings/math.lm2#L19738)
- [`math\linear\glmc_mat4x2_zero`](../../docs/core_catalog/bindings/math.lm2#L17563)
- [`math\linear\glmc_mat4x3_copy`](../../docs/core_catalog/bindings/math.lm2#L19743)
- [`math\linear\glmc_mat4x3_make`](../../docs/core_catalog/bindings/math.lm2#L13642)
- [`math\linear\glmc_mat4x3_mul`](../../docs/core_catalog/bindings/math.lm2#L17886)
- [`math\linear\glmc_mat4x3_mulv`](../../docs/core_catalog/bindings/math.lm2#L18356)
- [`math\linear\glmc_mat4x3_scale`](../../docs/core_catalog/bindings/math.lm2#L10179)
- [`math\linear\glmc_mat4x3_transpose`](../../docs/core_catalog/bindings/math.lm2#L19748)
- [`math\linear\glmc_mat4x3_zero`](../../docs/core_catalog/bindings/math.lm2#L17568)
- [`math\linear\glms_mat2x3_`](../../docs/core_catalog/bindings/math.lm2#L16894)
- [`math\linear\glms_mat2x3_make`](../../docs/core_catalog/bindings/math.lm2#L21111)
- [`math\linear\glms_mat2x3_mul`](../../docs/core_catalog/bindings/math.lm2#L17789)
- [`math\linear\glms_mat2x3_mulv`](../../docs/core_catalog/bindings/math.lm2#L18179)
- [`math\linear\glms_mat2x3_scale`](../../docs/core_catalog/bindings/math.lm2#L10199)
- [`math\linear\glms_mat2x3_transpose`](../../docs/core_catalog/bindings/math.lm2#L17613)
- [`math\linear\glms_mat2x3_zero`](../../docs/core_catalog/bindings/math.lm2#L13882)
- [`math\linear\glms_mat2x4_`](../../docs/core_catalog/bindings/math.lm2#L16899)
- [`math\linear\glms_mat2x4_make`](../../docs/core_catalog/bindings/math.lm2#L21116)
- [`math\linear\glms_mat2x4_mul`](../../docs/core_catalog/bindings/math.lm2#L17794)
- [`math\linear\glms_mat2x4_mulv`](../../docs/core_catalog/bindings/math.lm2#L18184)
- [`math\linear\glms_mat2x4_scale`](../../docs/core_catalog/bindings/math.lm2#L10204)
- [`math\linear\glms_mat2x4_transpose`](../../docs/core_catalog/bindings/math.lm2#L17618)
- [`math\linear\glms_mat2x4_zero`](../../docs/core_catalog/bindings/math.lm2#L13887)
- [`math\linear\glms_mat3x2_`](../../docs/core_catalog/bindings/math.lm2#L16909)
- [`math\linear\glms_mat3x2_make`](../../docs/core_catalog/bindings/math.lm2#L21126)
- [`math\linear\glms_mat3x2_mul`](../../docs/core_catalog/bindings/math.lm2#L17804)
- [`math\linear\glms_mat3x2_mulv`](../../docs/core_catalog/bindings/math.lm2#L18194)
- [`math\linear\glms_mat3x2_scale`](../../docs/core_catalog/bindings/math.lm2#L10214)
- [`math\linear\glms_mat3x2_transpose`](../../docs/core_catalog/bindings/math.lm2#L17638)
- [`math\linear\glms_mat3x2_zero`](../../docs/core_catalog/bindings/math.lm2#L13902)
- [`math\linear\glms_mat3x4_`](../../docs/core_catalog/bindings/math.lm2#L16914)
- [`math\linear\glms_mat3x4_make`](../../docs/core_catalog/bindings/math.lm2#L21131)
- [`math\linear\glms_mat3x4_mul`](../../docs/core_catalog/bindings/math.lm2#L17809)
- [`math\linear\glms_mat3x4_mulv`](../../docs/core_catalog/bindings/math.lm2#L18199)
- [`math\linear\glms_mat3x4_scale`](../../docs/core_catalog/bindings/math.lm2#L10219)
- [`math\linear\glms_mat3x4_transpose`](../../docs/core_catalog/bindings/math.lm2#L17643)
- [`math\linear\glms_mat3x4_zero`](../../docs/core_catalog/bindings/math.lm2#L13907)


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

- [`math\linear\mat3_applesimd`](../../docs/core_catalog/bindings/math.lm2#L17718) — Преобразовать `mat3` в тип Apple SIMD `simd_float3x3`.
- [`math\linear\mat3_copy`](../../docs/core_catalog/bindings/math.lm2#L18692) — Скопировать все компоненты `mat` в `dest`.
- [`math\linear\mat3_det`](../../docs/core_catalog/bindings/math.lm2#L18571)
- [`math\linear\mat3_identity`](../../docs/core_catalog/bindings/math.lm2#L18576)
- [`math\linear\mat3_identity_array`](../../docs/core_catalog/bindings/math.lm2#L13785) — Заполнить массив матриц единичными матрицами.
- [`math\linear\mat3_inv`](../../docs/core_catalog/bindings/math.lm2#L18697) — Обратить `mat3` и записать результат в `dest`.
- [`math\linear\mat3_make`](../../docs/core_catalog/bindings/math.lm2#L13682) — Создать матрицу `mat3` из данных по указателю.
- [`math\linear\mat3_mul`](../../docs/core_catalog/bindings/math.lm2#L17916) — Перемножить `m1` и `m2`, записав результат в `dest`.
- [`math\linear\mat3_mulv`](../../docs/core_catalog/bindings/math.lm2#L18411) — Умножить `mat3` на вектор-столбец `vec3` и записать в вектор `dest`.
- [`math\linear\mat3_print`](../../docs/core_catalog/bindings/math.lm2#L12972)
- [`math\linear\mat3_rmc`](../../docs/core_catalog/bindings/math.lm2#L19550) — Вычислить `R * M * C`, где R — вектор-строка, M — матрица, C — вектор-столбец.
- [`math\linear\mat3_scale`](../../docs/core_catalog/bindings/math.lm2#L10269) — Умножить матрицу на скаляр.
- [`math\linear\mat3_swap_col`](../../docs/core_catalog/bindings/math.lm2#L11737) — Поменять местами два столбца матрицы.
- [`math\linear\mat3_swap_row`](../../docs/core_catalog/bindings/math.lm2#L11789) — Поменять местами две строки матрицы.
- [`math\linear\mat3_textrans`](../../docs/core_catalog/bindings/math.lm2#L8909) — Создать матрицу `mat3` из параметров преобразования текстуры.
- [`math\linear\mat3_trace`](../../docs/core_catalog/bindings/math.lm2#L17723)
- [`math\linear\mat3_transpose`](../../docs/core_catalog/bindings/math.lm2#L17728) — Транспонировать `mat3` на месте.
- [`math\linear\mat3_transpose_to`](../../docs/core_catalog/bindings/math.lm2#L17997) — Транспонировать `mat3` и записать результат в `dest`.
- [`math\linear\mat3_zero`](../../docs/core_catalog/bindings/math.lm2#L18581) — Обнулить указанную матрицу.
- [`math\linear\glmc_mat3_copy`](../../docs/core_catalog/bindings/math.lm2#L18622)
- [`math\linear\glmc_mat3_det`](../../docs/core_catalog/bindings/math.lm2#L18486)
- [`math\linear\glmc_mat3_identity`](../../docs/core_catalog/bindings/math.lm2#L18491)
- [`math\linear\glmc_mat3_identity_array`](../../docs/core_catalog/bindings/math.lm2#L13765)
- [`math\linear\glmc_mat3_inv`](../../docs/core_catalog/bindings/math.lm2#L18627)
- [`math\linear\glmc_mat3_make`](../../docs/core_catalog/bindings/math.lm2#L13617)
- [`math\linear\glmc_mat3_mul`](../../docs/core_catalog/bindings/math.lm2#L17861)
- [`math\linear\glmc_mat3_mulv`](../../docs/core_catalog/bindings/math.lm2#L18331)
- [`math\linear\glmc_mat3_print`](../../docs/core_catalog/bindings/math.lm2#L12947)
- [`math\linear\glmc_mat3_rmc`](../../docs/core_catalog/bindings/math.lm2#L19520)
- [`math\linear\glmc_mat3_scale`](../../docs/core_catalog/bindings/math.lm2#L10149)
- [`math\linear\glmc_mat3_swap_col`](../../docs/core_catalog/bindings/math.lm2#L11707)
- [`math\linear\glmc_mat3_swap_row`](../../docs/core_catalog/bindings/math.lm2#L11759)
- [`math\linear\glmc_mat3_textrans`](../../docs/core_catalog/bindings/math.lm2#L8899)
- [`math\linear\glmc_mat3_trace`](../../docs/core_catalog/bindings/math.lm2#L17528)
- [`math\linear\glmc_mat3_transpose`](../../docs/core_catalog/bindings/math.lm2#L17533)
- [`math\linear\glmc_mat3_transpose_to`](../../docs/core_catalog/bindings/math.lm2#L17977)
- [`math\linear\glmc_mat3_zero`](../../docs/core_catalog/bindings/math.lm2#L18496)
- [`math\linear\glms_mat3_`](../../docs/core_catalog/bindings/math.lm2#L16904)
- [`math\linear\glms_mat3_copy`](../../docs/core_catalog/bindings/math.lm2#L18516)
- [`math\linear\glms_mat3_det`](../../docs/core_catalog/bindings/math.lm2#L18521)
- [`math\linear\glms_mat3_identity`](../../docs/core_catalog/bindings/math.lm2#L13892)
- [`math\linear\glms_mat3_identity_array`](../../docs/core_catalog/bindings/math.lm2#L13775)
- [`math\linear\glms_mat3_inv`](../../docs/core_catalog/bindings/math.lm2#L18526)
- [`math\linear\glms_mat3_make`](../../docs/core_catalog/bindings/math.lm2#L21121)
- [`math\linear\glms_mat3_mul`](../../docs/core_catalog/bindings/math.lm2#L17799)
- [`math\linear\glms_mat3_mulv`](../../docs/core_catalog/bindings/math.lm2#L18189)
- [`math\linear\glms_mat3_print`](../../docs/core_catalog/bindings/math.lm2#L12957)
- [`math\linear\glms_mat3_rmc`](../../docs/core_catalog/bindings/math.lm2#L19535)
- [`math\linear\glms_mat3_scale`](../../docs/core_catalog/bindings/math.lm2#L10209)
- [`math\linear\glms_mat3_swap_col`](../../docs/core_catalog/bindings/math.lm2#L11722)
- [`math\linear\glms_mat3_swap_row`](../../docs/core_catalog/bindings/math.lm2#L11774)
- [`math\linear\glms_mat3_textrans`](../../docs/core_catalog/bindings/math.lm2#L8489)
- [`math\linear\glms_mat3_trace`](../../docs/core_catalog/bindings/math.lm2#L17628)
- [`math\linear\glms_mat3_transpose`](../../docs/core_catalog/bindings/math.lm2#L17633)
- [`math\linear\glms_mat3_zero`](../../docs/core_catalog/bindings/math.lm2#L13897)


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

- [`math\linear\mat4_applesimd`](../../docs/core_catalog/bindings/math.lm2#L17743) — Преобразовать `mat4` в тип Apple SIMD `simd_float4x4`.
- [`math\linear\mat4_copy`](../../docs/core_catalog/bindings/math.lm2#L18702) — Скопировать все компоненты `mat` в `dest`.
- [`math\linear\mat4_det`](../../docs/core_catalog/bindings/math.lm2#L18586)
- [`math\linear\mat4_identity`](../../docs/core_catalog/bindings/math.lm2#L18591)
- [`math\linear\mat4_identity_array`](../../docs/core_catalog/bindings/math.lm2#L13790) — Заполнить массив матриц единичными матрицами.
- [`math\linear\mat4_ins3`](../../docs/core_catalog/bindings/math.lm2#L18707) — Скопировать `mat3` в верхнюю левую часть `mat4`.
- [`math\linear\mat4_inv`](../../docs/core_catalog/bindings/math.lm2#L18712) — Обратить `mat4` и записать результат в `dest`.
- [`math\linear\mat4_inv_fast`](../../docs/core_catalog/bindings/math.lm2#L18717) — Обратить `mat4` и записать результат в `dest`.
- [`math\linear\mat4_make`](../../docs/core_catalog/bindings/math.lm2#L13697) — Создать матрицу `mat4` из данных по указателю.
- [`math\linear\mat4_mul`](../../docs/core_catalog/bindings/math.lm2#L17931) — Перемножить `m1` и `m2`, записав результат в `dest`.
- [`math\linear\mat4_mulN`](../../docs/core_catalog/bindings/math.lm2#L9994) — Перемножить N матриц `mat4` и записать результат в `dest`.
- [`math\linear\mat4_mulv`](../../docs/core_catalog/bindings/math.lm2#L18426) — Умножить `mat4` на вектор-столбец `vec4` и записать в вектор `dest`.
- [`math\linear\mat4_mulv3`](../../docs/core_catalog/bindings/math.lm2#L12659) — Умножить вектор на `mat4`.
- [`math\linear\mat4_pick3`](../../docs/core_catalog/bindings/math.lm2#L18722) — Скопировать верхнюю левую часть `mat4` в `mat3`.
- [`math\linear\mat4_pick3t`](../../docs/core_catalog/bindings/math.lm2#L18727) — Скопировать верхнюю левую часть `mat4` в `mat3` с транспонированием.
- [`math\linear\mat4_print`](../../docs/core_catalog/bindings/math.lm2#L12977)
- [`math\linear\mat4_rmc`](../../docs/core_catalog/bindings/math.lm2#L19555) — Вычислить `R * M * C`, где R — вектор-строка, M — матрица, C — вектор-столбец.
- [`math\linear\mat4_scale`](../../docs/core_catalog/bindings/math.lm2#L10284) — Умножить матрицу на скаляр.
- [`math\linear\mat4_scale_p`](../../docs/core_catalog/bindings/math.lm2#L10289) — Умножить матрицу на скаляр без SIMD-оптимизации.
- [`math\linear\mat4_swap_col`](../../docs/core_catalog/bindings/math.lm2#L11742) — Поменять местами два столбца матрицы.
- [`math\linear\mat4_swap_row`](../../docs/core_catalog/bindings/math.lm2#L11794) — Поменять местами две строки матрицы.
- [`math\linear\mat4_textrans`](../../docs/core_catalog/bindings/math.lm2#L8914) — Создать матрицу `mat4` из параметров преобразования текстуры.
- [`math\linear\mat4_trace`](../../docs/core_catalog/bindings/math.lm2#L17748)
- [`math\linear\mat4_trace3`](../../docs/core_catalog/bindings/math.lm2#L17753) — След вращательной части матрицы.
- [`math\linear\mat4_transpose`](../../docs/core_catalog/bindings/math.lm2#L17758) — Транспонировать `mat4` на месте.
- [`math\linear\mat4_transpose_to`](../../docs/core_catalog/bindings/math.lm2#L18007) — Транспонировать `mat4` и записать результат в `dest`.
- [`math\linear\mat4_ucopy`](../../docs/core_catalog/bindings/math.lm2#L18732) — Скопировать все компоненты `mat` в `dest`.
- [`math\linear\mat4_zero`](../../docs/core_catalog/bindings/math.lm2#L18596) — Обнулить указанную матрицу.
- [`math\linear\pickmatrix`](../../docs/core_catalog/bindings/math.lm2#L16984) — Задать область выбора.
- [`math\linear\glmc_mat4_copy`](../../docs/core_catalog/bindings/math.lm2#L18632)
- [`math\linear\glmc_mat4_det`](../../docs/core_catalog/bindings/math.lm2#L18501)
- [`math\linear\glmc_mat4_identity`](../../docs/core_catalog/bindings/math.lm2#L18506)
- [`math\linear\glmc_mat4_identity_array`](../../docs/core_catalog/bindings/math.lm2#L13770)
- [`math\linear\glmc_mat4_ins3`](../../docs/core_catalog/bindings/math.lm2#L18637)
- [`math\linear\glmc_mat4_inv`](../../docs/core_catalog/bindings/math.lm2#L18642)
- [`math\linear\glmc_mat4_inv_fast`](../../docs/core_catalog/bindings/math.lm2#L18647)
- [`math\linear\glmc_mat4_inv_precise`](../../docs/core_catalog/bindings/math.lm2#L18652)
- [`math\linear\glmc_mat4_make`](../../docs/core_catalog/bindings/math.lm2#L13632)
- [`math\linear\glmc_mat4_mul`](../../docs/core_catalog/bindings/math.lm2#L17876)
- [`math\linear\glmc_mat4_mulN`](../../docs/core_catalog/bindings/math.lm2#L9989)
- [`math\linear\glmc_mat4_mulv`](../../docs/core_catalog/bindings/math.lm2#L18346)
- [`math\linear\glmc_mat4_mulv3`](../../docs/core_catalog/bindings/math.lm2#L12654)
- [`math\linear\glmc_mat4_pick3`](../../docs/core_catalog/bindings/math.lm2#L18657)
- [`math\linear\glmc_mat4_pick3t`](../../docs/core_catalog/bindings/math.lm2#L18662)
- [`math\linear\glmc_mat4_print`](../../docs/core_catalog/bindings/math.lm2#L12952)
- [`math\linear\glmc_mat4_rmc`](../../docs/core_catalog/bindings/math.lm2#L19525)
- [`math\linear\glmc_mat4_scale`](../../docs/core_catalog/bindings/math.lm2#L10164)
- [`math\linear\glmc_mat4_scale_p`](../../docs/core_catalog/bindings/math.lm2#L10169)
- [`math\linear\glmc_mat4_swap_col`](../../docs/core_catalog/bindings/math.lm2#L11712)
- [`math\linear\glmc_mat4_swap_row`](../../docs/core_catalog/bindings/math.lm2#L11764)
- [`math\linear\glmc_mat4_textrans`](../../docs/core_catalog/bindings/math.lm2#L8904)
- [`math\linear\glmc_mat4_trace`](../../docs/core_catalog/bindings/math.lm2#L17548)
- [`math\linear\glmc_mat4_trace3`](../../docs/core_catalog/bindings/math.lm2#L17553)
- [`math\linear\glmc_mat4_transpose`](../../docs/core_catalog/bindings/math.lm2#L17558)
- [`math\linear\glmc_mat4_transpose_to`](../../docs/core_catalog/bindings/math.lm2#L17987)
- [`math\linear\glmc_mat4_ucopy`](../../docs/core_catalog/bindings/math.lm2#L18667)
- [`math\linear\glmc_mat4_zero`](../../docs/core_catalog/bindings/math.lm2#L18511)
- [`math\linear\glmc_pickmatrix`](../../docs/core_catalog/bindings/math.lm2#L16979)
- [`math\linear\glms_mat4_`](../../docs/core_catalog/bindings/math.lm2#L16919)
- [`math\linear\glms_mat4_copy`](../../docs/core_catalog/bindings/math.lm2#L18531)
- [`math\linear\glms_mat4_det`](../../docs/core_catalog/bindings/math.lm2#L18536)
- [`math\linear\glms_mat4_identity`](../../docs/core_catalog/bindings/math.lm2#L13912)
- [`math\linear\glms_mat4_identity_array`](../../docs/core_catalog/bindings/math.lm2#L13780)
- [`math\linear\glms_mat4_ins3`](../../docs/core_catalog/bindings/math.lm2#L18672)
- [`math\linear\glms_mat4_inv`](../../docs/core_catalog/bindings/math.lm2#L18541)
- [`math\linear\glms_mat4_inv_fast`](../../docs/core_catalog/bindings/math.lm2#L18546)
- [`math\linear\glms_mat4_make`](../../docs/core_catalog/bindings/math.lm2#L21136)
- [`math\linear\glms_mat4_mul`](../../docs/core_catalog/bindings/math.lm2#L17814)
- [`math\linear\glms_mat4_mulN`](../../docs/core_catalog/bindings/math.lm2#L9976)
- [`math\linear\glms_mat4_mulv`](../../docs/core_catalog/bindings/math.lm2#L18204)
- [`math\linear\glms_mat4_mulv3`](../../docs/core_catalog/bindings/math.lm2#L12872)
- [`math\linear\glms_mat4_pick3`](../../docs/core_catalog/bindings/math.lm2#L18551)
- [`math\linear\glms_mat4_pick3t`](../../docs/core_catalog/bindings/math.lm2#L18556)
- [`math\linear\glms_mat4_print`](../../docs/core_catalog/bindings/math.lm2#L12962)
- [`math\linear\glms_mat4_rmc`](../../docs/core_catalog/bindings/math.lm2#L19540)
- [`math\linear\glms_mat4_scale`](../../docs/core_catalog/bindings/math.lm2#L10224)
- [`math\linear\glms_mat4_scale_p`](../../docs/core_catalog/bindings/math.lm2#L10229)
- [`math\linear\glms_mat4_swap_col`](../../docs/core_catalog/bindings/math.lm2#L11727)
- [`math\linear\glms_mat4_swap_row`](../../docs/core_catalog/bindings/math.lm2#L11779)
- [`math\linear\glms_mat4_textrans`](../../docs/core_catalog/bindings/math.lm2#L8494)
- [`math\linear\glms_mat4_trace`](../../docs/core_catalog/bindings/math.lm2#L17653)
- [`math\linear\glms_mat4_trace3`](../../docs/core_catalog/bindings/math.lm2#L17658)
- [`math\linear\glms_mat4_transpose`](../../docs/core_catalog/bindings/math.lm2#L17663)
- [`math\linear\glms_mat4_ucopy`](../../docs/core_catalog/bindings/math.lm2#L18561)
- [`math\linear\glms_mat4_zero`](../../docs/core_catalog/bindings/math.lm2#L13917)


[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)
