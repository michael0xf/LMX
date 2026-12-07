# Матрицы и системы уравнений — 1

Матрицы и системы уравнений — библиотека cglm.

[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `math\linear`.

Размер матрицы выбирается явно. В именах cglm `matCxR` означает C столбцов и R строк; `mat4` — матрицу 4 × 4. Матричное умножение учитывает внутренний размер и порядок множителей; транспонирование меняет местами строки и столбцы.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| cglm | [Справка](../../docs/core_catalog/bindings/extras_cglm.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/math.lm2#L7752) | Векторы, матрицы, кватернионы и преобразования для графики. |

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

- [`math\linear\mat2_copy`](../../docs/core_catalog/bindings/math.lm2#L10282)

  Скопируйте mat2 (mat) в mat2 (dest).

  **Форма вызова [`glm_mat2_copy`](../../docs/core_catalog/bindings/math.lm2#L10282):**

  ```lm2
  math\linear\cglm\mat2_copy(input_mat input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat2.h:74](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat2.h#L74) · [mat2.h:82](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat2.h#L82)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6f3ba3187ad62da8).

- [`math\linear\mat2_det`](../../docs/core_catalog/bindings/math.lm2#L10210)

  Возвращает определитель mat2.

  **Результат:** [out] определитель mat2 (float)

  **Форма вызова [`glm_mat2_det`](../../docs/core_catalog/bindings/math.lm2#L10210):**

  ```lm2
  math\linear\cglm\mat2_det(input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat2.h:312](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat2.h#L312) · [mat2.h:321](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat2.h#L321)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_fc312f325503e453).

- [`math\linear\mat2_identity`](../../docs/core_catalog/bindings/math.lm2#L10241)

  Скопируйте идентификатор mat2 в mat2 (m) или сделайте mat2 (m) идентификатором.

  **Пример из документации:**

  ```c
  glm_mat2_copy(GLM_MAT2_IDENTITY, mat); // C only

  // or
  mat2 mat = GLM_MAT2_IDENTITY_INIT;
  ```

  Пример из документации закреплённой версии исходников; здесь не запускался.

  **Форма вызова [`glm_mat2_identity`](../../docs/core_catalog/bindings/math.lm2#L10241):**

  ```lm2
  math\linear\cglm\mat2_identity(input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat2.h:86](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat2.h#L86) · [mat2.h:104](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat2.h#L104)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9c3f3e38929f839a).

- [`math\linear\mat2_identity_array`](../../docs/core_catalog/bindings/math.lm2#L17943)

  Учитывая array mat2 (матов), сделайте каждую матрицу единичной матрицей.

  **Форма вызова [`glm_mat2_identity_array`](../../docs/core_catalog/bindings/math.lm2#L17943):**

  ```lm2
  math\linear\cglm\mat2_identity_array(input_mats input_count)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat2.h:109](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat2.h#L109) · [mat2.h:117](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat2.h#L117)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b2324c107c4a6d6c).

- [`math\linear\mat2_inv`](../../docs/core_catalog/bindings/math.lm2#L10289)

  Инвертируйте mat2 (mat) и сохраните в mat2 (dest).

  **Форма вызова [`glm_mat2_inv`](../../docs/core_catalog/bindings/math.lm2#L10289):**

  ```lm2
  math\linear\cglm\mat2_inv(input_mat input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat2.h:247](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat2.h#L247) · [mat2.h:255](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat2.h#L255)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_dddcf16b32c43759).

- [`math\linear\mat2_make`](../../docs/core_catalog/bindings/math.lm2#L18063)

  Создайте mat2 (dest) из pointer (src).

  **Форма вызова [`glm_mat2_make`](../../docs/core_catalog/bindings/math.lm2#L18063):**

  ```lm2
  math\linear\cglm\mat2_make(input_src input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat2.h:59](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat2.h#L59) · [mat2.h:67](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat2.h#L67)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f99e2c1c4d89a026).

- [`math\linear\mat2_mul`](../../docs/core_catalog/bindings/math.lm2#L10189)

  Умножьте mat2 (m1) на mat2 (m2) и сохраните в mat2 (dest).

  **Пример из документации:**

  ```c
  mat2 m = GLM_MAT2_IDENTITY_INIT;
  glm_mat2_mul(m, m, m);
  ```

  Пример из документации закреплённой версии исходников; здесь не запускался.

  **Форма вызова [`glm_mat2_mul`](../../docs/core_catalog/bindings/math.lm2#L10189):**

  ```lm2
  math\linear\cglm\mat2_mul(input_m1 input_m2 input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat2.h:138](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat2.h#L138) · [mat2.h:154](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat2.h#L154)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4a8802fe7ec36935).

- [`math\linear\mat2_mulv`](../../docs/core_catalog/bindings/math.lm2#L19127)

  Умножьте mat2 (m) на vec2 (v) и сохраните в vec2 (dest).

  **Форма вызова [`glm_mat2_mulv`](../../docs/core_catalog/bindings/math.lm2#L19127):**

  ```lm2
  math\linear\cglm\mat2_mulv(input_m input_v input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat2.h:174](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat2.h#L174) · [mat2.h:183](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat2.h#L183)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_58911dee7d4762f3).

- [`math\linear\mat2_print`](../../docs/core_catalog/bindings/math.lm2#L19106)

  **Форма вызова [`glm_mat2_print`](../../docs/core_catalog/bindings/math.lm2#L19106):**

  ```lm2
  math\linear\cglm\mat2_print(input_matrix input_ostream)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [io.h:205](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/io.h#L205)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c614710fd9d2732c).

- [`math\linear\mat2_rmc`](../../docs/core_catalog/bindings/math.lm2#L22990)

  Помощник для R (вектор-строка) * M (матрица) * C (вектор-столбец)

  **Результат:** [out] Скалярное значение (float, 1x1)

  **Форма вызова [`glm_mat2_rmc`](../../docs/core_catalog/bindings/math.lm2#L22990):**

  ```lm2
  math\linear\cglm\mat2_rmc(input_r input_m input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat2.h:341](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat2.h#L341) · [mat2.h:357](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat2.h#L357)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_634e72baf195f76a).

- [`math\linear\mat2_scale`](../../docs/core_catalog/bindings/math.lm2#L19145)

  Умножьте mat2 (m) на скалярную константу (s).

  **Форма вызова [`glm_mat2_scale`](../../docs/core_catalog/bindings/math.lm2#L19145):**

  ```lm2
  math\linear\cglm\mat2_scale(input_m input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat2.h:223](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat2.h#L223) · [mat2.h:231](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat2.h#L231)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_91ebbcd728aceeef).

- [`math\linear\mat2_swap_col`](../../docs/core_catalog/bindings/math.lm2#L19166)

  Поменяйте местами два столбца в mat2 (mat) и сохраните в той же матрице.

  **Форма вызова [`glm_mat2_swap_col`](../../docs/core_catalog/bindings/math.lm2#L19166):**

  ```lm2
  math\linear\cglm\mat2_swap_col(input_mat input_col1 input_col2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat2.h:268](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat2.h#L268) · [mat2.h:277](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat2.h#L277)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_50e23d03ca4ba551).

- [`math\linear\mat2_swap_row`](../../docs/core_catalog/bindings/math.lm2#L19186)

  Поменяйте местами две строки в mat2 (mat) и сохраните в той же матрице.

  **Форма вызова [`glm_mat2_swap_row`](../../docs/core_catalog/bindings/math.lm2#L19186):**

  ```lm2
  math\linear\cglm\mat2_swap_row(input_mat input_row1 input_row2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat2.h:290](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat2.h#L290) · [mat2.h:299](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat2.h#L299)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a9f63c908e34a042).

- [`math\linear\mat2_trace`](../../docs/core_catalog/bindings/math.lm2#L10217)

  Возвращает трассировку матрицы. Что такое:

  **Результат:** [out] трассировка mat2 (float)

  **Форма вызова [`glm_mat2_trace`](../../docs/core_catalog/bindings/math.lm2#L10217):**

  ```lm2
  math\linear\cglm\mat2_trace(input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat2.h:325](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat2.h#L325) · [mat2.h:337](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat2.h#L337)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_93825e947b21246f).

- [`math\linear\mat2_transpose`](../../docs/core_catalog/bindings/math.lm2#L10247)

  Транспонируйте mat2 (m) и сохраните результат в той же матрице.

  **Форма вызова [`glm_mat2_transpose`](../../docs/core_catalog/bindings/math.lm2#L10247):**

  ```lm2
  math\linear\cglm\mat2_transpose(input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat2.h:209](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat2.h#L209) · [mat2.h:216](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat2.h#L216)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_417a4aa4f556ebce).

- [`math\linear\mat2_transpose_to`](../../docs/core_catalog/bindings/math.lm2#L10296)

  Транспонируйте mat2 (mat) и сохраните в mat2 (dest).

  **Форма вызова [`glm_mat2_transpose_to`](../../docs/core_catalog/bindings/math.lm2#L10296):**

  ```lm2
  math\linear\cglm\mat2_transpose_to(input_mat input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat2.h:188](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat2.h#L188) · [mat2.h:196](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat2.h#L196)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6da6653c48598bc3).

- [`math\linear\mat2_zero`](../../docs/core_catalog/bindings/math.lm2#L10253)

  Обнулите mat2 (м).

  **Форма вызова [`glm_mat2_zero`](../../docs/core_catalog/bindings/math.lm2#L10253):**

  ```lm2
  math\linear\cglm\mat2_zero(input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat2.h:126](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat2.h#L126) · [mat2.h:133](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat2.h#L133)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e4f19bf58330250b).

- [`math\linear\glmc_mat2_copy`](../../docs/core_catalog/bindings/math.lm2#L10263)

  **Форма вызова [`glmc_mat2_copy`](../../docs/core_catalog/bindings/math.lm2#L10263):**

  ```lm2
  math\linear\cglm\glmc_mat2_copy(input_mat input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat2.h:22](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/mat2.h#L22) · [mat2.c:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/mat2.c#L19)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b7bd561aa40736ac).

- [`math\linear\glmc_mat2_det`](../../docs/core_catalog/bindings/math.lm2#L10198)

  **Форма вызова [`glmc_mat2_det`](../../docs/core_catalog/bindings/math.lm2#L10198):**

  ```lm2
  math\linear\cglm\glmc_mat2_det(input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat2.h:74](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/mat2.h#L74) · [mat2.c:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/mat2.c#L91)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_af4afefffc387157).

- [`math\linear\glmc_mat2_identity`](../../docs/core_catalog/bindings/math.lm2#L10225)

  **Форма вызова [`glmc_mat2_identity`](../../docs/core_catalog/bindings/math.lm2#L10225):**

  ```lm2
  math\linear\cglm\glmc_mat2_identity(input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat2.h:26](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/mat2.h#L26) · [mat2.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/mat2.c#L25)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_adeac3dd48300e22).

- [`math\linear\glmc_mat2_identity_array`](../../docs/core_catalog/bindings/math.lm2#L17936)

  **Форма вызова [`glmc_mat2_identity_array`](../../docs/core_catalog/bindings/math.lm2#L17936):**

  ```lm2
  math\linear\cglm\glmc_mat2_identity_array(input_mats input_count)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat2.h:30](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/mat2.h#L30) · [mat2.c:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/mat2.c#L31)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_83f9238c645af402).

- [`math\linear\glmc_mat2_inv`](../../docs/core_catalog/bindings/math.lm2#L10269)

  **Форма вызова [`glmc_mat2_inv`](../../docs/core_catalog/bindings/math.lm2#L10269):**

  ```lm2
  math\linear\cglm\glmc_mat2_inv(input_mat input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat2.h:58](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/mat2.h#L58) · [mat2.c:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/mat2.c#L73)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_874ac504dc20b2d7).

- [`math\linear\glmc_mat2_make`](../../docs/core_catalog/bindings/math.lm2#L18056)

  **Форма вызова [`glmc_mat2_make`](../../docs/core_catalog/bindings/math.lm2#L18056):**

  ```lm2
  math\linear\cglm\glmc_mat2_make(input_src input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat2.h:18](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/mat2.h#L18) · [mat2.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/mat2.c#L13)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a3a5e692150c5595).

- [`math\linear\glmc_mat2_mul`](../../docs/core_catalog/bindings/math.lm2#L10181)

  **Форма вызова [`glmc_mat2_mul`](../../docs/core_catalog/bindings/math.lm2#L10181):**

  ```lm2
  math\linear\cglm\glmc_mat2_mul(input_m1 input_m2 input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat2.h:38](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/mat2.h#L38) · [mat2.c:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/mat2.c#L43)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_438a6c54540ced63).

- [`math\linear\glmc_mat2_mulv`](../../docs/core_catalog/bindings/math.lm2#L19119)

  **Форма вызова [`glmc_mat2_mulv`](../../docs/core_catalog/bindings/math.lm2#L19119):**

  ```lm2
  math\linear\cglm\glmc_mat2_mulv(input_m input_v input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat2.h:42](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/mat2.h#L42) · [mat2.c:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/mat2.c#L49)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_93990afef9a656a3).

- [`math\linear\glmc_mat2_rmc`](../../docs/core_catalog/bindings/math.lm2#L22981)

  **Форма вызова [`glmc_mat2_rmc`](../../docs/core_catalog/bindings/math.lm2#L22981):**

  ```lm2
  math\linear\cglm\glmc_mat2_rmc(input_r input_m input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat2.h:78](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/mat2.h#L78) · [mat2.c:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/mat2.c#L103)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9be60d9dea4dafb3).

- [`math\linear\glmc_mat2_scale`](../../docs/core_catalog/bindings/math.lm2#L19138)

  **Форма вызова [`glmc_mat2_scale`](../../docs/core_catalog/bindings/math.lm2#L19138):**

  ```lm2
  math\linear\cglm\glmc_mat2_scale(input_m input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat2.h:54](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/mat2.h#L54) · [mat2.c:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/mat2.c#L67)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0eaec5229288133e).

- [`math\linear\glmc_mat2_swap_col`](../../docs/core_catalog/bindings/math.lm2#L19158)

  **Форма вызова [`glmc_mat2_swap_col`](../../docs/core_catalog/bindings/math.lm2#L19158):**

  ```lm2
  math\linear\cglm\glmc_mat2_swap_col(input_mat input_col1 input_col2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat2.h:62](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/mat2.h#L62) · [mat2.c:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/mat2.c#L79)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_36b586c2af6f5616).

- [`math\linear\glmc_mat2_swap_row`](../../docs/core_catalog/bindings/math.lm2#L19178)

  **Форма вызова [`glmc_mat2_swap_row`](../../docs/core_catalog/bindings/math.lm2#L19178):**

  ```lm2
  math\linear\cglm\glmc_mat2_swap_row(input_mat input_row1 input_row2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat2.h:66](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/mat2.h#L66) · [mat2.c:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/mat2.c#L85)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a52d6324415fd947).

- [`math\linear\glmc_mat2_trace`](../../docs/core_catalog/bindings/math.lm2#L10203)

  **Форма вызова [`glmc_mat2_trace`](../../docs/core_catalog/bindings/math.lm2#L10203):**

  ```lm2
  math\linear\cglm\glmc_mat2_trace(input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat2.h:70](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/mat2.h#L70) · [mat2.c:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/mat2.c#L97)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9aefa6e6f419d2bf).

- [`math\linear\glmc_mat2_transpose`](../../docs/core_catalog/bindings/math.lm2#L10230)

  **Форма вызова [`glmc_mat2_transpose`](../../docs/core_catalog/bindings/math.lm2#L10230):**

  ```lm2
  math\linear\cglm\glmc_mat2_transpose(input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat2.h:50](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/mat2.h#L50) · [mat2.c:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/mat2.c#L61)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0494805f5214cfd3).

- [`math\linear\glmc_mat2_transpose_to`](../../docs/core_catalog/bindings/math.lm2#L10275)

  **Форма вызова [`glmc_mat2_transpose_to`](../../docs/core_catalog/bindings/math.lm2#L10275):**

  ```lm2
  math\linear\cglm\glmc_mat2_transpose_to(input_mat input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat2.h:46](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/mat2.h#L46) · [mat2.c:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/mat2.c#L55)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8d1a203f86ec8e9d).

- [`math\linear\glmc_mat2_zero`](../../docs/core_catalog/bindings/math.lm2#L10235)

  **Форма вызова [`glmc_mat2_zero`](../../docs/core_catalog/bindings/math.lm2#L10235):**

  ```lm2
  math\linear\cglm\glmc_mat2_zero(input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat2.h:34](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/mat2.h#L34) · [mat2.c:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/mat2.c#L37)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_25fefc31a227158f).

- [`math\linear\glms_mat2_`](../../docs/core_catalog/bindings/math.lm2#L10168)

  Возвращает mat2s(r) из pointer (src).

  **Результат:** [out] r — mat2s, созданный из raw pointer.

  **Форма вызова [`glms_mat2_`](../../docs/core_catalog/bindings/math.lm2#L10168):**

  ```lm2
  math\linear\cglm\glms_mat2_(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat2.h:49](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat2.h#L49) · [mat2.h:57](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat2.h#L57)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b59347749de576ef).

- [`math\linear\glms_mat2_det`](../../docs/core_catalog/bindings/math.lm2#L10331)

  **Форма вызова [`glms_mat2_det`](../../docs/core_catalog/bindings/math.lm2#L10331):**

  ```lm2
  math\linear\cglm\glms_mat2_det(input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat2.h:234](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat2.h#L234)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c0cfff768c4a8079).

- [`math\linear\glms_mat2_identity`](../../docs/core_catalog/bindings/math.lm2#L27678)

  **Форма вызова [`glms_mat2_identity`](../../docs/core_catalog/bindings/math.lm2#L27678):**

  ```lm2
  math\linear\cglm\glms_mat2_identity()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [mat2.h:81](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat2.h#L81)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0942bffae92199d7).

- [`math\linear\glms_mat2_identity_array`](../../docs/core_catalog/bindings/math.lm2#L17954)

  **Форма вызова [`glms_mat2_identity_array`](../../docs/core_catalog/bindings/math.lm2#L17954):**

  ```lm2
  math\linear\cglm\glms_mat2_identity_array(input_mats input_count)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat2.h:95](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat2.h#L95)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b80bc6bdb72d3021).

- [`math\linear\glms_mat2_inv`](../../docs/core_catalog/bindings/math.lm2#L10306)

  **Форма вызова [`glms_mat2_inv`](../../docs/core_catalog/bindings/math.lm2#L10306):**

  ```lm2
  math\linear\cglm\glms_mat2_inv(input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat2.h:189](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat2.h#L189)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f10b30359ae66aa1).

- [`math\linear\glms_mat2_make`](../../docs/core_catalog/bindings/math.lm2#L9550)

  **Форма вызова [`glms_mat2_make`](../../docs/core_catalog/bindings/math.lm2#L9550):**

  ```lm2
  math\linear\cglm\glms_mat2_make(input_src)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat2.h:57](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat2.h#L57)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a8ccfbc01c91d9ac).

- [`math\linear\glms_mat2_mul`](../../docs/core_catalog/bindings/math.lm2#L10322)

  **Форма вызова [`glms_mat2_mul`](../../docs/core_catalog/bindings/math.lm2#L10322):**

  ```lm2
  math\linear\cglm\glms_mat2_mul(input_m1 input_m2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat2.h:133](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat2.h#L133)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c79adfab5cd4d3f2).

- [`math\linear\glms_mat2_mulv`](../../docs/core_catalog/bindings/math.lm2#L19198)

  **Форма вызова [`glms_mat2_mulv`](../../docs/core_catalog/bindings/math.lm2#L19198):**

  ```lm2
  math\linear\cglm\glms_mat2_mulv(input_m input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat2.h:148](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat2.h#L148)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9aeb644e7b519a05).

- [`math\linear\glms_mat2_rmc`](../../docs/core_catalog/bindings/math.lm2#L23356)

  **Форма вызова [`glms_mat2_rmc`](../../docs/core_catalog/bindings/math.lm2#L23356):**

  ```lm2
  math\linear\cglm\glms_mat2_rmc(input_r input_m input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat2.h:270](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat2.h#L270)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_aef56ae6006b93bb).

- [`math\linear\glms_mat2_scale`](../../docs/core_catalog/bindings/math.lm2#L19210)

  **Форма вызова [`glms_mat2_scale`](../../docs/core_catalog/bindings/math.lm2#L19210):**

  ```lm2
  math\linear\cglm\glms_mat2_scale(input_m input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat2.h:176](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat2.h#L176)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f3e496a98d01c783).

- [`math\linear\glms_mat2_swap_col`](../../docs/core_catalog/bindings/math.lm2#L19224)

  **Форма вызова [`glms_mat2_swap_col`](../../docs/core_catalog/bindings/math.lm2#L19224):**

  ```lm2
  math\linear\cglm\glms_mat2_swap_col(input_mat input_col1 input_col2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat2.h:205](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat2.h#L205)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f62c04dd8d9e8721).

- [`math\linear\glms_mat2_swap_row`](../../docs/core_catalog/bindings/math.lm2#L19237)

  **Форма вызова [`glms_mat2_swap_row`](../../docs/core_catalog/bindings/math.lm2#L19237):**

  ```lm2
  math\linear\cglm\glms_mat2_swap_row(input_mat input_row1 input_row2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat2.h:220](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat2.h#L220)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5fbf08b23d9bcb94).

- [`math\linear\glms_mat2_trace`](../../docs/core_catalog/bindings/math.lm2#L10336)

  **Форма вызова [`glms_mat2_trace`](../../docs/core_catalog/bindings/math.lm2#L10336):**

  ```lm2
  math\linear\cglm\glms_mat2_trace(input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat2.h:250](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat2.h#L250)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b1f48a405ab94c12).

- [`math\linear\glms_mat2_transpose`](../../docs/core_catalog/bindings/math.lm2#L10311)

  **Форма вызова [`glms_mat2_transpose`](../../docs/core_catalog/bindings/math.lm2#L10311):**

  ```lm2
  math\linear\cglm\glms_mat2_transpose(input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat2.h:162](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat2.h#L162)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7f60f74d1b29d98d).

- [`math\linear\glms_mat2_zero`](../../docs/core_catalog/bindings/math.lm2#L27683)

  **Форма вызова [`glms_mat2_zero`](../../docs/core_catalog/bindings/math.lm2#L27683):**

  ```lm2
  math\linear\cglm\glms_mat2_zero()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [mat2.h:111](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat2.h#L111)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_bd7873c62219cc3e).

<a id="family-rectangular"></a>
### Прямоугольные матрицы

| Аргументы | Назначение и использование |
| --- | --- |
| `m`, `src`, `m1`, `m2` | Матрицы cglm хранят столбцы: `matCxR` содержит C столбцов по R элементов. При умножении `m1 × m2` число столбцов первой совпадает с числом строк второй. |
| `dest` | Место для результата соответствующего размера. `glms_*` возвращает матрицу-структуру значением; транспонирование без отдельного назначения меняет исходную квадратную матрицу. |
| `v`, `s` | `v` — входной вектор, `s` — скаляр масштаба; `last` дополняет vec3 четвёртым компонентом при умножении на mat4. |

- [`math\linear\mat2x3_copy`](../../docs/core_catalog/bindings/math.lm2#L10368)

  Скопируйте mat2x3 (src) в mat2x3 (dest).

  **Форма вызова [`glm_mat2x3_copy`](../../docs/core_catalog/bindings/math.lm2#L10368):**

  ```lm2
  math\linear\cglm\mat2x3_copy(input_src input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat2x3.h:33](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat2x3.h#L33) · [mat2x3.h:41](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat2x3.h#L41)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7cc26f4f38d5d23d).

- [`math\linear\mat2x3_make`](../../docs/core_catalog/bindings/math.lm2#L18081)

  Создайте mat2x3 (dest) из pointer (src).

  **Форма вызова [`glm_mat2x3_make`](../../docs/core_catalog/bindings/math.lm2#L18081):**

  ```lm2
  math\linear\cglm\mat2x3_make(input_src input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat2x3.h:58](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat2x3.h#L58) · [mat2x3.h:66](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat2x3.h#L66)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_00d63175fe8b9701).

- [`math\linear\mat2x3_mul`](../../docs/core_catalog/bindings/math.lm2#L19276)

  Умножьте mat2x3 (m1) на mat3x2 (m2) и сохраните в mat3 (dest).

  **Пример из документации:**

  ```c
  glm_mat2x3_mul(mat2x3, mat3x2, mat3);
  ```

  Пример из документации закреплённой версии исходников; здесь не запускался.

  **Форма вызова [`glm_mat2x3_mul`](../../docs/core_catalog/bindings/math.lm2#L19276):**

  ```lm2
  math\linear\cglm\mat2x3_mul(input_m1 input_m2 input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat2x3.h:76](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat2x3.h#L76) · [mat2x3.h:89](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat2x3.h#L89)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0fab656baeaa16c6).

- [`math\linear\mat2x3_mulv`](../../docs/core_catalog/bindings/math.lm2#L19297)

  Умножьте mat2x3 (m) на vec2 (v) и сохраните в vec3 (dest).

  **Форма вызова [`glm_mat2x3_mulv`](../../docs/core_catalog/bindings/math.lm2#L19297):**

  ```lm2
  math\linear\cglm\mat2x3_mulv(input_m input_v input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat2x3.h:110](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat2x3.h#L110) · [mat2x3.h:119](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat2x3.h#L119)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b7fbd0e718f30184).

- [`math\linear\mat2x3_scale`](../../docs/core_catalog/bindings/math.lm2#L19315)

  Умножьте mat2x3 (m) на скалярную константу (s).

  **Форма вызова [`glm_mat2x3_scale`](../../docs/core_catalog/bindings/math.lm2#L19315):**

  ```lm2
  math\linear\cglm\mat2x3_scale(input_m input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat2x3.h:141](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat2x3.h#L141) · [mat2x3.h:149](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat2x3.h#L149)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c86efd9320dfe1ed).

- [`math\linear\mat2x3_transpose`](../../docs/core_catalog/bindings/math.lm2#L19255)

  Транспонируйте mat2x3 (src) и сохраните в mat3x2 (dest).

  **Форма вызова [`glm_mat2x3_transpose`](../../docs/core_catalog/bindings/math.lm2#L19255):**

  ```lm2
  math\linear\cglm\mat2x3_transpose(input_src input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat2x3.h:127](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat2x3.h#L127) · [mat2x3.h:135](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat2x3.h#L135)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_aacbab178783b73e).

- [`math\linear\mat2x3_zero`](../../docs/core_catalog/bindings/math.lm2#L10351)

  Обнулить mat2x3 (m).

  **Форма вызова [`glm_mat2x3_zero`](../../docs/core_catalog/bindings/math.lm2#L10351):**

  ```lm2
  math\linear\cglm\mat2x3_zero(input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat2x3.h:46](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat2x3.h#L46) · [mat2x3.h:53](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat2x3.h#L53)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_395fc787ae547083).

- [`math\linear\mat2x4_copy`](../../docs/core_catalog/bindings/math.lm2#L10410)

  Скопируйте mat2x4 (src) в mat2x4 (dest).

  **Форма вызова [`glm_mat2x4_copy`](../../docs/core_catalog/bindings/math.lm2#L10410):**

  ```lm2
  math\linear\cglm\mat2x4_copy(input_src input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat2x4.h:34](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat2x4.h#L34) · [mat2x4.h:42](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat2x4.h#L42)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_869965dbef194194).

- [`math\linear\mat2x4_make`](../../docs/core_catalog/bindings/math.lm2#L18099)

  Создайте mat2x4 (dest) из pointer (src).

  **Форма вызова [`glm_mat2x4_make`](../../docs/core_catalog/bindings/math.lm2#L18099):**

  ```lm2
  math\linear\cglm\mat2x4_make(input_src input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat2x4.h:59](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat2x4.h#L59) · [mat2x4.h:67](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat2x4.h#L67)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_63e37dea0c3b288f).

- [`math\linear\mat2x4_mul`](../../docs/core_catalog/bindings/math.lm2#L19390)

  Умножьте mat2x4 (m1) на mat4x2 (m2) и сохраните в mat4 (dest).

  **Пример из документации:**

  ```c
  glm_mat2x4_mul(mat2x4, mat4x2, mat4);
  ```

  Пример из документации закреплённой версии исходников; здесь не запускался.

  **Форма вызова [`glm_mat2x4_mul`](../../docs/core_catalog/bindings/math.lm2#L19390):**

  ```lm2
  math\linear\cglm\mat2x4_mul(input_m1 input_m2 input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat2x4.h:79](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat2x4.h#L79) · [mat2x4.h:92](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat2x4.h#L92)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1cef7bab150ea43c).

- [`math\linear\mat2x4_mulv`](../../docs/core_catalog/bindings/math.lm2#L19411)

  Умножьте mat2x4 (m) на vec2 (v) и сохраните в vec4 (dest).

  **Форма вызова [`glm_mat2x4_mulv`](../../docs/core_catalog/bindings/math.lm2#L19411):**

  ```lm2
  math\linear\cglm\mat2x4_mulv(input_m input_v input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat2x4.h:122](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat2x4.h#L122) · [mat2x4.h:131](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat2x4.h#L131)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c8cdf0a3cc5a8a11).

- [`math\linear\mat2x4_scale`](../../docs/core_catalog/bindings/math.lm2#L19429)

  Умножьте mat2x4 (m) на скалярную константу (s).

  **Форма вызова [`glm_mat2x4_scale`](../../docs/core_catalog/bindings/math.lm2#L19429):**

  ```lm2
  math\linear\cglm\mat2x4_scale(input_m input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat2x4.h:155](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat2x4.h#L155) · [mat2x4.h:163](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat2x4.h#L163)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0a8b65f7a27230f0).

- [`math\linear\mat2x4_transpose`](../../docs/core_catalog/bindings/math.lm2#L19369)

  Транспонируйте mat2x4 (src) и сохраните в mat4x2 (dest).

  **Форма вызова [`glm_mat2x4_transpose`](../../docs/core_catalog/bindings/math.lm2#L19369):**

  ```lm2
  math\linear\cglm\mat2x4_transpose(input_src input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat2x4.h:140](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat2x4.h#L140) · [mat2x4.h:148](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat2x4.h#L148)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2e832cbec0397df7).

- [`math\linear\mat2x4_zero`](../../docs/core_catalog/bindings/math.lm2#L10393)

  Обнулить mat2x4 (m).

  **Форма вызова [`glm_mat2x4_zero`](../../docs/core_catalog/bindings/math.lm2#L10393):**

  ```lm2
  math\linear\cglm\mat2x4_zero(input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat2x4.h:47](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat2x4.h#L47) · [mat2x4.h:54](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat2x4.h#L54)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a45618ea874ad5ea).

- [`math\linear\mat3x2_copy`](../../docs/core_catalog/bindings/math.lm2#L10665)

  Скопируйте mat3x2 (src) в mat3x2 (dest).

  **Форма вызова [`glm_mat3x2_copy`](../../docs/core_catalog/bindings/math.lm2#L10665):**

  ```lm2
  math\linear\cglm\mat3x2_copy(input_src input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat3x2.h:33](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat3x2.h#L33) · [mat3x2.h:41](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat3x2.h#L41)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c15e5a293fd5fea9).

- [`math\linear\mat3x2_make`](../../docs/core_catalog/bindings/math.lm2#L18135)

  Создайте mat3x2 (dest) из pointer (src).

  **Форма вызова [`glm_mat3x2_make`](../../docs/core_catalog/bindings/math.lm2#L18135):**

  ```lm2
  math\linear\cglm\mat3x2_make(input_src input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat3x2.h:59](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat3x2.h#L59) · [mat3x2.h:67](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat3x2.h#L67)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_fd2ca841b95b3ad1).

- [`math\linear\mat3x2_mul`](../../docs/core_catalog/bindings/math.lm2#L20046)

  Умножьте mat3x2 (m1) на mat2x3 (m2) и сохраните в mat2 (dest).

  **Пример из документации:**

  ```c
  glm_mat3x2_mul(mat3x2, mat2x3, mat2);
  ```

  Пример из документации закреплённой версии исходников; здесь не запускался.

  **Форма вызова [`glm_mat3x2_mul`](../../docs/core_catalog/bindings/math.lm2#L20046):**

  ```lm2
  math\linear\cglm\mat3x2_mul(input_m1 input_m2 input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat3x2.h:78](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat3x2.h#L78) · [mat3x2.h:91](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat3x2.h#L91)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4e42a53e227ec464).

- [`math\linear\mat3x2_mulv`](../../docs/core_catalog/bindings/math.lm2#L20067)

  Умножьте mat3x2 (m) на vec3 (v) и сохраните в vec2 (dest).

  **Форма вызова [`glm_mat3x2_mulv`](../../docs/core_catalog/bindings/math.lm2#L20067):**

  ```lm2
  math\linear\cglm\mat3x2_mulv(input_m input_v input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat3x2.h:106](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat3x2.h#L106) · [mat3x2.h:115](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat3x2.h#L115)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3eaa33fd789add7c).

- [`math\linear\mat3x2_scale`](../../docs/core_catalog/bindings/math.lm2#L20085)

  Умножьте mat3x2 (m) на скалярную константу (s).

  **Форма вызова [`glm_mat3x2_scale`](../../docs/core_catalog/bindings/math.lm2#L20085):**

  ```lm2
  math\linear\cglm\mat3x2_scale(input_m input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat3x2.h:135](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat3x2.h#L135) · [mat3x2.h:143](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat3x2.h#L143)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_18c603244b1e8e81).

- [`math\linear\mat3x2_transpose`](../../docs/core_catalog/bindings/math.lm2#L20025)

  Транспонируйте mat3x2 (src) и сохраните в mat2x3 (dest).

  **Форма вызова [`glm_mat3x2_transpose`](../../docs/core_catalog/bindings/math.lm2#L20025):**

  ```lm2
  math\linear\cglm\mat3x2_transpose(input_src input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat3x2.h:122](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat3x2.h#L122) · [mat3x2.h:130](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat3x2.h#L130)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_91ebee91f687a369).

- [`math\linear\mat3x2_zero`](../../docs/core_catalog/bindings/math.lm2#L10648)

  Обнулите mat3x2 (м).

  **Форма вызова [`glm_mat3x2_zero`](../../docs/core_catalog/bindings/math.lm2#L10648):**

  ```lm2
  math\linear\cglm\mat3x2_zero(input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat3x2.h:47](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat3x2.h#L47) · [mat3x2.h:54](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat3x2.h#L54)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_91b9951f82e50e3d).

- [`math\linear\mat3x4_copy`](../../docs/core_catalog/bindings/math.lm2#L10707)

  Скопируйте mat3x4 (src) в mat3x4 (dest).

  **Форма вызова [`glm_mat3x4_copy`](../../docs/core_catalog/bindings/math.lm2#L10707):**

  ```lm2
  math\linear\cglm\mat3x4_copy(input_src input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat3x4.h:35](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat3x4.h#L35) · [mat3x4.h:43](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat3x4.h#L43)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_54a95d67d2df790f).

- [`math\linear\mat3x4_make`](../../docs/core_catalog/bindings/math.lm2#L18153)

  Создайте mat3x4 (dest) из pointer (src).

  **Форма вызова [`glm_mat3x4_make`](../../docs/core_catalog/bindings/math.lm2#L18153):**

  ```lm2
  math\linear\cglm\mat3x4_make(input_src input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat3x4.h:61](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat3x4.h#L61) · [mat3x4.h:69](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat3x4.h#L69)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_077fd918ec3c7545).

- [`math\linear\mat3x4_mul`](../../docs/core_catalog/bindings/math.lm2#L20160)

  Умножьте mat3x4 (m1) на mat4x3 (m2) и сохраните в mat4 (dest).

  **Пример из документации:**

  ```c
  glm_mat3x4_mul(mat3x4, mat4x3, mat4);
  ```

  Пример из документации закреплённой версии исходников; здесь не запускался.

  **Форма вызова [`glm_mat3x4_mul`](../../docs/core_catalog/bindings/math.lm2#L20160):**

  ```lm2
  math\linear\cglm\mat3x4_mul(input_m1 input_m2 input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat3x4.h:86](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat3x4.h#L86) · [mat3x4.h:99](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat3x4.h#L99)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_758ee3a8a1f096e3).

- [`math\linear\mat3x4_mulv`](../../docs/core_catalog/bindings/math.lm2#L20181)

  Умножьте mat3x4 (m) на vec3 (v) и сохраните в vec4 (dest).

  **Форма вызова [`glm_mat3x4_mulv`](../../docs/core_catalog/bindings/math.lm2#L20181):**

  ```lm2
  math\linear\cglm\mat3x4_mulv(input_m input_v input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat3x4.h:130](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat3x4.h#L130) · [mat3x4.h:139](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat3x4.h#L139)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_54f06cf25474b22b).

- [`math\linear\mat3x4_scale`](../../docs/core_catalog/bindings/math.lm2#L20199)

  Умножьте mat3x4 (m) на скалярную константу (s).

  **Форма вызова [`glm_mat3x4_scale`](../../docs/core_catalog/bindings/math.lm2#L20199):**

  ```lm2
  math\linear\cglm\mat3x4_scale(input_m input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat3x4.h:163](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat3x4.h#L163) · [mat3x4.h:171](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat3x4.h#L171)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_66d66bfd0db850cb).

- [`math\linear\mat3x4_transpose`](../../docs/core_catalog/bindings/math.lm2#L20139)

  Транспонируйте mat3x4 (src) и сохраните в mat4x3 (dest).

  **Форма вызова [`glm_mat3x4_transpose`](../../docs/core_catalog/bindings/math.lm2#L20139):**

  ```lm2
  math\linear\cglm\mat3x4_transpose(input_src input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat3x4.h:148](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat3x4.h#L148) · [mat3x4.h:156](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat3x4.h#L156)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9bf341b899f730c8).

- [`math\linear\mat3x4_zero`](../../docs/core_catalog/bindings/math.lm2#L10690)

  Обнулите mat3x4 (m).

  **Форма вызова [`glm_mat3x4_zero`](../../docs/core_catalog/bindings/math.lm2#L10690):**

  ```lm2
  math\linear\cglm\mat3x4_zero(input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat3x4.h:49](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat3x4.h#L49) · [mat3x4.h:56](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat3x4.h#L56)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ec1da40543064d67).

- [`math\linear\mat4x2_copy`](../../docs/core_catalog/bindings/math.lm2#L11334)

  Скопируйте mat4x2 (src) в mat4x2 (dest).

  **Форма вызова [`glm_mat4x2_copy`](../../docs/core_catalog/bindings/math.lm2#L11334):**

  ```lm2
  math\linear\cglm\mat4x2_copy(input_src input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat4x2.h:33](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat4x2.h#L33) · [mat4x2.h:41](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat4x2.h#L41)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5b88cdb54d7bed9d).

- [`math\linear\mat4x2_make`](../../docs/core_catalog/bindings/math.lm2#L18189)

  Создайте mat4x2 (dest) из pointer (src).

  **Форма вызова [`glm_mat4x2_make`](../../docs/core_catalog/bindings/math.lm2#L18189):**

  ```lm2
  math\linear\cglm\mat4x2_make(input_src input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat4x2.h:60](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat4x2.h#L60) · [mat4x2.h:68](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat4x2.h#L68)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5d4357ff05246cad).

- [`math\linear\mat4x2_mul`](../../docs/core_catalog/bindings/math.lm2#L22767)

  Умножьте mat4x2 (m1) на mat2x4 (m2) и сохраните в mat2 (dest).

  **Пример из документации:**

  ```c
  glm_mat4x2_mul(mat4x2, mat2x4, mat2);
  ```

  Пример из документации закреплённой версии исходников; здесь не запускался.

  **Форма вызова [`glm_mat4x2_mul`](../../docs/core_catalog/bindings/math.lm2#L22767):**

  ```lm2
  math\linear\cglm\mat4x2_mul(input_m1 input_m2 input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat4x2.h:82](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat4x2.h#L82) · [mat4x2.h:95](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat4x2.h#L95)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_291e523f41d01abf).

- [`math\linear\mat4x2_mulv`](../../docs/core_catalog/bindings/math.lm2#L22788)

  Умножьте mat4x2 (m) на vec4 (v) и сохраните в vec2 (dest).

  **Форма вызова [`glm_mat4x2_mulv`](../../docs/core_catalog/bindings/math.lm2#L22788):**

  ```lm2
  math\linear\cglm\mat4x2_mulv(input_m input_v input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat4x2.h:111](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat4x2.h#L111) · [mat4x2.h:120](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat4x2.h#L120)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4fa55b78f0157dc8).

- [`math\linear\mat4x2_scale`](../../docs/core_catalog/bindings/math.lm2#L22806)

  Умножьте mat4x2 (m) на скалярную константу (s).

  **Форма вызова [`glm_mat4x2_scale`](../../docs/core_catalog/bindings/math.lm2#L22806):**

  ```lm2
  math\linear\cglm\mat4x2_scale(input_m input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat4x2.h:140](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat4x2.h#L140) · [mat4x2.h:148](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat4x2.h#L148)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_21c4411e6101f384).

- [`math\linear\mat4x2_transpose`](../../docs/core_catalog/bindings/math.lm2#L22736)

  Транспонируйте mat4x2 (src) и сохраните в mat2x4 (dest).

  **Форма вызова [`glm_mat4x2_transpose`](../../docs/core_catalog/bindings/math.lm2#L22736):**

  ```lm2
  math\linear\cglm\mat4x2_transpose(input_m input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat4x2.h:127](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat4x2.h#L127) · [mat4x2.h:135](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat4x2.h#L135)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_dd9049287cd943c3).

- [`math\linear\mat4x2_zero`](../../docs/core_catalog/bindings/math.lm2#L11317)

  Обнулите mat4x2 (м).

  **Форма вызова [`glm_mat4x2_zero`](../../docs/core_catalog/bindings/math.lm2#L11317):**

  ```lm2
  math\linear\cglm\mat4x2_zero(input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat4x2.h:48](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat4x2.h#L48) · [mat4x2.h:55](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat4x2.h#L55)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_57c81069eca5413e).

- [`math\linear\mat4x3_copy`](../../docs/core_catalog/bindings/math.lm2#L11376)

  Скопируйте mat4x3 (src) в mat4x3 (dest).

  **Форма вызова [`glm_mat4x3_copy`](../../docs/core_catalog/bindings/math.lm2#L11376):**

  ```lm2
  math\linear\cglm\mat4x3_copy(input_src input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat4x3.h:34](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat4x3.h#L34) · [mat4x3.h:42](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat4x3.h#L42)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d893df9b900af85c).

- [`math\linear\mat4x3_make`](../../docs/core_catalog/bindings/math.lm2#L18207)

  Создайте mat4x3 (dest) из pointer (src).

  **Форма вызова [`glm_mat4x3_make`](../../docs/core_catalog/bindings/math.lm2#L18207):**

  ```lm2
  math\linear\cglm\mat4x3_make(input_src input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat4x3.h:61](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat4x3.h#L61) · [mat4x3.h:69](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat4x3.h#L69)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d7d74ae6dd7d88bd).

- [`math\linear\mat4x3_mul`](../../docs/core_catalog/bindings/math.lm2#L22881)

  Умножьте mat4x3 (m1) на mat3x4 (m2) и сохраните в mat3 (dest).

  **Пример из документации:**

  ```c
  glm_mat4x3_mul(mat4x3, mat3x4, mat3);
  ```

  Пример из документации закреплённой версии исходников; здесь не запускался.

  **Форма вызова [`glm_mat4x3_mul`](../../docs/core_catalog/bindings/math.lm2#L22881):**

  ```lm2
  math\linear\cglm\mat4x3_mul(input_m1 input_m2 input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat4x3.h:87](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat4x3.h#L87) · [mat4x3.h:100](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat4x3.h#L100)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ed22010a4e210767).

- [`math\linear\mat4x3_mulv`](../../docs/core_catalog/bindings/math.lm2#L22902)

  Умножьте mat4x3 (m) на vec4 (v) и сохраните в vec3 (dest).

  **Форма вызова [`glm_mat4x3_mulv`](../../docs/core_catalog/bindings/math.lm2#L22902):**

  ```lm2
  math\linear\cglm\mat4x3_mulv(input_m input_v input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat4x3.h:123](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat4x3.h#L123) · [mat4x3.h:132](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat4x3.h#L132)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6a7ee84123b7a17a).

- [`math\linear\mat4x3_scale`](../../docs/core_catalog/bindings/math.lm2#L22920)

  Умножьте mat4x3 (m) на скалярную константу (s).

  **Форма вызова [`glm_mat4x3_scale`](../../docs/core_catalog/bindings/math.lm2#L22920):**

  ```lm2
  math\linear\cglm\mat4x3_scale(input_m input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat4x3.h:154](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat4x3.h#L154) · [mat4x3.h:162](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat4x3.h#L162)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c8cce4fac7dbcd63).

- [`math\linear\mat4x3_transpose`](../../docs/core_catalog/bindings/math.lm2#L22860)

  Транспонируйте mat4x3 (src) и сохраните в mat3x4 (dest).

  **Форма вызова [`glm_mat4x3_transpose`](../../docs/core_catalog/bindings/math.lm2#L22860):**

  ```lm2
  math\linear\cglm\mat4x3_transpose(input_src input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat4x3.h:140](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat4x3.h#L140) · [mat4x3.h:148](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat4x3.h#L148)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a55863dd00667228).

- [`math\linear\mat4x3_zero`](../../docs/core_catalog/bindings/math.lm2#L11359)

  Обнулите mat4x3 (м).

  **Форма вызова [`glm_mat4x3_zero`](../../docs/core_catalog/bindings/math.lm2#L11359):**

  ```lm2
  math\linear\cglm\mat4x3_zero(input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat4x3.h:49](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat4x3.h#L49) · [mat4x3.h:56](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat4x3.h#L56)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_59ccb4fad49c69d4).

- [`math\linear\glmc_mat2x3_copy`](../../docs/core_catalog/bindings/math.lm2#L10361)

  **Форма вызова [`glmc_mat2x3_copy`](../../docs/core_catalog/bindings/math.lm2#L10361):**

  ```lm2
  math\linear\cglm\glmc_mat2x3_copy(input_src input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat2x3.h:18](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/mat2x3.h#L18) · [mat2x3.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/mat2x3.c#L13)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_671769b4484fe302).

- [`math\linear\glmc_mat2x3_make`](../../docs/core_catalog/bindings/math.lm2#L18074)

  **Форма вызова [`glmc_mat2x3_make`](../../docs/core_catalog/bindings/math.lm2#L18074):**

  ```lm2
  math\linear\cglm\glmc_mat2x3_make(input_src input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat2x3.h:26](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/mat2x3.h#L26) · [mat2x3.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/mat2x3.c#L25)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_91512155a8df7e99).

- [`math\linear\glmc_mat2x3_mul`](../../docs/core_catalog/bindings/math.lm2#L19268)

  **Форма вызова [`glmc_mat2x3_mul`](../../docs/core_catalog/bindings/math.lm2#L19268):**

  ```lm2
  math\linear\cglm\glmc_mat2x3_mul(input_m1 input_m2 input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat2x3.h:30](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/mat2x3.h#L30) · [mat2x3.c:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/mat2x3.c#L31)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e746da63cc56c528).

- [`math\linear\glmc_mat2x3_mulv`](../../docs/core_catalog/bindings/math.lm2#L19289)

  **Форма вызова [`glmc_mat2x3_mulv`](../../docs/core_catalog/bindings/math.lm2#L19289):**

  ```lm2
  math\linear\cglm\glmc_mat2x3_mulv(input_m input_v input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat2x3.h:34](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/mat2x3.h#L34) · [mat2x3.c:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/mat2x3.c#L37)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_dcec8ccb272f8df4).

- [`math\linear\glmc_mat2x3_scale`](../../docs/core_catalog/bindings/math.lm2#L19308)

  **Форма вызова [`glmc_mat2x3_scale`](../../docs/core_catalog/bindings/math.lm2#L19308):**

  ```lm2
  math\linear\cglm\glmc_mat2x3_scale(input_m input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat2x3.h:42](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/mat2x3.h#L42) · [mat2x3.c:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/mat2x3.c#L49)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d4880231784e246e).

- [`math\linear\glmc_mat2x3_transpose`](../../docs/core_catalog/bindings/math.lm2#L19248)

  **Форма вызова [`glmc_mat2x3_transpose`](../../docs/core_catalog/bindings/math.lm2#L19248):**

  ```lm2
  math\linear\cglm\glmc_mat2x3_transpose(input_src input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat2x3.h:38](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/mat2x3.h#L38) · [mat2x3.c:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/mat2x3.c#L43)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8c965d24fddeb85e).

- [`math\linear\glmc_mat2x3_zero`](../../docs/core_catalog/bindings/math.lm2#L10345)

  **Форма вызова [`glmc_mat2x3_zero`](../../docs/core_catalog/bindings/math.lm2#L10345):**

  ```lm2
  math\linear\cglm\glmc_mat2x3_zero(input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat2x3.h:22](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/mat2x3.h#L22)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_eaeaad4fbcda885f).

- [`math\linear\glmc_mat2x4_copy`](../../docs/core_catalog/bindings/math.lm2#L10403)

  **Форма вызова [`glmc_mat2x4_copy`](../../docs/core_catalog/bindings/math.lm2#L10403):**

  ```lm2
  math\linear\cglm\glmc_mat2x4_copy(input_src input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat2x4.h:18](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/mat2x4.h#L18) · [mat2x4.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/mat2x4.c#L13)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_aa5ebbcaa355c663).

- [`math\linear\glmc_mat2x4_make`](../../docs/core_catalog/bindings/math.lm2#L18092)

  **Форма вызова [`glmc_mat2x4_make`](../../docs/core_catalog/bindings/math.lm2#L18092):**

  ```lm2
  math\linear\cglm\glmc_mat2x4_make(input_src input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat2x4.h:26](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/mat2x4.h#L26) · [mat2x4.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/mat2x4.c#L25)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2e4523752bef6a3c).

- [`math\linear\glmc_mat2x4_mul`](../../docs/core_catalog/bindings/math.lm2#L19382)

  **Форма вызова [`glmc_mat2x4_mul`](../../docs/core_catalog/bindings/math.lm2#L19382):**

  ```lm2
  math\linear\cglm\glmc_mat2x4_mul(input_m1 input_m2 input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat2x4.h:30](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/mat2x4.h#L30) · [mat2x4.c:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/mat2x4.c#L31)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5e5d6bb7d84f4cc6).

- [`math\linear\glmc_mat2x4_mulv`](../../docs/core_catalog/bindings/math.lm2#L19403)

  **Форма вызова [`glmc_mat2x4_mulv`](../../docs/core_catalog/bindings/math.lm2#L19403):**

  ```lm2
  math\linear\cglm\glmc_mat2x4_mulv(input_m input_v input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat2x4.h:34](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/mat2x4.h#L34) · [mat2x4.c:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/mat2x4.c#L37)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a9cf2a3b7153ef35).

- [`math\linear\glmc_mat2x4_scale`](../../docs/core_catalog/bindings/math.lm2#L19422)

  **Форма вызова [`glmc_mat2x4_scale`](../../docs/core_catalog/bindings/math.lm2#L19422):**

  ```lm2
  math\linear\cglm\glmc_mat2x4_scale(input_m input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat2x4.h:42](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/mat2x4.h#L42) · [mat2x4.c:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/mat2x4.c#L49)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_26f0c13ff2cb0419).

- [`math\linear\glmc_mat2x4_transpose`](../../docs/core_catalog/bindings/math.lm2#L19362)

  **Форма вызова [`glmc_mat2x4_transpose`](../../docs/core_catalog/bindings/math.lm2#L19362):**

  ```lm2
  math\linear\cglm\glmc_mat2x4_transpose(input_src input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat2x4.h:38](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/mat2x4.h#L38) · [mat2x4.c:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/mat2x4.c#L43)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d55d065dede6b89b).

- [`math\linear\glmc_mat2x4_zero`](../../docs/core_catalog/bindings/math.lm2#L10387)

  **Форма вызова [`glmc_mat2x4_zero`](../../docs/core_catalog/bindings/math.lm2#L10387):**

  ```lm2
  math\linear\cglm\glmc_mat2x4_zero(input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat2x4.h:22](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/mat2x4.h#L22)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4043c6d4619ee746).

- [`math\linear\glmc_mat3x2_copy`](../../docs/core_catalog/bindings/math.lm2#L10658)

  **Форма вызова [`glmc_mat3x2_copy`](../../docs/core_catalog/bindings/math.lm2#L10658):**

  ```lm2
  math\linear\cglm\glmc_mat3x2_copy(input_src input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat3x2.h:18](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/mat3x2.h#L18) · [mat3x2.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/mat3x2.c#L13)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b2ac8bef7b055f18).

- [`math\linear\glmc_mat3x2_make`](../../docs/core_catalog/bindings/math.lm2#L18128)

  **Форма вызова [`glmc_mat3x2_make`](../../docs/core_catalog/bindings/math.lm2#L18128):**

  ```lm2
  math\linear\cglm\glmc_mat3x2_make(input_src input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat3x2.h:26](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/mat3x2.h#L26) · [mat3x2.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/mat3x2.c#L25)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d011905d742796c6).

- [`math\linear\glmc_mat3x2_mul`](../../docs/core_catalog/bindings/math.lm2#L20038)

  **Форма вызова [`glmc_mat3x2_mul`](../../docs/core_catalog/bindings/math.lm2#L20038):**

  ```lm2
  math\linear\cglm\glmc_mat3x2_mul(input_m1 input_m2 input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat3x2.h:30](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/mat3x2.h#L30) · [mat3x2.c:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/mat3x2.c#L31)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e471ed098ed32b06).

- [`math\linear\glmc_mat3x2_mulv`](../../docs/core_catalog/bindings/math.lm2#L20059)

  **Форма вызова [`glmc_mat3x2_mulv`](../../docs/core_catalog/bindings/math.lm2#L20059):**

  ```lm2
  math\linear\cglm\glmc_mat3x2_mulv(input_m input_v input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat3x2.h:34](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/mat3x2.h#L34) · [mat3x2.c:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/mat3x2.c#L37)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f6bc94be61280169).

- [`math\linear\glmc_mat3x2_scale`](../../docs/core_catalog/bindings/math.lm2#L20078)

  **Форма вызова [`glmc_mat3x2_scale`](../../docs/core_catalog/bindings/math.lm2#L20078):**

  ```lm2
  math\linear\cglm\glmc_mat3x2_scale(input_m input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat3x2.h:42](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/mat3x2.h#L42) · [mat3x2.c:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/mat3x2.c#L49)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_27bb171056f57dae).

- [`math\linear\glmc_mat3x2_transpose`](../../docs/core_catalog/bindings/math.lm2#L20018)

  **Форма вызова [`glmc_mat3x2_transpose`](../../docs/core_catalog/bindings/math.lm2#L20018):**

  ```lm2
  math\linear\cglm\glmc_mat3x2_transpose(input_src input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat3x2.h:38](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/mat3x2.h#L38) · [mat3x2.c:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/mat3x2.c#L43)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b1ff72f0b4bc9f37).

- [`math\linear\glmc_mat3x2_zero`](../../docs/core_catalog/bindings/math.lm2#L10642)

  **Форма вызова [`glmc_mat3x2_zero`](../../docs/core_catalog/bindings/math.lm2#L10642):**

  ```lm2
  math\linear\cglm\glmc_mat3x2_zero(input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat3x2.h:22](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/mat3x2.h#L22)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_84abc867bf421ce9).

- [`math\linear\glmc_mat3x4_copy`](../../docs/core_catalog/bindings/math.lm2#L10700)

  **Форма вызова [`glmc_mat3x4_copy`](../../docs/core_catalog/bindings/math.lm2#L10700):**

  ```lm2
  math\linear\cglm\glmc_mat3x4_copy(input_src input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat3x4.h:18](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/mat3x4.h#L18) · [mat3x4.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/mat3x4.c#L13)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0c5ccd630d095aec).

- [`math\linear\glmc_mat3x4_make`](../../docs/core_catalog/bindings/math.lm2#L18146)

  **Форма вызова [`glmc_mat3x4_make`](../../docs/core_catalog/bindings/math.lm2#L18146):**

  ```lm2
  math\linear\cglm\glmc_mat3x4_make(input_src input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat3x4.h:26](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/mat3x4.h#L26) · [mat3x4.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/mat3x4.c#L25)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_addf70237b710827).

- [`math\linear\glmc_mat3x4_mul`](../../docs/core_catalog/bindings/math.lm2#L20152)

  **Форма вызова [`glmc_mat3x4_mul`](../../docs/core_catalog/bindings/math.lm2#L20152):**

  ```lm2
  math\linear\cglm\glmc_mat3x4_mul(input_m1 input_m2 input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat3x4.h:30](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/mat3x4.h#L30) · [mat3x4.c:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/mat3x4.c#L31)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2fb7ecc1b0d45f51).

- [`math\linear\glmc_mat3x4_mulv`](../../docs/core_catalog/bindings/math.lm2#L20173)

  **Форма вызова [`glmc_mat3x4_mulv`](../../docs/core_catalog/bindings/math.lm2#L20173):**

  ```lm2
  math\linear\cglm\glmc_mat3x4_mulv(input_m input_v input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat3x4.h:34](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/mat3x4.h#L34) · [mat3x4.c:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/mat3x4.c#L37)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a5c2885b99079cc7).

- [`math\linear\glmc_mat3x4_scale`](../../docs/core_catalog/bindings/math.lm2#L20192)

  **Форма вызова [`glmc_mat3x4_scale`](../../docs/core_catalog/bindings/math.lm2#L20192):**

  ```lm2
  math\linear\cglm\glmc_mat3x4_scale(input_m input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat3x4.h:42](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/mat3x4.h#L42) · [mat3x4.c:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/mat3x4.c#L49)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_add4aca5f17ab9c1).

- [`math\linear\glmc_mat3x4_transpose`](../../docs/core_catalog/bindings/math.lm2#L20132)

  **Форма вызова [`glmc_mat3x4_transpose`](../../docs/core_catalog/bindings/math.lm2#L20132):**

  ```lm2
  math\linear\cglm\glmc_mat3x4_transpose(input_src input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat3x4.h:38](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/mat3x4.h#L38) · [mat3x4.c:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/mat3x4.c#L43)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4ecd1f023ffcff76).

- [`math\linear\glmc_mat3x4_zero`](../../docs/core_catalog/bindings/math.lm2#L10684)

  **Форма вызова [`glmc_mat3x4_zero`](../../docs/core_catalog/bindings/math.lm2#L10684):**

  ```lm2
  math\linear\cglm\glmc_mat3x4_zero(input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat3x4.h:22](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/mat3x4.h#L22)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_57ddd417430eabc6).

- [`math\linear\glmc_mat4x2_copy`](../../docs/core_catalog/bindings/math.lm2#L11327)

  **Форма вызова [`glmc_mat4x2_copy`](../../docs/core_catalog/bindings/math.lm2#L11327):**

  ```lm2
  math\linear\cglm\glmc_mat4x2_copy(input_src input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat4x2.h:18](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/mat4x2.h#L18) · [mat4x2.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/mat4x2.c#L13)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_256c6bc471282264).

- [`math\linear\glmc_mat4x2_make`](../../docs/core_catalog/bindings/math.lm2#L18182)

  **Форма вызова [`glmc_mat4x2_make`](../../docs/core_catalog/bindings/math.lm2#L18182):**

  ```lm2
  math\linear\cglm\glmc_mat4x2_make(input_src input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat4x2.h:26](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/mat4x2.h#L26) · [mat4x2.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/mat4x2.c#L25)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b4b06746283ae183).

- [`math\linear\glmc_mat4x2_mul`](../../docs/core_catalog/bindings/math.lm2#L22759)

  **Форма вызова [`glmc_mat4x2_mul`](../../docs/core_catalog/bindings/math.lm2#L22759):**

  ```lm2
  math\linear\cglm\glmc_mat4x2_mul(input_m1 input_m2 input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat4x2.h:30](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/mat4x2.h#L30) · [mat4x2.c:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/mat4x2.c#L31)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_fb841791ecfc10af).

- [`math\linear\glmc_mat4x2_mulv`](../../docs/core_catalog/bindings/math.lm2#L22780)

  **Форма вызова [`glmc_mat4x2_mulv`](../../docs/core_catalog/bindings/math.lm2#L22780):**

  ```lm2
  math\linear\cglm\glmc_mat4x2_mulv(input_m input_v input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat4x2.h:34](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/mat4x2.h#L34) · [mat4x2.c:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/mat4x2.c#L37)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8c6e854fe796cf6f).

- [`math\linear\glmc_mat4x2_scale`](../../docs/core_catalog/bindings/math.lm2#L22799)

  **Форма вызова [`glmc_mat4x2_scale`](../../docs/core_catalog/bindings/math.lm2#L22799):**

  ```lm2
  math\linear\cglm\glmc_mat4x2_scale(input_m input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat4x2.h:42](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/mat4x2.h#L42) · [mat4x2.c:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/mat4x2.c#L49)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_760b770845e3bd8f).

- [`math\linear\glmc_mat4x2_transpose`](../../docs/core_catalog/bindings/math.lm2#L22746)

  **Форма вызова [`glmc_mat4x2_transpose`](../../docs/core_catalog/bindings/math.lm2#L22746):**

  ```lm2
  math\linear\cglm\glmc_mat4x2_transpose(input_src input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat4x2.h:38](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/mat4x2.h#L38) · [mat4x2.c:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/mat4x2.c#L43)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_04511c863dd9bd21).

- [`math\linear\glmc_mat4x2_zero`](../../docs/core_catalog/bindings/math.lm2#L11311)

  **Форма вызова [`glmc_mat4x2_zero`](../../docs/core_catalog/bindings/math.lm2#L11311):**

  ```lm2
  math\linear\cglm\glmc_mat4x2_zero(input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat4x2.h:22](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/mat4x2.h#L22)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e16ad93b3d68f4ea).

- [`math\linear\glmc_mat4x3_copy`](../../docs/core_catalog/bindings/math.lm2#L11369)

  **Форма вызова [`glmc_mat4x3_copy`](../../docs/core_catalog/bindings/math.lm2#L11369):**

  ```lm2
  math\linear\cglm\glmc_mat4x3_copy(input_src input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat4x3.h:18](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/mat4x3.h#L18) · [mat4x3.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/mat4x3.c#L13)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_baadb54ca976da8e).

- [`math\linear\glmc_mat4x3_make`](../../docs/core_catalog/bindings/math.lm2#L18200)

  **Форма вызова [`glmc_mat4x3_make`](../../docs/core_catalog/bindings/math.lm2#L18200):**

  ```lm2
  math\linear\cglm\glmc_mat4x3_make(input_src input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat4x3.h:26](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/mat4x3.h#L26) · [mat4x3.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/mat4x3.c#L25)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9fd873cba96338ef).

- [`math\linear\glmc_mat4x3_mul`](../../docs/core_catalog/bindings/math.lm2#L22873)

  **Форма вызова [`glmc_mat4x3_mul`](../../docs/core_catalog/bindings/math.lm2#L22873):**

  ```lm2
  math\linear\cglm\glmc_mat4x3_mul(input_m1 input_m2 input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat4x3.h:30](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/mat4x3.h#L30) · [mat4x3.c:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/mat4x3.c#L31)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6dc8596a9fdbc404).

- [`math\linear\glmc_mat4x3_mulv`](../../docs/core_catalog/bindings/math.lm2#L22894)

  **Форма вызова [`glmc_mat4x3_mulv`](../../docs/core_catalog/bindings/math.lm2#L22894):**

  ```lm2
  math\linear\cglm\glmc_mat4x3_mulv(input_m input_v input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat4x3.h:34](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/mat4x3.h#L34) · [mat4x3.c:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/mat4x3.c#L37)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5f18bce21b2bd967).

- [`math\linear\glmc_mat4x3_scale`](../../docs/core_catalog/bindings/math.lm2#L22913)

  **Форма вызова [`glmc_mat4x3_scale`](../../docs/core_catalog/bindings/math.lm2#L22913):**

  ```lm2
  math\linear\cglm\glmc_mat4x3_scale(input_m input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat4x3.h:42](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/mat4x3.h#L42) · [mat4x3.c:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/mat4x3.c#L49)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ba4caad737f6e512).

- [`math\linear\glmc_mat4x3_transpose`](../../docs/core_catalog/bindings/math.lm2#L22853)

  **Форма вызова [`glmc_mat4x3_transpose`](../../docs/core_catalog/bindings/math.lm2#L22853):**

  ```lm2
  math\linear\cglm\glmc_mat4x3_transpose(input_src input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat4x3.h:38](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/mat4x3.h#L38) · [mat4x3.c:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/mat4x3.c#L43)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b157181eec73afb1).

- [`math\linear\glmc_mat4x3_zero`](../../docs/core_catalog/bindings/math.lm2#L11353)

  **Форма вызова [`glmc_mat4x3_zero`](../../docs/core_catalog/bindings/math.lm2#L11353):**

  ```lm2
  math\linear\cglm\glmc_mat4x3_zero(input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat4x3.h:22](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/mat4x3.h#L22)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d19effaa0c0c35bb).

- [`math\linear\glms_mat2x3_`](../../docs/core_catalog/bindings/math.lm2#L15661)

  Обнулите mat2x3s (dest).

  **Результат:** [out] dest — mat2x3s, построенная из raw pointer

  **Форма вызова [`glms_mat2x3_`](../../docs/core_catalog/bindings/math.lm2#L15661):**

  ```lm2
  math\linear\cglm\glms_mat2x3_(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat2x3.h:37](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat2x3.h#L37) · [mat2x3.h:44](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat2x3.h#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2fba5cb08feb3572).

- [`math\linear\glms_mat2x3_make`](../../docs/core_catalog/bindings/math.lm2#L9559)

  **Форма вызова [`glms_mat2x3_make`](../../docs/core_catalog/bindings/math.lm2#L9559):**

  ```lm2
  math\linear\cglm\glms_mat2x3_make(input_src)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat2x3.h:58](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat2x3.h#L58)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_84829b9925b8b4f2).

- [`math\linear\glms_mat2x3_mul`](../../docs/core_catalog/bindings/math.lm2#L19327)

  **Форма вызова [`glms_mat2x3_mul`](../../docs/core_catalog/bindings/math.lm2#L19327):**

  ```lm2
  math\linear\cglm\glms_mat2x3_mul(input_m1 input_m2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat2x3.h:77](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat2x3.h#L77)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_634eb09ae5e2d1ac).

- [`math\linear\glms_mat2x3_mulv`](../../docs/core_catalog/bindings/math.lm2#L19339)

  **Форма вызова [`glms_mat2x3_mulv`](../../docs/core_catalog/bindings/math.lm2#L19339):**

  ```lm2
  math\linear\cglm\glms_mat2x3_mulv(input_m input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat2x3.h:92](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat2x3.h#L92)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e635315e29362abd).

- [`math\linear\glms_mat2x3_scale`](../../docs/core_catalog/bindings/math.lm2#L19351)

  **Форма вызова [`glms_mat2x3_scale`](../../docs/core_catalog/bindings/math.lm2#L19351):**

  ```lm2
  math\linear\cglm\glms_mat2x3_scale(input_m input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat2x3.h:120](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat2x3.h#L120)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_997c46ee11c6574c).

- [`math\linear\glms_mat2x3_transpose`](../../docs/core_catalog/bindings/math.lm2#L10378)

  **Форма вызова [`glms_mat2x3_transpose`](../../docs/core_catalog/bindings/math.lm2#L10378):**

  ```lm2
  math\linear\cglm\glms_mat2x3_transpose(input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat2x3.h:106](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat2x3.h#L106)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2993c779352e2ef0).

- [`math\linear\glms_mat2x3_zero`](../../docs/core_catalog/bindings/math.lm2#L27691)

  **Форма вызова [`glms_mat2x3_zero`](../../docs/core_catalog/bindings/math.lm2#L27691):**

  ```lm2
  math\linear\cglm\glms_mat2x3_zero()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [mat2x3.h:44](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat2x3.h#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a665571595026521).

- [`math\linear\glms_mat2x4_`](../../docs/core_catalog/bindings/math.lm2#L15672)

  Обнулите mat2x4s (dest).

  **Результат:** [out] dest построил mat2x4s из необработанного pointer

  **Форма вызова [`glms_mat2x4_`](../../docs/core_catalog/bindings/math.lm2#L15672):**

  ```lm2
  math\linear\cglm\glms_mat2x4_(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat2x4.h:37](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat2x4.h#L37) · [mat2x4.h:44](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat2x4.h#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_dd025df74f4567f6).

- [`math\linear\glms_mat2x4_make`](../../docs/core_catalog/bindings/math.lm2#L9568)

  **Форма вызова [`glms_mat2x4_make`](../../docs/core_catalog/bindings/math.lm2#L9568):**

  ```lm2
  math\linear\cglm\glms_mat2x4_make(input_src)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat2x4.h:58](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat2x4.h#L58)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0bb9a4b907e1f232).

- [`math\linear\glms_mat2x4_mul`](../../docs/core_catalog/bindings/math.lm2#L19441)

  **Форма вызова [`glms_mat2x4_mul`](../../docs/core_catalog/bindings/math.lm2#L19441):**

  ```lm2
  math\linear\cglm\glms_mat2x4_mul(input_m1 input_m2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat2x4.h:77](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat2x4.h#L77)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9f6f1e7d731cbd2b).

- [`math\linear\glms_mat2x4_mulv`](../../docs/core_catalog/bindings/math.lm2#L19453)

  **Форма вызова [`glms_mat2x4_mulv`](../../docs/core_catalog/bindings/math.lm2#L19453):**

  ```lm2
  math\linear\cglm\glms_mat2x4_mulv(input_m input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat2x4.h:92](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat2x4.h#L92)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b1e7b55e3cfe31f6).

- [`math\linear\glms_mat2x4_scale`](../../docs/core_catalog/bindings/math.lm2#L19465)

  **Форма вызова [`glms_mat2x4_scale`](../../docs/core_catalog/bindings/math.lm2#L19465):**

  ```lm2
  math\linear\cglm\glms_mat2x4_scale(input_m input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat2x4.h:120](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat2x4.h#L120)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_198d683dd42315f0).

- [`math\linear\glms_mat2x4_transpose`](../../docs/core_catalog/bindings/math.lm2#L10420)

  **Форма вызова [`glms_mat2x4_transpose`](../../docs/core_catalog/bindings/math.lm2#L10420):**

  ```lm2
  math\linear\cglm\glms_mat2x4_transpose(input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat2x4.h:106](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat2x4.h#L106)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3c16c5c5b8326a6b).

- [`math\linear\glms_mat2x4_zero`](../../docs/core_catalog/bindings/math.lm2#L27699)

  **Форма вызова [`glms_mat2x4_zero`](../../docs/core_catalog/bindings/math.lm2#L27699):**

  ```lm2
  math\linear\cglm\glms_mat2x4_zero()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [mat2x4.h:44](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat2x4.h#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3fe44f7c64efd8ea).

- [`math\linear\glms_mat3x2_`](../../docs/core_catalog/bindings/math.lm2#L15683)

  Обнулите mat3x2s (dest).

  **Результат:** [out] dest — mat3x2s, созданный из raw pointer.

  **Форма вызова [`glms_mat3x2_`](../../docs/core_catalog/bindings/math.lm2#L15683):**

  ```lm2
  math\linear\cglm\glms_mat3x2_(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat3x2.h:37](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat3x2.h#L37) · [mat3x2.h:44](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat3x2.h#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3483386b2e3c6113).

- [`math\linear\glms_mat3x2_make`](../../docs/core_catalog/bindings/math.lm2#L9586)

  **Форма вызова [`glms_mat3x2_make`](../../docs/core_catalog/bindings/math.lm2#L9586):**

  ```lm2
  math\linear\cglm\glms_mat3x2_make(input_src)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat3x2.h:58](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat3x2.h#L58)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_dadb2d5d8b974f0b).

- [`math\linear\glms_mat3x2_mul`](../../docs/core_catalog/bindings/math.lm2#L20097)

  **Форма вызова [`glms_mat3x2_mul`](../../docs/core_catalog/bindings/math.lm2#L20097):**

  ```lm2
  math\linear\cglm\glms_mat3x2_mul(input_m1 input_m2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat3x2.h:77](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat3x2.h#L77)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1bdfb2ca5a387303).

- [`math\linear\glms_mat3x2_mulv`](../../docs/core_catalog/bindings/math.lm2#L20109)

  **Форма вызова [`glms_mat3x2_mulv`](../../docs/core_catalog/bindings/math.lm2#L20109):**

  ```lm2
  math\linear\cglm\glms_mat3x2_mulv(input_m input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat3x2.h:92](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat3x2.h#L92)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2ef6b28a7bf2b50d).

- [`math\linear\glms_mat3x2_scale`](../../docs/core_catalog/bindings/math.lm2#L20121)

  **Форма вызова [`glms_mat3x2_scale`](../../docs/core_catalog/bindings/math.lm2#L20121):**

  ```lm2
  math\linear\cglm\glms_mat3x2_scale(input_m input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat3x2.h:120](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat3x2.h#L120)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b18a089d1631b607).

- [`math\linear\glms_mat3x2_transpose`](../../docs/core_catalog/bindings/math.lm2#L10675)

  **Форма вызова [`glms_mat3x2_transpose`](../../docs/core_catalog/bindings/math.lm2#L10675):**

  ```lm2
  math\linear\cglm\glms_mat3x2_transpose(input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat3x2.h:106](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat3x2.h#L106)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_771fe2fd9622ed9f).

- [`math\linear\glms_mat3x2_zero`](../../docs/core_catalog/bindings/math.lm2#L27720)

  **Форма вызова [`glms_mat3x2_zero`](../../docs/core_catalog/bindings/math.lm2#L27720):**

  ```lm2
  math\linear\cglm\glms_mat3x2_zero()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [mat3x2.h:44](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat3x2.h#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1f4bfedf79873f71).

- [`math\linear\glms_mat3x4_`](../../docs/core_catalog/bindings/math.lm2#L15694)

  Обнулите mat3x4s (dest).

  **Результат:** [out] dest — mat3x4s, построенная из raw pointer

  **Форма вызова [`glms_mat3x4_`](../../docs/core_catalog/bindings/math.lm2#L15694):**

  ```lm2
  math\linear\cglm\glms_mat3x4_(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat3x4.h:37](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat3x4.h#L37) · [mat3x4.h:44](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat3x4.h#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6c09758f8503a8b5).

- [`math\linear\glms_mat3x4_make`](../../docs/core_catalog/bindings/math.lm2#L9595)

  **Форма вызова [`glms_mat3x4_make`](../../docs/core_catalog/bindings/math.lm2#L9595):**

  ```lm2
  math\linear\cglm\glms_mat3x4_make(input_src)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat3x4.h:58](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat3x4.h#L58)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_fb680123d07095ce).

- [`math\linear\glms_mat3x4_mul`](../../docs/core_catalog/bindings/math.lm2#L20211)

  **Форма вызова [`glms_mat3x4_mul`](../../docs/core_catalog/bindings/math.lm2#L20211):**

  ```lm2
  math\linear\cglm\glms_mat3x4_mul(input_m1 input_m2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat3x4.h:77](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat3x4.h#L77)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_70c3a7b385e6bcdd).

- [`math\linear\glms_mat3x4_mulv`](../../docs/core_catalog/bindings/math.lm2#L20223)

  **Форма вызова [`glms_mat3x4_mulv`](../../docs/core_catalog/bindings/math.lm2#L20223):**

  ```lm2
  math\linear\cglm\glms_mat3x4_mulv(input_m input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat3x4.h:92](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat3x4.h#L92)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8eff33c6a705017e).

- [`math\linear\glms_mat3x4_scale`](../../docs/core_catalog/bindings/math.lm2#L20235)

  **Форма вызова [`glms_mat3x4_scale`](../../docs/core_catalog/bindings/math.lm2#L20235):**

  ```lm2
  math\linear\cglm\glms_mat3x4_scale(input_m input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat3x4.h:120](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat3x4.h#L120)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9a493b7a4608f490).

- [`math\linear\glms_mat3x4_transpose`](../../docs/core_catalog/bindings/math.lm2#L10717)

  **Форма вызова [`glms_mat3x4_transpose`](../../docs/core_catalog/bindings/math.lm2#L10717):**

  ```lm2
  math\linear\cglm\glms_mat3x4_transpose(input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat3x4.h:106](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat3x4.h#L106)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_58204f49ab9b778b).

- [`math\linear\glms_mat3x4_zero`](../../docs/core_catalog/bindings/math.lm2#L27728)

  **Форма вызова [`glms_mat3x4_zero`](../../docs/core_catalog/bindings/math.lm2#L27728):**

  ```lm2
  math\linear\cglm\glms_mat3x4_zero()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [mat3x4.h:44](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat3x4.h#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b00ddf40906be4d0).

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

- [`math\linear\mat3_applesimd`](../../docs/core_catalog/bindings/math.lm2#L10469)

  конвертирует mat3 в SIMD type Apple simd_float3x3

  **Результат:** simd_float3x3

  **Форма вызова [`glm_mat3_applesimd`](../../docs/core_catalog/bindings/math.lm2#L10469):**

  ```lm2
  math\linear\cglm\mat3_applesimd(input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [applesimd.h:51](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/applesimd.h#L51) · [applesimd.h:57](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/applesimd.h#L57)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9acce645af0b2a93).

- [`math\linear\mat3_copy`](../../docs/core_catalog/bindings/math.lm2#L10522)

  скопировать все member [mat] в [dest]

  **Форма вызова [`glm_mat3_copy`](../../docs/core_catalog/bindings/math.lm2#L10522):**

  ```lm2
  math\linear\cglm\mat3_copy(input_mat input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat3.h:66](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat3.h#L66) · [mat3.h:74](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat3.h#L74)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6ce61dc967183e84).

- [`math\linear\mat3_det`](../../docs/core_catalog/bindings/math.lm2#L10545)

  определитель mat3

  **Результат:** определитель

  **Форма вызова [`glm_mat3_det`](../../docs/core_catalog/bindings/math.lm2#L10545):**

  ```lm2
  math\linear\cglm\mat3_det(input_mat)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat3.h:324](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat3.h#L324) · [mat3.h:333](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat3.h#L333)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d3d43c982222d916).

- [`math\linear\mat3_identity`](../../docs/core_catalog/bindings/math.lm2#L10565)

  сделать данную матрицу тождественной. Это идентично приведенному ниже, но с помощью этой функции это проще сделать, особенно для участников, например. glm_mat3_identity(aStruct->aMatrix);

  **Пример из документации:**

  ```c
  glm_mat3_copy(GLM_MAT3_IDENTITY, mat); // C only

  // or
  mat3 mat = GLM_MAT3_IDENTITY_INIT;
  ```

  Пример из документации закреплённой версии исходников; здесь не запускался.

  **Форма вызова [`glm_mat3_identity`](../../docs/core_catalog/bindings/math.lm2#L10565):**

  ```lm2
  math\linear\cglm\mat3_identity(input_mat)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat3.h:88](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat3.h#L88) · [mat3.h:104](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat3.h#L104)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_bf24e4ec330d3006).

- [`math\linear\mat3_identity_array`](../../docs/core_catalog/bindings/math.lm2#L17972)

  создать единичную матрицу каждого элемента данного матричного array

  **Форма вызова [`glm_mat3_identity_array`](../../docs/core_catalog/bindings/math.lm2#L17972):**

  ```lm2
  math\linear\cglm\mat3_identity_array(input_mat input_count)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat3.h:109](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat3.h#L109) · [mat3.h:119](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat3.h#L119)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_950b38fadf8067de).

- [`math\linear\mat3_inv`](../../docs/core_catalog/bindings/math.lm2#L10529)

  инвертировать mat3 и сохранить в dest

  **Форма вызова [`glm_mat3_inv`](../../docs/core_catalog/bindings/math.lm2#L10529):**

  ```lm2
  math\linear\cglm\mat3_inv(input_mat input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat3.h:341](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat3.h#L341) · [mat3.h:349](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat3.h#L349)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_36557cec6e5871ba).

- [`math\linear\mat3_make`](../../docs/core_catalog/bindings/math.lm2#L18117)

  Создать матрицу mat3 из pointer

  **Форма вызова [`glm_mat3_make`](../../docs/core_catalog/bindings/math.lm2#L18117):**

  ```lm2
  math\linear\cglm\mat3_make(input_src input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat3.h:430](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat3.h#L430) · [mat3.h:438](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat3.h#L438)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d998470c48b8040c).

- [`math\linear\mat3_mul`](../../docs/core_catalog/bindings/math.lm2#L10441)

  умножьте m1 и m2 на dest

  **Пример из документации:**

  ```c
  mat3 m = GLM_MAT3_IDENTITY_INIT;
  glm_mat3_mul(m, m, m);
  ```

  Пример из документации закреплённой версии исходников; здесь не запускался.

  **Форма вызова [`glm_mat3_mul`](../../docs/core_catalog/bindings/math.lm2#L10441):**

  ```lm2
  math\linear\cglm\mat3_mul(input_m1 input_m2 input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat3.h:140](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat3.h#L140) · [mat3.h:156](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat3.h#L156)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_efef3286a4e91ac1).

- [`math\linear\mat3_mulv`](../../docs/core_catalog/bindings/math.lm2#L19635)

  умножьте mat3 на vec3 (вектор-столбец) и сохраните в векторе назначения

  **Форма вызова [`glm_mat3_mulv`](../../docs/core_catalog/bindings/math.lm2#L19635):**

  ```lm2
  math\linear\cglm\mat3_mulv(input_m input_v input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat3.h:229](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat3.h#L229) · [mat3.h:238](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat3.h#L238)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f3a04df81854ff11).

- [`math\linear\mat3_print`](../../docs/core_catalog/bindings/math.lm2#L19482)

  **Форма вызова [`glm_mat3_print`](../../docs/core_catalog/bindings/math.lm2#L19482):**

  ```lm2
  math\linear\cglm\mat3_print(input_matrix input_ostream)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [io.h:163](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/io.h#L163)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ee5e1fff86f90219).

- [`math\linear\mat3_rmc`](../../docs/core_catalog/bindings/math.lm2#L23589)

  помощник для R (вектор-строка) * M (матрица) * C (вектор-столбец)

  **Результат:** скалярное значение, например Matrix1x1

  **Форма вызова [`glm_mat3_rmc`](../../docs/core_catalog/bindings/math.lm2#L23589):**

  ```lm2
  math\linear\cglm\mat3_rmc(input_r input_m input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat3.h:408](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat3.h#L408) · [mat3.h:424](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat3.h#L424)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0164fa3a8c0aca3b).

- [`math\linear\mat3_scale`](../../docs/core_catalog/bindings/math.lm2#L19738)

  масштабная (умножить на скалярную) матрицу

  **Форма вызова [`glm_mat3_scale`](../../docs/core_catalog/bindings/math.lm2#L19738):**

  ```lm2
  math\linear\cglm\mat3_scale(input_m input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat3.h:308](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat3.h#L308) · [mat3.h:318](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat3.h#L318)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_17387c8e30370e5a).

- [`math\linear\mat3_swap_col`](../../docs/core_catalog/bindings/math.lm2#L19830)

  поменять местами два столбца матрицы

  **Форма вызова [`glm_mat3_swap_col`](../../docs/core_catalog/bindings/math.lm2#L19830):**

  ```lm2
  math\linear\cglm\mat3_swap_col(input_mat input_col1 input_col2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat3.h:368](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat3.h#L368) · [mat3.h:377](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat3.h#L377)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1851ba834dbb2e93).

- [`math\linear\mat3_swap_row`](../../docs/core_catalog/bindings/math.lm2#L19850)

  поменять местами две строки матрицы

  **Форма вызова [`glm_mat3_swap_row`](../../docs/core_catalog/bindings/math.lm2#L19850):**

  ```lm2
  math\linear\cglm\mat3_swap_row(input_mat input_row1 input_row2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat3.h:384](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat3.h#L384) · [mat3.h:393](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat3.h#L393)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_bfc2d8bdf90cc5cf).

- [`math\linear\mat3_textrans`](../../docs/core_catalog/bindings/math.lm2#L27360)

  Создайте матрицу mat3 из parameter преобразования texture.

  **Форма вызова [`glm_mat3_textrans`](../../docs/core_catalog/bindings/math.lm2#L27360):**

  ```lm2
  math\linear\cglm\mat3_textrans(input_sx input_sy input_rot input_tx input_ty input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat3.h:452](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat3.h#L452) · [mat3.h:464](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat3.h#L464)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f5a8d36d95dca37b).

- [`math\linear\mat3_trace`](../../docs/core_catalog/bindings/math.lm2#L10484)

  след матрицы

  **Форма вызова [`glm_mat3_trace`](../../docs/core_catalog/bindings/math.lm2#L10484):**

  ```lm2
  math\linear\cglm\mat3_trace(input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat3.h:246](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat3.h#L246) · [mat3.h:255](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat3.h#L255)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_05b6fe419b00ba6f).

- [`math\linear\mat3_transpose`](../../docs/core_catalog/bindings/math.lm2#L10498)

  транспонировать mat3 и сохранить результат в той же матрице

  **Форма вызова [`glm_mat3_transpose`](../../docs/core_catalog/bindings/math.lm2#L10498):**

  ```lm2
  math\linear\cglm\mat3_transpose(input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat3.h:204](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat3.h#L204) · [mat3.h:211](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat3.h#L211)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3b4bbbe816feff3b).

- [`math\linear\mat3_transpose_to`](../../docs/core_catalog/bindings/math.lm2#L10458)

  транспонировать mat3 и сохранить в dest

  **Форма вызова [`glm_mat3_transpose_to`](../../docs/core_catalog/bindings/math.lm2#L10458):**

  ```lm2
  math\linear\cglm\mat3_transpose_to(input_m input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat3.h:182](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat3.h#L182) · [mat3.h:192](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat3.h#L192)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ea520873881a52ba).

- [`math\linear\mat3_zero`](../../docs/core_catalog/bindings/math.lm2#L10571)

  сделать данную матрицу нулевой.

  **Форма вызова [`glm_mat3_zero`](../../docs/core_catalog/bindings/math.lm2#L10571):**

  ```lm2
  math\linear\cglm\mat3_zero(input_mat)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat3.h:128](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat3.h#L128) · [mat3.h:135](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat3.h#L135)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8ff903ec81a113a8).

- [`math\linear\glmc_mat3_copy`](../../docs/core_catalog/bindings/math.lm2#L10509)

  устарел! используйте версии _copy, _ucopy

  **Форма вызова [`glmc_mat3_copy`](../../docs/core_catalog/bindings/math.lm2#L10509):**

  ```lm2
  math\linear\cglm\glmc_mat3_copy(input_mat input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat3.h:16](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/mat3.h#L16) · [mat3.h:21](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/mat3.h#L21)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d0a7aa6c93b8253c).

- [`math\linear\glmc_mat3_det`](../../docs/core_catalog/bindings/math.lm2#L10538)

  **Форма вызова [`glmc_mat3_det`](../../docs/core_catalog/bindings/math.lm2#L10538):**

  ```lm2
  math\linear\cglm\glmc_mat3_det(input_mat)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat3.h:65](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/mat3.h#L65) · [mat3.c:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/mat3.c#L79)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_33b9866f3eedd53d).

- [`math\linear\glmc_mat3_identity`](../../docs/core_catalog/bindings/math.lm2#L10553)

  **Форма вызова [`glmc_mat3_identity`](../../docs/core_catalog/bindings/math.lm2#L10553):**

  ```lm2
  math\linear\cglm\glmc_mat3_identity(input_mat)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat3.h:25](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/mat3.h#L25) · [mat3.c:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/mat3.c#L19)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_29915ee3524ca1a1).

- [`math\linear\glmc_mat3_identity_array`](../../docs/core_catalog/bindings/math.lm2#L17965)

  **Форма вызова [`glmc_mat3_identity_array`](../../docs/core_catalog/bindings/math.lm2#L17965):**

  ```lm2
  math\linear\cglm\glmc_mat3_identity_array(input_mat input_count)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat3.h:33](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/mat3.h#L33) · [mat3.c:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/mat3.c#L31)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d7c19a0846022f58).

- [`math\linear\glmc_mat3_inv`](../../docs/core_catalog/bindings/math.lm2#L10515)

  **Форма вызова [`glmc_mat3_inv`](../../docs/core_catalog/bindings/math.lm2#L10515):**

  ```lm2
  math\linear\cglm\glmc_mat3_inv(input_mat input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat3.h:69](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/mat3.h#L69) · [mat3.c:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/mat3.c#L85)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e0aed49bfad3207d).

- [`math\linear\glmc_mat3_make`](../../docs/core_catalog/bindings/math.lm2#L18110)

  **Форма вызова [`glmc_mat3_make`](../../docs/core_catalog/bindings/math.lm2#L18110):**

  ```lm2
  math\linear\cglm\glmc_mat3_make(input_src input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat3.h:85](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/mat3.h#L85) · [mat3.c:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/mat3.c#L109)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_227a28c1a0345835).

- [`math\linear\glmc_mat3_mul`](../../docs/core_catalog/bindings/math.lm2#L10433)

  **Форма вызова [`glmc_mat3_mul`](../../docs/core_catalog/bindings/math.lm2#L10433):**

  ```lm2
  math\linear\cglm\glmc_mat3_mul(input_m1 input_m2 input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat3.h:37](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/mat3.h#L37) · [mat3.c:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/mat3.c#L37)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0e36b6d451fbfa3f).

- [`math\linear\glmc_mat3_mulv`](../../docs/core_catalog/bindings/math.lm2#L19620)

  **Форма вызова [`glmc_mat3_mulv`](../../docs/core_catalog/bindings/math.lm2#L19620):**

  ```lm2
  math\linear\cglm\glmc_mat3_mulv(input_m input_v input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat3.h:49](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/mat3.h#L49) · [mat3.c:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/mat3.c#L55)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3a6bb55efb4e1ce0).

- [`math\linear\glmc_mat3_print`](../../docs/core_catalog/bindings/math.lm2#L19476)

  **Форма вызова [`glmc_mat3_print`](../../docs/core_catalog/bindings/math.lm2#L19476):**

  ```lm2
  math\linear\cglm\glmc_mat3_print(input_matrix input_ostream)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [io.h:25](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/io.h#L25)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_66ab7c844e72e3a6).

- [`math\linear\glmc_mat3_rmc`](../../docs/core_catalog/bindings/math.lm2#L23580)

  **Форма вызова [`glmc_mat3_rmc`](../../docs/core_catalog/bindings/math.lm2#L23580):**

  ```lm2
  math\linear\cglm\glmc_mat3_rmc(input_r input_m input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat3.h:81](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/mat3.h#L81) · [mat3.c:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/mat3.c#L103)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8aea5f5cb894f095).

- [`math\linear\glmc_mat3_scale`](../../docs/core_catalog/bindings/math.lm2#L19725)

  **Форма вызова [`glmc_mat3_scale`](../../docs/core_catalog/bindings/math.lm2#L19725):**

  ```lm2
  math\linear\cglm\glmc_mat3_scale(input_m input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat3.h:61](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/mat3.h#L61) · [mat3.c:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/mat3.c#L73)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4deb030113f99327).

- [`math\linear\glmc_mat3_swap_col`](../../docs/core_catalog/bindings/math.lm2#L19822)

  **Форма вызова [`glmc_mat3_swap_col`](../../docs/core_catalog/bindings/math.lm2#L19822):**

  ```lm2
  math\linear\cglm\glmc_mat3_swap_col(input_mat input_col1 input_col2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat3.h:73](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/mat3.h#L73) · [mat3.c:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/mat3.c#L91)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_36e921260a161123).

- [`math\linear\glmc_mat3_swap_row`](../../docs/core_catalog/bindings/math.lm2#L19842)

  **Форма вызова [`glmc_mat3_swap_row`](../../docs/core_catalog/bindings/math.lm2#L19842):**

  ```lm2
  math\linear\cglm\glmc_mat3_swap_row(input_mat input_row1 input_row2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat3.h:77](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/mat3.h#L77) · [mat3.c:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/mat3.c#L97)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ed714067a123c365).

- [`math\linear\glmc_mat3_textrans`](../../docs/core_catalog/bindings/math.lm2#L27349)

  **Форма вызова [`glmc_mat3_textrans`](../../docs/core_catalog/bindings/math.lm2#L27349):**

  ```lm2
  math\linear\cglm\glmc_mat3_textrans(input_sx input_sy input_rot input_tx input_ty input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat3.h:89](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/mat3.h#L89) · [mat3.c:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/mat3.c#L115)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_22b0ba1d4c8f828d).

- [`math\linear\glmc_mat3_trace`](../../docs/core_catalog/bindings/math.lm2#L10478)

  **Форма вызова [`glmc_mat3_trace`](../../docs/core_catalog/bindings/math.lm2#L10478):**

  ```lm2
  math\linear\cglm\glmc_mat3_trace(input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat3.h:53](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/mat3.h#L53) · [mat3.c:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/mat3.c#L61)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_384399c82e553aa3).

- [`math\linear\glmc_mat3_transpose`](../../docs/core_catalog/bindings/math.lm2#L10492)

  **Форма вызова [`glmc_mat3_transpose`](../../docs/core_catalog/bindings/math.lm2#L10492):**

  ```lm2
  math\linear\cglm\glmc_mat3_transpose(input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat3.h:45](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/mat3.h#L45) · [mat3.c:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/mat3.c#L49)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_473e366fb18751b6).

- [`math\linear\glmc_mat3_transpose_to`](../../docs/core_catalog/bindings/math.lm2#L10451)

  **Форма вызова [`glmc_mat3_transpose_to`](../../docs/core_catalog/bindings/math.lm2#L10451):**

  ```lm2
  math\linear\cglm\glmc_mat3_transpose_to(input_m input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat3.h:41](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/mat3.h#L41) · [mat3.c:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/mat3.c#L43)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_11be9ec591e502a8).

- [`math\linear\glmc_mat3_zero`](../../docs/core_catalog/bindings/math.lm2#L10558)

  **Форма вызова [`glmc_mat3_zero`](../../docs/core_catalog/bindings/math.lm2#L10558):**

  ```lm2
  math\linear\cglm\glmc_mat3_zero(input_mat)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat3.h:29](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/mat3.h#L29) · [mat3.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/mat3.c#L25)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ba907eaecc72ee1b).

- [`math\linear\glms_mat3_`](../../docs/core_catalog/bindings/math.lm2#L7769)

  **Форма вызова [`glms_mat3_`](../../docs/core_catalog/bindings/math.lm2#L7769):**

  ```lm2
  math\linear\cglm\glms_mat3_(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [applesimd.h:116](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/applesimd.h#L116)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6a2dd92748a16605).

- [`math\linear\glms_mat3_copy`](../../docs/core_catalog/bindings/math.lm2#L10619)

  **Форма вызова [`glms_mat3_copy`](../../docs/core_catalog/bindings/math.lm2#L10619):**

  ```lm2
  math\linear\cglm\glms_mat3_copy(input_mat)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat3.h:61](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat3.h#L61)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_16ee7a2217969088).

- [`math\linear\glms_mat3_det`](../../docs/core_catalog/bindings/math.lm2#L10633)

  **Форма вызова [`glms_mat3_det`](../../docs/core_catalog/bindings/math.lm2#L10633):**

  ```lm2
  math\linear\cglm\glms_mat3_det(input_mat)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat3.h:222](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat3.h#L222)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a9d41174206a89c6).

- [`math\linear\glms_mat3_identity`](../../docs/core_catalog/bindings/math.lm2#L27707)

  **Форма вызова [`glms_mat3_identity`](../../docs/core_catalog/bindings/math.lm2#L27707):**

  ```lm2
  math\linear\cglm\glms_mat3_identity()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [mat3.h:83](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat3.h#L83)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5e9f3affbda237a8).

- [`math\linear\glms_mat3_identity_array`](../../docs/core_catalog/bindings/math.lm2#L17983)

  **Форма вызова [`glms_mat3_identity_array`](../../docs/core_catalog/bindings/math.lm2#L17983):**

  ```lm2
  math\linear\cglm\glms_mat3_identity_array(input_mat input_count)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat3.h:99](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat3.h#L99)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6a8b4b9795b3b2ae).

- [`math\linear\glms_mat3_inv`](../../docs/core_catalog/bindings/math.lm2#L10624)

  **Форма вызова [`glms_mat3_inv`](../../docs/core_catalog/bindings/math.lm2#L10624):**

  ```lm2
  math\linear\cglm\glms_mat3_inv(input_mat)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat3.h:234](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat3.h#L234)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2d34143a1aee75e9).

- [`math\linear\glms_mat3_make`](../../docs/core_catalog/bindings/math.lm2#L9577)

  **Форма вызова [`glms_mat3_make`](../../docs/core_catalog/bindings/math.lm2#L9577):**

  ```lm2
  math\linear\cglm\glms_mat3_make(input_src)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat3.h:298](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat3.h#L298)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_45b49e2484f82c0c).

- [`math\linear\glms_mat3_mul`](../../docs/core_catalog/bindings/math.lm2#L10592)

  **Форма вызова [`glms_mat3_mul`](../../docs/core_catalog/bindings/math.lm2#L10592):**

  ```lm2
  math\linear\cglm\glms_mat3_mul(input_m1 input_m2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat3.h:137](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat3.h#L137)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5d4fb722f30ebac2).

- [`math\linear\glms_mat3_mulv`](../../docs/core_catalog/bindings/math.lm2#L19907)

  **Форма вызова [`glms_mat3_mulv`](../../docs/core_catalog/bindings/math.lm2#L19907):**

  ```lm2
  math\linear\cglm\glms_mat3_mulv(input_m input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat3.h:164](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat3.h#L164)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_783568032c832c72).

- [`math\linear\glms_mat3_print`](../../docs/core_catalog/bindings/math.lm2#L19861)

  **Форма вызова [`glms_mat3_print`](../../docs/core_catalog/bindings/math.lm2#L19861):**

  ```lm2
  math\linear\cglm\glms_mat3_print(input_matrix input_ostream)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [io.h:42](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/io.h#L42)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_af641f6055e3de4f).

- [`math\linear\glms_mat3_rmc`](../../docs/core_catalog/bindings/math.lm2#L25008)

  **Форма вызова [`glms_mat3_rmc`](../../docs/core_catalog/bindings/math.lm2#L25008):**

  ```lm2
  math\linear\cglm\glms_mat3_rmc(input_r input_m input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat3.h:286](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat3.h#L286)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c32ef2f150a036d9).

- [`math\linear\glms_mat3_scale`](../../docs/core_catalog/bindings/math.lm2#L19946)

  **Форма вызова [`glms_mat3_scale`](../../docs/core_catalog/bindings/math.lm2#L19946):**

  ```lm2
  math\linear\cglm\glms_mat3_scale(input_m input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat3.h:208](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat3.h#L208)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ccd02b815132c965).

- [`math\linear\glms_mat3_swap_col`](../../docs/core_catalog/bindings/math.lm2#L19994)

  **Форма вызова [`glms_mat3_swap_col`](../../docs/core_catalog/bindings/math.lm2#L19994):**

  ```lm2
  math\linear\cglm\glms_mat3_swap_col(input_mat input_col1 input_col2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat3.h:250](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat3.h#L250)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b3f59ac46b6bfd16).

- [`math\linear\glms_mat3_swap_row`](../../docs/core_catalog/bindings/math.lm2#L20007)

  **Форма вызова [`glms_mat3_swap_row`](../../docs/core_catalog/bindings/math.lm2#L20007):**

  ```lm2
  math\linear\cglm\glms_mat3_swap_row(input_mat input_row1 input_row2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat3.h:265](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat3.h#L265)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a2e8e77b7af9af09).

- [`math\linear\glms_mat3_textrans`](../../docs/core_catalog/bindings/math.lm2#L16306)

  **Форма вызова [`glms_mat3_textrans`](../../docs/core_catalog/bindings/math.lm2#L16306):**

  ```lm2
  math\linear\cglm\glms_mat3_textrans(input_sx input_sy input_rot input_tx input_ty)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat3.h:316](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat3.h#L316)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_746afeb4637c6cbb).

- [`math\linear\glms_mat3_trace`](../../docs/core_catalog/bindings/math.lm2#L10610)

  **Форма вызова [`glms_mat3_trace`](../../docs/core_catalog/bindings/math.lm2#L10610):**

  ```lm2
  math\linear\cglm\glms_mat3_trace(input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat3.h:179](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat3.h#L179)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8f0a178bb455fa44).

- [`math\linear\glms_mat3_transpose`](../../docs/core_catalog/bindings/math.lm2#L10581)

  **Форма вызова [`glms_mat3_transpose`](../../docs/core_catalog/bindings/math.lm2#L10581):**

  ```lm2
  math\linear\cglm\glms_mat3_transpose(input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat3.h:150](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat3.h#L150)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6b7bd9facda74d3c).

- [`math\linear\glms_mat3_zero`](../../docs/core_catalog/bindings/math.lm2#L27712)

  **Форма вызова [`glms_mat3_zero`](../../docs/core_catalog/bindings/math.lm2#L27712):**

  ```lm2
  math\linear\cglm\glms_mat3_zero()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [mat3.h:115](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat3.h#L115)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f064c24fcdbf8c3f).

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

- [`math\linear\mat4_applesimd`](../../docs/core_catalog/bindings/math.lm2#L10817)

  конвертирует mat4 в SIMD type Apple simd_float4x4

  **Результат:** simd_float4x4

  **Форма вызова [`glm_mat4_applesimd`](../../docs/core_catalog/bindings/math.lm2#L10817):**

  ```lm2
  math\linear\cglm\mat4_applesimd(input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [applesimd.h:19](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/applesimd.h#L19) · [applesimd.h:25](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/applesimd.h#L25)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_60d8b12d965d6c89).

- [`math\linear\mat4_copy`](../../docs/core_catalog/bindings/math.lm2#L10899)

  скопировать все member [mat] в [dest]

  **Форма вызова [`glm_mat4_copy`](../../docs/core_catalog/bindings/math.lm2#L10899):**

  ```lm2
  math\linear\cglm\mat4_copy(input_mat input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat4.h:121](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat4.h#L121) · [mat4.h:129](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat4.h#L129)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ff0d447059c4003e).

- [`math\linear\mat4_det`](../../docs/core_catalog/bindings/math.lm2#L10936)

  определитель mat4

  **Результат:** определитель

  **Форма вызова [`glm_mat4_det`](../../docs/core_catalog/bindings/math.lm2#L10936):**

  ```lm2
  math\linear\cglm\mat4_det(input_mat)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat4.h:606](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat4.h#L606) · [mat4.h:615](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat4.h#L615)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a2860b7bf5633658).

- [`math\linear\mat4_identity`](../../docs/core_catalog/bindings/math.lm2#L10967)

  сделать данную матрицу тождественной. Это идентично приведенному ниже, но с помощью этой функции это проще сделать, особенно для участников, например. glm_mat4_identity(aStruct->aMatrix);

  **Пример из документации:**

  ```c
  glm_mat4_copy(GLM_MAT4_IDENTITY, mat); // C only

  // or
  mat4 mat = GLM_MAT4_IDENTITY_INIT;
  ```

  Пример из документации закреплённой версии исходников; здесь не запускался.

  **Форма вызова [`glm_mat4_identity`](../../docs/core_catalog/bindings/math.lm2#L10967):**

  ```lm2
  math\linear\cglm\mat4_identity(input_mat)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat4.h:153](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat4.h#L153) · [mat4.h:169](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat4.h#L169)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_355bd679d6a80ea4).

- [`math\linear\mat4_identity_array`](../../docs/core_catalog/bindings/math.lm2#L18001)

  создать единичную матрицу каждого элемента данного матричного array

  **Форма вызова [`glm_mat4_identity_array`](../../docs/core_catalog/bindings/math.lm2#L18001):**

  ```lm2
  math\linear\cglm\mat4_identity_array(input_mat input_count)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat4.h:174](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat4.h#L174) · [mat4.h:184](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat4.h#L184)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d119d2ba670993e3).

- [`math\linear\mat4_ins3`](../../docs/core_catalog/bindings/math.lm2#L19500)

  скопируйте mat3 в верхний левый угол mat4

  **Форма вызова [`glm_mat4_ins3`](../../docs/core_catalog/bindings/math.lm2#L19500):**

  ```lm2
  math\linear\cglm\mat4_ins3(input_mat input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat4.h:279](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat4.h#L279) · [mat4.h:287](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat4.h#L287)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_84715a405a889d74).

- [`math\linear\mat4_inv`](../../docs/core_catalog/bindings/math.lm2#L10906)

  инвертировать mat4 и сохранить в dest

  **Форма вызова [`glm_mat4_inv`](../../docs/core_catalog/bindings/math.lm2#L10906):**

  ```lm2
  math\linear\cglm\mat4_inv(input_mat input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat4.h:644](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat4.h#L644) · [mat4.h:652](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat4.h#L652)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_bb4b07b2f306e2cc).

- [`math\linear\mat4_inv_fast`](../../docs/core_catalog/bindings/math.lm2#L10913)

  инвертировать mat4 и сохранить в dest

  **Форма вызова [`glm_mat4_inv_fast`](../../docs/core_catalog/bindings/math.lm2#L10913):**

  ```lm2
  math\linear\cglm\mat4_inv_fast(input_mat input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat4.h:694](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat4.h#L694) · [mat4.h:708](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat4.h#L708)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_65462554eecd91b0).

- [`math\linear\mat4_make`](../../docs/core_catalog/bindings/math.lm2#L18171)

  Создать матрицу mat4 из pointer

  **Форма вызова [`glm_mat4_make`](../../docs/core_catalog/bindings/math.lm2#L18171):**

  ```lm2
  math\linear\cglm\mat4_make(input_src input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat4.h:783](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat4.h#L783) · [mat4.h:791](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat4.h#L791)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0909f96d80e59d45).

- [`math\linear\mat4_mul`](../../docs/core_catalog/bindings/math.lm2#L10753)

  умножьте m1 и m2 на dest

  **Пример из документации:**

  ```c
  mat4 m = GLM_MAT4_IDENTITY_INIT;
  glm_mat4_mul(m, m, m);
  ```

  Пример из документации закреплённой версии исходников; здесь не запускался.

  **Форма вызова [`glm_mat4_mul`](../../docs/core_catalog/bindings/math.lm2#L10753):**

  ```lm2
  math\linear\cglm\mat4_mul(input_m1 input_m2 input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat4.h:301](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat4.h#L301) · [mat4.h:317](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat4.h#L317)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a4cc7e27221a3f88).

- [`math\linear\mat4_mulN`](../../docs/core_catalog/bindings/math.lm2#L18022)

  mupliply N mat4 матрицы и сохранить результат в dest

  **Пример из документации:**

  ```c
  mat4 m1, m2, m3, m4, res;

  glm_mat4_mulN((mat4 *[]){&m1, &m2, &m3, &m4}, 4, res);
  ```

  Пример из документации закреплённой версии исходников; здесь не запускался.

  **Форма вызова [`glm_mat4_mulN`](../../docs/core_catalog/bindings/math.lm2#L18022):**

  ```lm2
  math\linear\cglm\mat4_mulN(input_matrices input_len input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat4.h:356](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat4.h#L356) · [mat4.h:377](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat4.h#L377)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_86f17b27f15a4441).

- [`math\linear\mat4_mulv`](../../docs/core_catalog/bindings/math.lm2#L21240)

  умножьте mat4 на vec4 (вектор-столбец) и сохраните в векторе назначения

  **Форма вызова [`glm_mat4_mulv`](../../docs/core_catalog/bindings/math.lm2#L21240):**

  ```lm2
  math\linear\cglm\mat4_mulv(input_m input_v input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat4.h:390](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat4.h#L390) · [mat4.h:399](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat4.h#L399)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1f7e6f3282d9e04c).

- [`math\linear\mat4_mulv3`](../../docs/core_catalog/bindings/math.lm2#L21195)

  умножить вектор с помощью mat4

  **Форма вызова [`glm_mat4_mulv3`](../../docs/core_catalog/bindings/math.lm2#L21195):**

  ```lm2
  math\linear\cglm\mat4_mulv3(input_m input_v input_last input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat4.h:491](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat4.h#L491) · [mat4.h:504](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat4.h#L504)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f14fbd7287d3fe20).

- [`math\linear\mat4_pick3`](../../docs/core_catalog/bindings/math.lm2#L20909)

  скопировать верхний левый угол mat4 в mat3

  **Форма вызова [`glm_mat4_pick3`](../../docs/core_catalog/bindings/math.lm2#L20909):**

  ```lm2
  math\linear\cglm\mat4_pick3(input_mat input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat4.h:233](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat4.h#L233) · [mat4.h:241](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat4.h#L241)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_cb02048ee946e482).

- [`math\linear\mat4_pick3t`](../../docs/core_catalog/bindings/math.lm2#L20916)

  скопировать верхний левый угол mat4 в mat3 (транспонированный)

  **Форма вызова [`glm_mat4_pick3t`](../../docs/core_catalog/bindings/math.lm2#L20916):**

  ```lm2
  math\linear\cglm\mat4_pick3t(input_mat input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat4.h:255](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat4.h#L255) · [mat4.h:265](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat4.h#L265)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_23e781e575437456).

- [`math\linear\mat4_print`](../../docs/core_catalog/bindings/math.lm2#L20252)

  **Форма вызова [`glm_mat4_print`](../../docs/core_catalog/bindings/math.lm2#L20252):**

  ```lm2
  math\linear\cglm\mat4_print(input_matrix input_ostream)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [io.h:120](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/io.h#L120)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8e6a82e30429a6be).

- [`math\linear\mat4_rmc`](../../docs/core_catalog/bindings/math.lm2#L25445)

  помощник для R (вектор-строка) * M (матрица) * C (вектор-столбец)

  **Результат:** скалярное значение, например Б(ы)

  **Форма вызова [`glm_mat4_rmc`](../../docs/core_catalog/bindings/math.lm2#L25445):**

  ```lm2
  math\linear\cglm\mat4_rmc(input_r input_m input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat4.h:761](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat4.h#L761) · [mat4.h:777](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat4.h#L777)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_aac8747f13d29f26).

- [`math\linear\mat4_scale`](../../docs/core_catalog/bindings/math.lm2#L21372)

  масштабная (умножить на скалярную) матрицу

  **Форма вызова [`glm_mat4_scale`](../../docs/core_catalog/bindings/math.lm2#L21372):**

  ```lm2
  math\linear\cglm\mat4_scale(input_m input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat4.h:582](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat4.h#L582) · [mat4.h:592](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat4.h#L592)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1ed7b2987d645d36).

- [`math\linear\mat4_scale_p`](../../docs/core_catalog/bindings/math.lm2#L21379)

  масштабировать (умножать на скалярную) матрицу без оптимизации SIMD

  **Форма вызова [`glm_mat4_scale_p`](../../docs/core_catalog/bindings/math.lm2#L21379):**

  ```lm2
  math\linear\cglm\mat4_scale_p(input_m input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat4.h:565](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat4.h#L565) · [mat4.h:575](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat4.h#L575)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_cb6f2b27c119bfcb).

- [`math\linear\mat4_swap_col`](../../docs/core_catalog/bindings/math.lm2#L21819)

  поменять местами два столбца матрицы

  **Форма вызова [`glm_mat4_swap_col`](../../docs/core_catalog/bindings/math.lm2#L21819):**

  ```lm2
  math\linear\cglm\mat4_swap_col(input_mat input_col1 input_col2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat4.h:718](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat4.h#L718) · [mat4.h:727](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat4.h#L727)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8cd39844fa2e2d4e).

- [`math\linear\mat4_swap_row`](../../docs/core_catalog/bindings/math.lm2#L21839)

  поменять местами две строки матрицы

  **Форма вызова [`glm_mat4_swap_row`](../../docs/core_catalog/bindings/math.lm2#L21839):**

  ```lm2
  math\linear\cglm\mat4_swap_row(input_mat input_row1 input_row2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat4.h:734](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat4.h#L734) · [mat4.h:743](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat4.h#L743)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f3fc973a721fb6c5).

- [`math\linear\mat4_textrans`](../../docs/core_catalog/bindings/math.lm2#L27390)

  Создайте матрицу mat4 из parameter преобразования texture.

  **Форма вызова [`glm_mat4_textrans`](../../docs/core_catalog/bindings/math.lm2#L27390):**

  ```lm2
  math\linear\cglm\mat4_textrans(input_sx input_sy input_rot input_tx input_ty input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat4.h:803](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat4.h#L803) · [mat4.h:815](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat4.h#L815)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a2f9bb0d220c2a62).

- [`math\linear\mat4_trace`](../../docs/core_catalog/bindings/math.lm2#L10837)

  след матрицы

  **Форма вызова [`glm_mat4_trace`](../../docs/core_catalog/bindings/math.lm2#L10837):**

  ```lm2
  math\linear\cglm\mat4_trace(input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat4.h:416](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat4.h#L416) · [mat4.h:425](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat4.h#L425)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d07dff840ae4f726).

- [`math\linear\mat4_trace3`](../../docs/core_catalog/bindings/math.lm2#L10843)

  след матрицы (часть вращения)

  **Форма вызова [`glm_mat4_trace3`](../../docs/core_catalog/bindings/math.lm2#L10843):**

  ```lm2
  math\linear\cglm\mat4_trace3(input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat4.h:429](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat4.h#L429) · [mat4.h:438](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat4.h#L438)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b38c39ce0348e685).

- [`math\linear\mat4_transpose`](../../docs/core_catalog/bindings/math.lm2#L10857)

  транспонировать mat4 и сохранить результат в той же матрице

  **Форма вызова [`glm_mat4_transpose`](../../docs/core_catalog/bindings/math.lm2#L10857):**

  ```lm2
  math\linear\cglm\mat4_transpose(input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat4.h:542](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat4.h#L542) · [mat4.h:549](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat4.h#L549)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_efc09ea4a688b1ea).

- [`math\linear\mat4_transpose_to`](../../docs/core_catalog/bindings/math.lm2#L10786)

  транспонировать mat4 и сохранить в dest

  **Форма вызова [`glm_mat4_transpose_to`](../../docs/core_catalog/bindings/math.lm2#L10786):**

  ```lm2
  math\linear\cglm\mat4_transpose_to(input_m input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat4.h:511](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat4.h#L511) · [mat4.h:521](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat4.h#L521)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0f2135b132e66b19).

- [`math\linear\mat4_ucopy`](../../docs/core_catalog/bindings/math.lm2#L10920)

  скопировать все member [mat] в [dest]

  **Форма вызова [`glm_mat4_ucopy`](../../docs/core_catalog/bindings/math.lm2#L10920):**

  ```lm2
  math\linear\cglm\mat4_ucopy(input_mat input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat4.h:98](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat4.h#L98) · [mat4.h:109](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat4.h#L109)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_efa85cefd03e3092).

- [`math\linear\mat4_zero`](../../docs/core_catalog/bindings/math.lm2#L10973)

  сделать данную матрицу нулевой.

  **Форма вызова [`glm_mat4_zero`](../../docs/core_catalog/bindings/math.lm2#L10973):**

  ```lm2
  math\linear\cglm\mat4_zero(input_mat)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat4.h:193](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat4.h#L193) · [mat4.h:200](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat4.h#L200)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_12bfb98b76ecff09).

- [`math\linear\pickmatrix`](../../docs/core_catalog/bindings/math.lm2#L23014)

  определить регион комплектования

  **Форма вызова [`glm_pickmatrix`](../../docs/core_catalog/bindings/math.lm2#L23014):**

  ```lm2
  math\linear\cglm\pickmatrix(input_center input_size input_vp input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [project.h:139](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/project.h#L139) · [project.h:149](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/project.h#L149)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_df0278646d179916).

- [`math\linear\glmc_mat4_copy`](../../docs/core_catalog/bindings/math.lm2#L10867)

  **Форма вызова [`glmc_mat4_copy`](../../docs/core_catalog/bindings/math.lm2#L10867):**

  ```lm2
  math\linear\cglm\glmc_mat4_copy(input_mat input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat4.h:26](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/mat4.h#L26) · [mat4.c:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/mat4.c#L19)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3213789def1336b3).

- [`math\linear\glmc_mat4_det`](../../docs/core_catalog/bindings/math.lm2#L10929)

  **Форма вызова [`glmc_mat4_det`](../../docs/core_catalog/bindings/math.lm2#L10929):**

  ```lm2
  math\linear\cglm\glmc_mat4_det(input_mat)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat4.h:98](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/mat4.h#L98) · [mat4.c:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/mat4.c#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_bdabbf5d261364c6).

- [`math\linear\glmc_mat4_identity`](../../docs/core_catalog/bindings/math.lm2#L10949)

  **Форма вызова [`glmc_mat4_identity`](../../docs/core_catalog/bindings/math.lm2#L10949):**

  ```lm2
  math\linear\cglm\glmc_mat4_identity(input_mat)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat4.h:30](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/mat4.h#L30) · [mat4.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/mat4.c#L25)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6a30d7bdaa044b41).

- [`math\linear\glmc_mat4_identity_array`](../../docs/core_catalog/bindings/math.lm2#L17994)

  **Форма вызова [`glmc_mat4_identity_array`](../../docs/core_catalog/bindings/math.lm2#L17994):**

  ```lm2
  math\linear\cglm\glmc_mat4_identity_array(input_mat input_count)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat4.h:34](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/mat4.h#L34) · [mat4.c:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/mat4.c#L31)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2c896128b3ac1588).

- [`math\linear\glmc_mat4_ins3`](../../docs/core_catalog/bindings/math.lm2#L19493)

  **Форма вызова [`glmc_mat4_ins3`](../../docs/core_catalog/bindings/math.lm2#L19493):**

  ```lm2
  math\linear\cglm\glmc_mat4_ins3(input_mat input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat4.h:50](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/mat4.h#L50) · [mat4.c:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/mat4.c#L55)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d96d2043e94ead5b).

- [`math\linear\glmc_mat4_inv`](../../docs/core_catalog/bindings/math.lm2#L10873)

  **Форма вызова [`glmc_mat4_inv`](../../docs/core_catalog/bindings/math.lm2#L10873):**

  ```lm2
  math\linear\cglm\glmc_mat4_inv(input_mat input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat4.h:102](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/mat4.h#L102) · [mat4.c:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/mat4.c#L133)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a73f0eddbc6b3015).

- [`math\linear\glmc_mat4_inv_fast`](../../docs/core_catalog/bindings/math.lm2#L10879)

  **Форма вызова [`glmc_mat4_inv_fast`](../../docs/core_catalog/bindings/math.lm2#L10879):**

  ```lm2
  math\linear\cglm\glmc_mat4_inv_fast(input_mat input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat4.h:110](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/mat4.h#L110) · [mat4.c:145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/mat4.c#L145)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_80c9827f779ecbd5).

- [`math\linear\glmc_mat4_inv_precise`](../../docs/core_catalog/bindings/math.lm2#L10885)

  **Форма вызова [`glmc_mat4_inv_precise`](../../docs/core_catalog/bindings/math.lm2#L10885):**

  ```lm2
  math\linear\cglm\glmc_mat4_inv_precise(input_mat input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat4.h:106](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/mat4.h#L106)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b82f9a839cc2f52a).

- [`math\linear\glmc_mat4_make`](../../docs/core_catalog/bindings/math.lm2#L18164)

  **Форма вызова [`glmc_mat4_make`](../../docs/core_catalog/bindings/math.lm2#L18164):**

  ```lm2
  math\linear\cglm\glmc_mat4_make(input_src input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat4.h:126](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/mat4.h#L126) · [mat4.c:169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/mat4.c#L169)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6498661a64de2cfe).

- [`math\linear\glmc_mat4_mul`](../../docs/core_catalog/bindings/math.lm2#L10730)

  **Форма вызова [`glmc_mat4_mul`](../../docs/core_catalog/bindings/math.lm2#L10730):**

  ```lm2
  math\linear\cglm\glmc_mat4_mul(input_m1 input_m2 input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat4.h:54](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/mat4.h#L54) · [mat4.c:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/mat4.c#L61)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9a2f5f2d3ef418d1).

- [`math\linear\glmc_mat4_mulN`](../../docs/core_catalog/bindings/math.lm2#L18014)

  **Форма вызова [`glmc_mat4_mulN`](../../docs/core_catalog/bindings/math.lm2#L18014):**

  ```lm2
  math\linear\cglm\glmc_mat4_mulN(input_matrices input_len input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat4.h:58](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/mat4.h#L58) · [mat4.c:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/mat4.c#L67)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4cacc0a6447e835d).

- [`math\linear\glmc_mat4_mulv`](../../docs/core_catalog/bindings/math.lm2#L21232)

  **Форма вызова [`glmc_mat4_mulv`](../../docs/core_catalog/bindings/math.lm2#L21232):**

  ```lm2
  math\linear\cglm\glmc_mat4_mulv(input_m input_v input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat4.h:62](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/mat4.h#L62) · [mat4.c:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/mat4.c#L73)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_db52befa28de7620).

- [`math\linear\glmc_mat4_mulv3`](../../docs/core_catalog/bindings/math.lm2#L21186)

  **Форма вызова [`glmc_mat4_mulv3`](../../docs/core_catalog/bindings/math.lm2#L21186):**

  ```lm2
  math\linear\cglm\glmc_mat4_mulv3(input_m input_v input_last input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat4.h:66](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/mat4.h#L66) · [mat4.c:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/mat4.c#L79)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d682f19e481a33ca).

- [`math\linear\glmc_mat4_pick3`](../../docs/core_catalog/bindings/math.lm2#L20896)

  **Форма вызова [`glmc_mat4_pick3`](../../docs/core_catalog/bindings/math.lm2#L20896):**

  ```lm2
  math\linear\cglm\glmc_mat4_pick3(input_mat input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat4.h:42](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/mat4.h#L42) · [mat4.c:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/mat4.c#L43)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a5699a557d462ccc).

- [`math\linear\glmc_mat4_pick3t`](../../docs/core_catalog/bindings/math.lm2#L20902)

  **Форма вызова [`glmc_mat4_pick3t`](../../docs/core_catalog/bindings/math.lm2#L20902):**

  ```lm2
  math\linear\cglm\glmc_mat4_pick3t(input_mat input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat4.h:46](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/mat4.h#L46) · [mat4.c:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/mat4.c#L49)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f3efd4daa396ab53).

- [`math\linear\glmc_mat4_print`](../../docs/core_catalog/bindings/math.lm2#L20246)

  **Форма вызова [`glmc_mat4_print`](../../docs/core_catalog/bindings/math.lm2#L20246):**

  ```lm2
  math\linear\cglm\glmc_mat4_print(input_matrix input_ostream)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [io.h:20](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/io.h#L20)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_40a4b9ff625188bc).

- [`math\linear\glmc_mat4_rmc`](../../docs/core_catalog/bindings/math.lm2#L25436)

  **Форма вызова [`glmc_mat4_rmc`](../../docs/core_catalog/bindings/math.lm2#L25436):**

  ```lm2
  math\linear\cglm\glmc_mat4_rmc(input_r input_m input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat4.h:122](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/mat4.h#L122) · [mat4.c:163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/mat4.c#L163)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a10cc9eb078f1c4e).

- [`math\linear\glmc_mat4_scale`](../../docs/core_catalog/bindings/math.lm2#L21353)

  **Форма вызова [`glmc_mat4_scale`](../../docs/core_catalog/bindings/math.lm2#L21353):**

  ```lm2
  math\linear\cglm\glmc_mat4_scale(input_m input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat4.h:94](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/mat4.h#L94) · [mat4.c:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/mat4.c#L121)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_428e2320b986de07).

- [`math\linear\glmc_mat4_scale_p`](../../docs/core_catalog/bindings/math.lm2#L21359)

  **Форма вызова [`glmc_mat4_scale_p`](../../docs/core_catalog/bindings/math.lm2#L21359):**

  ```lm2
  math\linear\cglm\glmc_mat4_scale_p(input_m input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat4.h:90](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/mat4.h#L90) · [mat4.c:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/mat4.c#L115)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_aa6bdb924b2f1511).

- [`math\linear\glmc_mat4_swap_col`](../../docs/core_catalog/bindings/math.lm2#L21811)

  **Форма вызова [`glmc_mat4_swap_col`](../../docs/core_catalog/bindings/math.lm2#L21811):**

  ```lm2
  math\linear\cglm\glmc_mat4_swap_col(input_mat input_col1 input_col2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat4.h:114](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/mat4.h#L114) · [mat4.c:151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/mat4.c#L151)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_33321eeebb3119f4).

- [`math\linear\glmc_mat4_swap_row`](../../docs/core_catalog/bindings/math.lm2#L21831)

  **Форма вызова [`glmc_mat4_swap_row`](../../docs/core_catalog/bindings/math.lm2#L21831):**

  ```lm2
  math\linear\cglm\glmc_mat4_swap_row(input_mat input_row1 input_row2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat4.h:118](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/mat4.h#L118) · [mat4.c:157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/mat4.c#L157)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d8acca9b7a7a1e82).

- [`math\linear\glmc_mat4_textrans`](../../docs/core_catalog/bindings/math.lm2#L27379)

  **Форма вызова [`glmc_mat4_textrans`](../../docs/core_catalog/bindings/math.lm2#L27379):**

  ```lm2
  math\linear\cglm\glmc_mat4_textrans(input_sx input_sy input_rot input_tx input_ty input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat4.h:130](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/mat4.h#L130) · [mat4.c:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/mat4.c#L175)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f3047d557bed9743).

- [`math\linear\glmc_mat4_trace`](../../docs/core_catalog/bindings/math.lm2#L10826)

  **Форма вызова [`glmc_mat4_trace`](../../docs/core_catalog/bindings/math.lm2#L10826):**

  ```lm2
  math\linear\cglm\glmc_mat4_trace(input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat4.h:70](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/mat4.h#L70) · [mat4.c:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/mat4.c#L85)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_aedf7fd8481f08bb).

- [`math\linear\glmc_mat4_trace3`](../../docs/core_catalog/bindings/math.lm2#L10831)

  **Форма вызова [`glmc_mat4_trace3`](../../docs/core_catalog/bindings/math.lm2#L10831):**

  ```lm2
  math\linear\cglm\glmc_mat4_trace3(input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat4.h:74](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/mat4.h#L74) · [mat4.c:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/mat4.c#L91)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_90d3ea895843d49a).

- [`math\linear\glmc_mat4_transpose`](../../docs/core_catalog/bindings/math.lm2#L10851)

  **Форма вызова [`glmc_mat4_transpose`](../../docs/core_catalog/bindings/math.lm2#L10851):**

  ```lm2
  math\linear\cglm\glmc_mat4_transpose(input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat4.h:86](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/mat4.h#L86) · [mat4.c:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/mat4.c#L109)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6ab2824c086d3789).

- [`math\linear\glmc_mat4_transpose_to`](../../docs/core_catalog/bindings/math.lm2#L10779)

  **Форма вызова [`glmc_mat4_transpose_to`](../../docs/core_catalog/bindings/math.lm2#L10779):**

  ```lm2
  math\linear\cglm\glmc_mat4_transpose_to(input_m input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat4.h:82](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/mat4.h#L82) · [mat4.c:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/mat4.c#L103)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9eeb2a24b86b8ffb).

- [`math\linear\glmc_mat4_ucopy`](../../docs/core_catalog/bindings/math.lm2#L10892)

  устарел! используйте версии _copy, _ucopy

  **Форма вызова [`glmc_mat4_ucopy`](../../docs/core_catalog/bindings/math.lm2#L10892):**

  ```lm2
  math\linear\cglm\glmc_mat4_ucopy(input_mat input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat4.h:16](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/mat4.h#L16) · [mat4.h:22](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/mat4.h#L22)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8d2de2f948e8e56c).

- [`math\linear\glmc_mat4_zero`](../../docs/core_catalog/bindings/math.lm2#L10954)

  **Форма вызова [`glmc_mat4_zero`](../../docs/core_catalog/bindings/math.lm2#L10954):**

  ```lm2
  math\linear\cglm\glmc_mat4_zero(input_mat)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat4.h:38](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/mat4.h#L38) · [mat4.c:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/mat4.c#L37)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_01c42f042c6e41b3).

- [`math\linear\glmc_pickmatrix`](../../docs/core_catalog/bindings/math.lm2#L23005)

  **Форма вызова [`glmc_pickmatrix`](../../docs/core_catalog/bindings/math.lm2#L23005):**

  ```lm2
  math\linear\cglm\glmc_pickmatrix(input_center input_size input_vp input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [project.h:34](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/project.h#L34) · [project.c:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/project.c#L37)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_249d66d86f0357b2).

- [`math\linear\glms_mat4_`](../../docs/core_catalog/bindings/math.lm2#L7787)

  **Форма вызова [`glms_mat4_`](../../docs/core_catalog/bindings/math.lm2#L7787):**

  ```lm2
  math\linear\cglm\glms_mat4_(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [applesimd.h:115](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/applesimd.h#L115)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_895e1970b4127dfc).

- [`math\linear\glms_mat4_copy`](../../docs/core_catalog/bindings/math.lm2#L11196)

  **Форма вызова [`glms_mat4_copy`](../../docs/core_catalog/bindings/math.lm2#L11196):**

  ```lm2
  math\linear\cglm\glms_mat4_copy(input_mat)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat4.h:93](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat4.h#L93)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_120c9b077cc7a096).

- [`math\linear\glms_mat4_det`](../../docs/core_catalog/bindings/math.lm2#L11234)

  **Форма вызова [`glms_mat4_det`](../../docs/core_catalog/bindings/math.lm2#L11234):**

  ```lm2
  math\linear\cglm\glms_mat4_det(input_mat)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat4.h:376](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat4.h#L376)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_297fca80c2e428b8).

- [`math\linear\glms_mat4_identity`](../../docs/core_catalog/bindings/math.lm2#L27736)

  **Форма вызова [`glms_mat4_identity`](../../docs/core_catalog/bindings/math.lm2#L27736):**

  ```lm2
  math\linear\cglm\glms_mat4_identity()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [mat4.h:115](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat4.h#L115)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b2cdb806c8a617b5).

- [`math\linear\glms_mat4_identity_array`](../../docs/core_catalog/bindings/math.lm2#L18033)

  **Форма вызова [`glms_mat4_identity_array`](../../docs/core_catalog/bindings/math.lm2#L18033):**

  ```lm2
  math\linear\cglm\glms_mat4_identity_array(input_mat input_count)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat4.h:131](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat4.h#L131)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_72d717c85b91e357).

- [`math\linear\glms_mat4_ins3`](../../docs/core_catalog/bindings/math.lm2#L19873)

  **Форма вызова [`glms_mat4_ins3`](../../docs/core_catalog/bindings/math.lm2#L19873):**

  ```lm2
  math\linear\cglm\glms_mat4_ins3(input_mat input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat4.h:192](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat4.h#L192)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e8ebf636080c57cc).

- [`math\linear\glms_mat4_inv`](../../docs/core_catalog/bindings/math.lm2#L11201)

  **Форма вызова [`glms_mat4_inv`](../../docs/core_catalog/bindings/math.lm2#L11201):**

  ```lm2
  math\linear\cglm\glms_mat4_inv(input_mat)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat4.h:388](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat4.h#L388)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_96bdb9c393e6d4db).

- [`math\linear\glms_mat4_inv_fast`](../../docs/core_catalog/bindings/math.lm2#L11206)

  **Форма вызова [`glms_mat4_inv_fast`](../../docs/core_catalog/bindings/math.lm2#L11206):**

  ```lm2
  math\linear\cglm\glms_mat4_inv_fast(input_mat)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat4.h:408](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat4.h#L408)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e7375195aa6bea46).

- [`math\linear\glms_mat4_make`](../../docs/core_catalog/bindings/math.lm2#L9604)

  **Форма вызова [`glms_mat4_make`](../../docs/core_catalog/bindings/math.lm2#L9604):**

  ```lm2
  math\linear\cglm\glms_mat4_make(input_src)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat4.h:472](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat4.h#L472)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2c29bd63e98c87a5).

- [`math\linear\glms_mat4_mul`](../../docs/core_catalog/bindings/math.lm2#L11119)

  **Форма вызова [`glms_mat4_mul`](../../docs/core_catalog/bindings/math.lm2#L11119):**

  ```lm2
  math\linear\cglm\glms_mat4_mul(input_m1 input_m2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat4.h:213](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat4.h#L213)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0443a9e23c4f96b0).

- [`math\linear\glms_mat4_mulN`](../../docs/core_catalog/bindings/math.lm2#L18045)

  **Форма вызова [`glms_mat4_mulN`](../../docs/core_catalog/bindings/math.lm2#L18045):**

  ```lm2
  math\linear\cglm\glms_mat4_mulN(input_matrices input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat4.h:240](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat4.h#L240)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_815a05a8d935e49f).

- [`math\linear\glms_mat4_mulv`](../../docs/core_catalog/bindings/math.lm2#L22348)

  **Форма вызова [`glms_mat4_mulv`](../../docs/core_catalog/bindings/math.lm2#L22348):**

  ```lm2
  math\linear\cglm\glms_mat4_mulv(input_m input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat4.h:260](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat4.h#L260)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b431a7ae01ffc8a2).

- [`math\linear\glms_mat4_mulv3`](../../docs/core_catalog/bindings/math.lm2#L22308)

  **Форма вызова [`glms_mat4_mulv3`](../../docs/core_catalog/bindings/math.lm2#L22308):**

  ```lm2
  math\linear\cglm\glms_mat4_mulv3(input_m input_v input_last)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat4.h:316](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat4.h#L316)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_652925a7498585a0).

- [`math\linear\glms_mat4_pick3`](../../docs/core_catalog/bindings/math.lm2#L11220)

  **Форма вызова [`glms_mat4_pick3`](../../docs/core_catalog/bindings/math.lm2#L11220):**

  ```lm2
  math\linear\cglm\glms_mat4_pick3(input_mat)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat4.h:161](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat4.h#L161)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ed352ec5fa8723dd).

- [`math\linear\glms_mat4_pick3t`](../../docs/core_catalog/bindings/math.lm2#L11225)

  **Форма вызова [`glms_mat4_pick3t`](../../docs/core_catalog/bindings/math.lm2#L11225):**

  ```lm2
  math\linear\cglm\glms_mat4_pick3t(input_mat)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat4.h:177](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat4.h#L177)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b829653aab7cb700).

- [`math\linear\glms_mat4_print`](../../docs/core_catalog/bindings/math.lm2#L21854)

  function: матрица CGLM_INLINE void glms_mat4_print(mat4s, FILE *ostream); Матрица CGLM_INLINE void glms_mat3_print(mat3s, FILE *ostream); CGLM_INLINE void glms_vec4_print(vec4s vec, FILE *ostream); CGLM_INLINE void glms_ivec4_print(ivec3s vec, FILE *ostream); CGLM_INLINE void glms_vec3_print(vec3s vec, FILE *ostream); CGLM_INLINE void glms_ivec3_print(ivec3s vec, FILE *ostream); CGLM_INLINE void glms_vec2_print(vec2s vec, FILE *ostream); CGLM_INLINE void glms_ivec2_print(ivec3s vec, FILE *ostream); CGLM_INLINE void glms_versor_print(версия vec, FILE *ostream); CGLM_INLINE void glms_aabb_print(vec3s bbox[2], const char *tag, FILE *ostream);

  **Форма вызова [`glms_mat4_print`](../../docs/core_catalog/bindings/math.lm2#L21854):**

  ```lm2
  math\linear\cglm\glms_mat4_print(input_matrix input_ostream)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [io.h:8](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/io.h#L8) · [io.h:34](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/io.h#L34)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ad4888263904b46e).

- [`math\linear\glms_mat4_rmc`](../../docs/core_catalog/bindings/math.lm2#L25955)

  **Форма вызова [`glms_mat4_rmc`](../../docs/core_catalog/bindings/math.lm2#L25955):**

  ```lm2
  math\linear\cglm\glms_mat4_rmc(input_r input_m input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat4.h:460](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat4.h#L460)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_67db02e1e1ebb798).

- [`math\linear\glms_mat4_scale`](../../docs/core_catalog/bindings/math.lm2#L22439)

  **Форма вызова [`glms_mat4_scale`](../../docs/core_catalog/bindings/math.lm2#L22439):**

  ```lm2
  math\linear\cglm\glms_mat4_scale(input_m input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat4.h:362](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat4.h#L362)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_749d9187635cb702).

- [`math\linear\glms_mat4_scale_p`](../../docs/core_catalog/bindings/math.lm2#L22445)

  **Форма вызова [`glms_mat4_scale_p`](../../docs/core_catalog/bindings/math.lm2#L22445):**

  ```lm2
  math\linear\cglm\glms_mat4_scale_p(input_m input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat4.h:346](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat4.h#L346)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a7c6138f7a86567f).

- [`math\linear\glms_mat4_swap_col`](../../docs/core_catalog/bindings/math.lm2#L22711)

  **Форма вызова [`glms_mat4_swap_col`](../../docs/core_catalog/bindings/math.lm2#L22711):**

  ```lm2
  math\linear\cglm\glms_mat4_swap_col(input_mat input_col1 input_col2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat4.h:424](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat4.h#L424)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_fe55c4653a45c443).

- [`math\linear\glms_mat4_swap_row`](../../docs/core_catalog/bindings/math.lm2#L22724)

  **Форма вызова [`glms_mat4_swap_row`](../../docs/core_catalog/bindings/math.lm2#L22724):**

  ```lm2
  math\linear\cglm\glms_mat4_swap_row(input_mat input_row1 input_row2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat4.h:439](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat4.h#L439)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_72e29cba8eed1c2b).

- [`math\linear\glms_mat4_textrans`](../../docs/core_catalog/bindings/math.lm2#L16323)

  **Форма вызова [`glms_mat4_textrans`](../../docs/core_catalog/bindings/math.lm2#L16323):**

  ```lm2
  math\linear\cglm\glms_mat4_textrans(input_sx input_sy input_rot input_tx input_ty)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat4.h:490](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat4.h#L490)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f6142efb7075361c).

- [`math\linear\glms_mat4_trace`](../../docs/core_catalog/bindings/math.lm2#L11182)

  **Форма вызова [`glms_mat4_trace`](../../docs/core_catalog/bindings/math.lm2#L11182):**

  ```lm2
  math\linear\cglm\glms_mat4_trace(input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat4.h:275](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat4.h#L275)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_93126aa0c10451a8).

- [`math\linear\glms_mat4_trace3`](../../docs/core_catalog/bindings/math.lm2#L11187)

  **Форма вызова [`glms_mat4_trace3`](../../docs/core_catalog/bindings/math.lm2#L11187):**

  ```lm2
  math\linear\cglm\glms_mat4_trace3(input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat4.h:288](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat4.h#L288)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6a7231b863ac1f01).

- [`math\linear\glms_mat4_transpose`](../../docs/core_catalog/bindings/math.lm2#L11108)

  **Форма вызова [`glms_mat4_transpose`](../../docs/core_catalog/bindings/math.lm2#L11108):**

  ```lm2
  math\linear\cglm\glms_mat4_transpose(input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat4.h:330](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat4.h#L330)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_04c4444955d0a31b).

- [`math\linear\glms_mat4_ucopy`](../../docs/core_catalog/bindings/math.lm2#L11211)

  **Форма вызова [`glms_mat4_ucopy`](../../docs/core_catalog/bindings/math.lm2#L11211):**

  ```lm2
  math\linear\cglm\glms_mat4_ucopy(input_mat)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat4.h:79](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat4.h#L79)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3a6e8840ba194874).

- [`math\linear\glms_mat4_zero`](../../docs/core_catalog/bindings/math.lm2#L27741)

  **Форма вызова [`glms_mat4_zero`](../../docs/core_catalog/bindings/math.lm2#L27741):**

  ```lm2
  math\linear\cglm\glms_mat4_zero()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [mat4.h:147](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat4.h#L147)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e5e18573c5fc1593).

[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)
