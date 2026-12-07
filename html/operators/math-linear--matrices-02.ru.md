# Матрицы и системы уравнений — 2

Матрицы и системы уравнений — библиотеки cglm, libfixmatrix и linmath.h.

[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `math\linear`.

Размер матрицы выбирается явно. В именах cglm `matCxR` означает C столбцов и R строк; `mat4` — матрицу 4 × 4. Матричное умножение учитывает внутренний размер и порядок множителей; транспонирование меняет местами строки и столбцы.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| linmath.h | [Справка](../../docs/core_catalog/bindings/base_linmath.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/math.lm2#L31603) | Компактные операции с векторами, матрицами и кватернионами типа float. |
| cglm | [Справка](../../docs/core_catalog/bindings/extras_cglm.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/math.lm2#L7752) | Векторы, матрицы, кватернионы и преобразования для графики. |
| libfixmatrix | [Справка](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/math.lm2#L30890) | Небольшие матрицы, векторы и кватернионы на значениях libfixmath Q16.16. |

<a id="purpose-matrices"></a>
## Матрицы и системы уравнений

Построение и преобразование матриц, матричная арифметика и решение линейных систем.


<a id="family-rectangular"></a>
### Прямоугольные матрицы

| Аргументы | Назначение и использование |
| --- | --- |
| `m`, `m1`, `m2`, `src` | Прямоугольные cglm-матрицы: `matCxR` хранит C столбцов по R элементов; `glms_*` возвращает результат значением. |
| `M`, `R`, `Q`, `T`, `N`, `a`, `b` | Матрицы linmath имеют размер 4 × 4. В арифметике и построении преобразований первый аргумент получает результат; `M` в `invert`/`rotate` и при чтении `col`/`row` — исходная матрица. |
| `r`, `v`, `i` | `r` — выходной vec4 в `col`, `row`, `mul_vec4`; `v` — входной вектор, `i` — индекс строки/столбца. |
| `l`, `r`, `b`, `t`, `n`, `f` | Матрицы linmath имеют размер 4 × 4. В арифметике и построении преобразований первый аргумент получает результат; `M` в `invert`/`rotate` и при чтении `col`/`row` — исходная матрица. |
| `y_fov`, `aspect`, `angle`, `x`, `y`, `z`, `s`, `k` | Углы в радианах, отношение ширины/высоты, компоненты оси/переноса/масштаба и скалярный множитель. |

- [`math\linear\glms_mat4x2_`](../../docs/core_catalog/bindings/math.lm2#L15705)

  Обнулите mat4x2s (dest).

  **Результат:** [out] dest построил mat4x2s из необработанного pointer

  **Форма вызова [`glms_mat4x2_`](../../docs/core_catalog/bindings/math.lm2#L15705):**

  ```lm2
  math\linear\cglm\glms_mat4x2_(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat4x2.h:38](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat4x2.h#L38) · [mat4x2.h:45](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat4x2.h#L45)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1c23da14ac49a9b6).

- [`math\linear\glms_mat4x2_make`](../../docs/core_catalog/bindings/math.lm2#L9613)

  **Форма вызова [`glms_mat4x2_make`](../../docs/core_catalog/bindings/math.lm2#L9613):**

  ```lm2
  math\linear\cglm\glms_mat4x2_make(input_src)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat4x2.h:59](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat4x2.h#L59)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6b31b5564da5c6ed).

- [`math\linear\glms_mat4x2_mul`](../../docs/core_catalog/bindings/math.lm2#L22818)

  **Форма вызова [`glms_mat4x2_mul`](../../docs/core_catalog/bindings/math.lm2#L22818):**

  ```lm2
  math\linear\cglm\glms_mat4x2_mul(input_m1 input_m2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat4x2.h:78](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat4x2.h#L78)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6586f8a41405bbc6).

- [`math\linear\glms_mat4x2_mulv`](../../docs/core_catalog/bindings/math.lm2#L22830)

  **Форма вызова [`glms_mat4x2_mulv`](../../docs/core_catalog/bindings/math.lm2#L22830):**

  ```lm2
  math\linear\cglm\glms_mat4x2_mulv(input_m input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat4x2.h:93](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat4x2.h#L93)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3e953267f579c313).

- [`math\linear\glms_mat4x2_scale`](../../docs/core_catalog/bindings/math.lm2#L22842)

  **Форма вызова [`glms_mat4x2_scale`](../../docs/core_catalog/bindings/math.lm2#L22842):**

  ```lm2
  math\linear\cglm\glms_mat4x2_scale(input_m input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat4x2.h:121](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat4x2.h#L121)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_410664c1e958edfa).

- [`math\linear\glms_mat4x2_transpose`](../../docs/core_catalog/bindings/math.lm2#L11344)

  **Форма вызова [`glms_mat4x2_transpose`](../../docs/core_catalog/bindings/math.lm2#L11344):**

  ```lm2
  math\linear\cglm\glms_mat4x2_transpose(input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat4x2.h:107](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat4x2.h#L107)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_49a88a16153fcd14).

- [`math\linear\glms_mat4x2_zero`](../../docs/core_catalog/bindings/math.lm2#L27749)

  **Форма вызова [`glms_mat4x2_zero`](../../docs/core_catalog/bindings/math.lm2#L27749):**

  ```lm2
  math\linear\cglm\glms_mat4x2_zero()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [mat4x2.h:45](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat4x2.h#L45)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_022077fd22a8c29e).

- [`math\linear\glms_mat4x3_`](../../docs/core_catalog/bindings/math.lm2#L15716)

  Обнулите mat4x3s (dest).

  **Результат:** [out] dest — mat4x3s, созданный из raw pointer.

  **Форма вызова [`glms_mat4x3_`](../../docs/core_catalog/bindings/math.lm2#L15716):**

  ```lm2
  math\linear\cglm\glms_mat4x3_(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat4x3.h:37](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat4x3.h#L37) · [mat4x3.h:44](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat4x3.h#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_53bdcf1bd000a97d).

- [`math\linear\glms_mat4x3_make`](../../docs/core_catalog/bindings/math.lm2#L9622)

  **Форма вызова [`glms_mat4x3_make`](../../docs/core_catalog/bindings/math.lm2#L9622):**

  ```lm2
  math\linear\cglm\glms_mat4x3_make(input_src)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat4x3.h:58](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat4x3.h#L58)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_bcaf2da18de9ec99).

- [`math\linear\glms_mat4x3_mul`](../../docs/core_catalog/bindings/math.lm2#L22932)

  **Форма вызова [`glms_mat4x3_mul`](../../docs/core_catalog/bindings/math.lm2#L22932):**

  ```lm2
  math\linear\cglm\glms_mat4x3_mul(input_m1 input_m2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat4x3.h:77](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat4x3.h#L77)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e0899c66149c37fb).

- [`math\linear\glms_mat4x3_mulv`](../../docs/core_catalog/bindings/math.lm2#L22944)

  **Форма вызова [`glms_mat4x3_mulv`](../../docs/core_catalog/bindings/math.lm2#L22944):**

  ```lm2
  math\linear\cglm\glms_mat4x3_mulv(input_m input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat4x3.h:92](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat4x3.h#L92)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_458d2de486e547b7).

- [`math\linear\glms_mat4x3_scale`](../../docs/core_catalog/bindings/math.lm2#L22956)

  **Форма вызова [`glms_mat4x3_scale`](../../docs/core_catalog/bindings/math.lm2#L22956):**

  ```lm2
  math\linear\cglm\glms_mat4x3_scale(input_m input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat4x3.h:120](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat4x3.h#L120)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c8a797436cc2610a).

- [`math\linear\glms_mat4x3_transpose`](../../docs/core_catalog/bindings/math.lm2#L11386)

  **Форма вызова [`glms_mat4x3_transpose`](../../docs/core_catalog/bindings/math.lm2#L11386):**

  ```lm2
  math\linear\cglm\glms_mat4x3_transpose(input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat4x3.h:106](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat4x3.h#L106)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4603411aef22a3c4).

- [`math\linear\glms_mat4x3_zero`](../../docs/core_catalog/bindings/math.lm2#L27757)

  **Форма вызова [`glms_mat4x3_zero`](../../docs/core_catalog/bindings/math.lm2#L27757):**

  ```lm2
  math\linear\cglm\glms_mat4x3_zero()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [mat4x3.h:44](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat4x3.h#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_645daca3d2a3cfa1).

- [`math\linear\mat4x4_add`](../../docs/core_catalog/bindings/math.lm2#L31732)

  **Форма вызова [`mat4x4_add`](../../docs/core_catalog/bindings/math.lm2#L31732):**

  ```lm2
  math\linear\linmath\mat4x4_add(input_M input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [linmath.h:140](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L140)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_a91b25f97bef8e88).

- [`math\linear\mat4x4_arcball`](../../docs/core_catalog/bindings/math.lm2#L31776)

  **Форма вызова [`mat4x4_arcball`](../../docs/core_catalog/bindings/math.lm2#L31776):**

  ```lm2
  math\linear\linmath\mat4x4_arcball(input_R input_M input__a input__b input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [linmath.h:576](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L576)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_8ccb6d15de0c0dc7).

- [`math\linear\mat4x4_col`](../../docs/core_catalog/bindings/math.lm2#L32210)

  **Форма вызова [`mat4x4_col`](../../docs/core_catalog/bindings/math.lm2#L32210):**

  ```lm2
  math\linear\linmath\mat4x4_col(input_r input_M input_i)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [linmath.h:125](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L125)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_09c54dc7816ec8e4).

- [`math\linear\mat4x4_dup`](../../docs/core_catalog/bindings/math.lm2#L31693)

  **Форма вызова [`mat4x4_dup`](../../docs/core_catalog/bindings/math.lm2#L31693):**

  ```lm2
  math\linear\linmath\mat4x4_dup(input_M input_N)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [linmath.h:113](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L113)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_8dea46093a5fda1a).

- [`math\linear\mat4x4_from_vec3_mul_outer`](../../docs/core_catalog/bindings/math.lm2#L31875)

  **Форма вызова [`mat4x4_from_vec3_mul_outer`](../../docs/core_catalog/bindings/math.lm2#L31875):**

  ```lm2
  math\linear\linmath\mat4x4_from_vec3_mul_outer(input_M input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [linmath.h:202](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L202)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_9b2da424afddb6fa).

- [`math\linear\mat4x4_frustum`](../../docs/core_catalog/bindings/math.lm2#L31957)

  **Форма вызова [`mat4x4_frustum`](../../docs/core_catalog/bindings/math.lm2#L31957):**

  ```lm2
  math\linear\linmath\mat4x4_frustum(input_M input_l input_r input_b input_t input_n input_f)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [linmath.h:342](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L342)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_c977f362f4cc7b41).

- [`math\linear\mat4x4_identity`](../../docs/core_catalog/bindings/math.lm2#L31673)

  **Форма вызова [`mat4x4_identity`](../../docs/core_catalog/bindings/math.lm2#L31673):**

  ```lm2
  math\linear\linmath\mat4x4_identity(input_M)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [linmath.h:106](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L106)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_8afa026c8a3953bb).

- [`math\linear\mat4x4_invert`](../../docs/core_catalog/bindings/math.lm2#L31719)

  **Форма вызова [`mat4x4_invert`](../../docs/core_catalog/bindings/math.lm2#L31719):**

  ```lm2
  math\linear\linmath\mat4x4_invert(input_T input_M)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [linmath.h:278](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L278)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_dd82e666a6bd6b54).

- [`math\linear\mat4x4_look_at`](../../docs/core_catalog/bindings/math.lm2#L31890)

  **Форма вызова [`mat4x4_look_at`](../../docs/core_catalog/bindings/math.lm2#L31890):**

  ```lm2
  math\linear\linmath\mat4x4_look_at(input_m input_eye input_center input_up)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [linmath.h:400](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L400)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_6ad1151670490ac7).

- [`math\linear\mat4x4_mul`](../../docs/core_catalog/bindings/math.lm2#L31739)

  **Форма вызова [`mat4x4_mul`](../../docs/core_catalog/bindings/math.lm2#L31739):**

  ```lm2
  math\linear\linmath\mat4x4_mul(input_M input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [linmath.h:165](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L165)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_7597625fb04e8871).

- [`math\linear\mat4x4_mul_vec4`](../../docs/core_catalog/bindings/math.lm2#L32197)

  **Форма вызова [`mat4x4_mul_vec4`](../../docs/core_catalog/bindings/math.lm2#L32197):**

  ```lm2
  math\linear\linmath\mat4x4_mul_vec4(input_r input_M input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [linmath.h:176](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L176)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_7b5a96bd2f0100e4).

- [`math\linear\mat4x4_ortho`](../../docs/core_catalog/bindings/math.lm2#L31968)

  **Форма вызова [`mat4x4_ortho`](../../docs/core_catalog/bindings/math.lm2#L31968):**

  ```lm2
  math\linear\linmath\mat4x4_ortho(input_M input_l input_r input_b input_t input_n input_f)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [linmath.h:358](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L358)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_b1084dc8db452964).

- [`math\linear\mat4x4_orthonormalize`](../../docs/core_catalog/bindings/math.lm2#L31709)

  **Форма вызова [`mat4x4_orthonormalize`](../../docs/core_catalog/bindings/math.lm2#L31709):**

  ```lm2
  math\linear\linmath\mat4x4_orthonormalize(input_R input_M)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [linmath.h:319](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L319)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_6d4d0c7a2a64debd).

- [`math\linear\mat4x4_perspective`](../../docs/core_catalog/bindings/math.lm2#L31936)

  **Форма вызова [`mat4x4_perspective`](../../docs/core_catalog/bindings/math.lm2#L31936):**

  ```lm2
  math\linear\linmath\mat4x4_perspective(input_m input_y_fov input_aspect input_n input_f)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [linmath.h:374](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L374)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_3faf16e0c33c8372).

- [`math\linear\mat4x4_rotate`](../../docs/core_catalog/bindings/math.lm2#L31851)

  **Форма вызова [`mat4x4_rotate`](../../docs/core_catalog/bindings/math.lm2#L31851):**

  ```lm2
  math\linear\linmath\mat4x4_rotate(input_R input_M input_x input_y input_z input_angle)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [linmath.h:208](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L208)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_a590700f113d9380).

- [`math\linear\mat4x4_rotate_X`](../../docs/core_catalog/bindings/math.lm2#L31801)

  **Форма вызова [`mat4x4_rotate_X`](../../docs/core_catalog/bindings/math.lm2#L31801):**

  ```lm2
  math\linear\linmath\mat4x4_rotate_X(input_Q input_M input_angle)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [linmath.h:242](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L242)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_a778bbc83299b418).

- [`math\linear\mat4x4_rotate_Y`](../../docs/core_catalog/bindings/math.lm2#L31808)

  **Форма вызова [`mat4x4_rotate_Y`](../../docs/core_catalog/bindings/math.lm2#L31808):**

  ```lm2
  math\linear\linmath\mat4x4_rotate_Y(input_Q input_M input_angle)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [linmath.h:254](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L254)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_9f9f4d15de279a44).

- [`math\linear\mat4x4_rotate_Z`](../../docs/core_catalog/bindings/math.lm2#L31815)

  **Форма вызова [`mat4x4_rotate_Z`](../../docs/core_catalog/bindings/math.lm2#L31815):**

  ```lm2
  math\linear\linmath\mat4x4_rotate_Z(input_Q input_M input_angle)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [linmath.h:266](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L266)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_e789b9cc963d2cd5).

- [`math\linear\mat4x4_row`](../../docs/core_catalog/bindings/math.lm2#L32217)

  **Форма вызова [`mat4x4_row`](../../docs/core_catalog/bindings/math.lm2#L32217):**

  ```lm2
  math\linear\linmath\mat4x4_row(input_r input_M input_i)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [linmath.h:119](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L119)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_2a297bc79c9925f4).

- [`math\linear\mat4x4_scale`](../../docs/core_catalog/bindings/math.lm2#L31789)

  **Форма вызова [`mat4x4_scale`](../../docs/core_catalog/bindings/math.lm2#L31789):**

  ```lm2
  math\linear\linmath\mat4x4_scale(input_M input_a input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [linmath.h:152](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L152)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_e83854fb6389a433).

- [`math\linear\mat4x4_scale_aniso`](../../docs/core_catalog/bindings/math.lm2#L31832)

  **Форма вызова [`mat4x4_scale_aniso`](../../docs/core_catalog/bindings/math.lm2#L31832):**

  ```lm2
  math\linear\linmath\mat4x4_scale_aniso(input_M input_a input_x input_y input_z)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [linmath.h:158](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L158)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_7dbff20d15e52dc9).

- [`math\linear\mat4x4_sub`](../../docs/core_catalog/bindings/math.lm2#L31746)

  **Форма вызова [`mat4x4_sub`](../../docs/core_catalog/bindings/math.lm2#L31746):**

  ```lm2
  math\linear\linmath\mat4x4_sub(input_M input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [linmath.h:146](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L146)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_73a57e9e7bcc3072).

- [`math\linear\mat4x4_translate`](../../docs/core_catalog/bindings/math.lm2#L31919)

  **Форма вызова [`mat4x4_translate`](../../docs/core_catalog/bindings/math.lm2#L31919):**

  ```lm2
  math\linear\linmath\mat4x4_translate(input_T input_x input_y input_z)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [linmath.h:185](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L185)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_6fad30afe3ef34b2).

- [`math\linear\mat4x4_translate_in_place`](../../docs/core_catalog/bindings/math.lm2#L31905)

  **Форма вызова [`mat4x4_translate_in_place`](../../docs/core_catalog/bindings/math.lm2#L31905):**

  ```lm2
  math\linear\linmath\mat4x4_translate_in_place(input_M input_x input_y input_z)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [linmath.h:192](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L192)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_eb22c9b9f7de5934).

- [`math\linear\mat4x4_transpose`](../../docs/core_catalog/bindings/math.lm2#L31699)

  **Форма вызова [`mat4x4_transpose`](../../docs/core_catalog/bindings/math.lm2#L31699):**

  ```lm2
  math\linear\linmath\mat4x4_transpose(input_M input_N)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [linmath.h:131](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L131)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_8468552a2a3fa44b).

<a id="family-matrix4"></a>
### Матрицы 4 × 4

| Аргументы | Назначение и использование |
| --- | --- |
| `center`, `size` | Центр `[x, y]` и размер `[width, height]` выбранной области окна. |
| `vp` | Viewport `[x, y, width, height]`; результат — матрица, отображающая выбранную область на весь viewport. |

- [`math\linear\glms_pickmatrix`](../../docs/core_catalog/bindings/math.lm2#L23372)

  определить регион комплектования

  **Результат:** координаты проекции

  **Форма вызова [`glms_pickmatrix`](../../docs/core_catalog/bindings/math.lm2#L23372):**

  ```lm2
  math\linear\cglm\glms_pickmatrix(input_center input_size input_vp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [project.h:146](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/project.h#L146) · [project.h:156](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/project.h#L156)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a7bc8d4d9d374162).

<a id="family-fixed"></a>
### Вычисления с Q16.16

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b`, `matrix`, `at`, `bt` | Матрицы `mf16`: размеры хранятся в `rows`/`columns`, элементы — Q16.16. `at` и `bt` передаются уже транспонированными. |
| `dest`, `q`, `r` | Матрица результата; QR-разложение заполняет `q` и `r`. |
| `scalar`, `value` | Скаляр для умножения, деления или заполнения в том же формате Q16.16. |
| `reorthogonalize` | Повторная ортогонализация при QR-разложении. |

- [`math\linear\mf16_add`](../../docs/core_catalog/bindings/math.lm2#L31170)

  Кроме сложения и вычитания разрешены a = dest и b = dest.

  **Форма вызова [`mf16_add`](../../docs/core_catalog/bindings/math.lm2#L31170):**

  ```lm2
  math\linear\libfixmatrix\mf16_add(input_dest input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [fixmatrix.h:80](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L80) · [fixmatrix.h:81](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L81)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_9b5f724e8d4e66de).

- [`math\linear\mf16_cholesky`](../../docs/core_catalog/bindings/math.lm2#L31102)

  Разложение Холецкого симметричной положительно определенной матрицы (квадратный корень матрицы)

  **Форма вызова [`mf16_cholesky`](../../docs/core_catalog/bindings/math.lm2#L31102):**

  ```lm2
  math\linear\libfixmatrix\mf16_cholesky(input_dest input_matrix)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [fixmatrix.c:406](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.c#L406) · [fixmatrix.h:125](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L125)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_eeddb47ff9c38534).

- [`math\linear\mf16_div_s`](../../docs/core_catalog/bindings/math.lm2#L31129)

  **Форма вызова [`mf16_div_s`](../../docs/core_catalog/bindings/math.lm2#L31129):**

  ```lm2
  math\linear\libfixmatrix\mf16_div_s(input_dest input_matrix input_scalar)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [fixmatrix.h:91](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L91)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_8fe3b7524ccf3b09).

- [`math\linear\mf16_fill`](../../docs/core_catalog/bindings/math.lm2#L31083)

  function инициализации. Они ожидают, что количество строк и столбцов будет установлено вызывающим абонентом, все остальное инициализируется function.

  **Форма вызова [`mf16_fill`](../../docs/core_catalog/bindings/math.lm2#L31083):**

  ```lm2
  math\linear\libfixmatrix\mf16_fill(input_dest input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [fixmatrix.c:4](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.c#L4) · [fixmatrix.h:62](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L62)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_d47daf5b099cb261).

- [`math\linear\mf16_fill_diagonal`](../../docs/core_catalog/bindings/math.lm2#L31090)

  Заполните диагональные записи заданным значением, а все остальное нулями и очистите статус ошибки.

  **Форма вызова [`mf16_fill_diagonal`](../../docs/core_catalog/bindings/math.lm2#L31090):**

  ```lm2
  math\linear\libfixmatrix\mf16_fill_diagonal(input_dest input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [fixmatrix.h:68](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L68) · [fixmatrix.h:69](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L69)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_815efb4ef6d87d4e).

- [`math\linear\mf16_invert_lt`](../../docs/core_catalog/bindings/math.lm2#L31109)

  Матричное обращение матрицы путем ее нижнетреугольного разложения.

  **Форма вызова [`mf16_invert_lt`](../../docs/core_catalog/bindings/math.lm2#L31109):**

  ```lm2
  math\linear\libfixmatrix\mf16_invert_lt(input_dest input_matrix)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [fixmatrix.c:484](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.c#L484) · [fixmatrix.h:141](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L141)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_dabeddf574585582).

- [`math\linear\mf16_mul`](../../docs/core_catalog/bindings/math.lm2#L31178)

  Операции между двумя матрицами

  **Форма вызова [`mf16_mul`](../../docs/core_catalog/bindings/math.lm2#L31178):**

  ```lm2
  math\linear\libfixmatrix\mf16_mul(input_dest input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [fixmatrix.c:35](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.c#L35) · [fixmatrix.h:71](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L71)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_6cf9b89544559a6a).

- [`math\linear\mf16_mul_at`](../../docs/core_catalog/bindings/math.lm2#L31211)

  Умножить транспонирование at на b

  **Форма вызова [`mf16_mul_at`](../../docs/core_catalog/bindings/math.lm2#L31211):**

  ```lm2
  math\linear\libfixmatrix\mf16_mul_at(input_dest input_at input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [fixmatrix.c:70](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.c#L70) · [fixmatrix.h:74](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L74)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_1b658dde67f7005f).

- [`math\linear\mf16_mul_bt`](../../docs/core_catalog/bindings/math.lm2#L31198)

  Умножьте a с транспонированием bt

  **Форма вызова [`mf16_mul_bt`](../../docs/core_catalog/bindings/math.lm2#L31198):**

  ```lm2
  math\linear\libfixmatrix\mf16_mul_bt(input_dest input_a input_bt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [fixmatrix.h:77](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L77) · [fixmatrix.h:78](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L78)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_e750a3b914e05c59).

- [`math\linear\mf16_mul_s`](../../docs/core_catalog/bindings/math.lm2#L31137)

  Операции над матрицей и скалярной матрицей и псевдонимом dest.

  **Форма вызова [`mf16_mul_s`](../../docs/core_catalog/bindings/math.lm2#L31137):**

  ```lm2
  math\linear\libfixmatrix\mf16_mul_s(input_dest input_matrix input_scalar)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [fixmatrix.h:88](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L88) · [fixmatrix.h:90](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L90)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_8b99ed3c63cc877c).

- [`math\linear\mf16_qr_decomposition`](../../docs/core_catalog/bindings/math.lm2#L31239)

  QR-разложение матрицы

  **Форма вызова [`mf16_qr_decomposition`](../../docs/core_catalog/bindings/math.lm2#L31239):**

  ```lm2
  math\linear\libfixmatrix\mf16_qr_decomposition(input_q input_r input_matrix input_reorthogonalize)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [fixmatrix.h:93](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L93) · [fixmatrix.h:112](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L112)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_430c6b6cd34a0b11).

- [`math\linear\mf16_solve`](../../docs/core_catalog/bindings/math.lm2#L31156)

  Решение системы линейных уравнений Ax = b или, что то же самое, левого деления A\b с использованием QR-разложения. Матрица — это b, а x сохраняется в dest. Dest может иметь псевдоним с матрицей или q, но не с r. матрица может иметь несколько столбцов, которые затем решаются независимо. Если вы действительно хотите и думаете, что инвертировать матрицы — это хорошая идея, вы можете сделать это, передав идентификационную матрицу как 'matrix'.

  **Форма вызова [`mf16_solve`](../../docs/core_catalog/bindings/math.lm2#L31156):**

  ```lm2
  math\linear\libfixmatrix\mf16_solve(input_dest input_q input_r input_matrix)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [fixmatrix.h:114](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L114) · [fixmatrix.h:123](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L123)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_3ad3cbe1f15c479f).

- [`math\linear\mf16_sub`](../../docs/core_catalog/bindings/math.lm2#L31185)

  **Форма вызова [`mf16_sub`](../../docs/core_catalog/bindings/math.lm2#L31185):**

  ```lm2
  math\linear\libfixmatrix\mf16_sub(input_dest input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [fixmatrix.h:82](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L82)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_8efd1b3e777d52e6).

- [`math\linear\mf16_transpose`](../../docs/core_catalog/bindings/math.lm2#L31116)

  Операции с одной матрицей и псевдонимом dest can.

  **Форма вызова [`mf16_transpose`](../../docs/core_catalog/bindings/math.lm2#L31116):**

  ```lm2
  math\linear\libfixmatrix\mf16_transpose(input_dest input_matrix)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [fixmatrix.c:172](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.c#L172) · [fixmatrix.h:84](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L84)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_19748d40ecea5ec3).

[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)
