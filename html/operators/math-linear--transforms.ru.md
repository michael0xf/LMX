# Перенос, поворот и масштаб

Перенос, поворот и масштаб — библиотека cglm.

[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `math\linear`.

Перенос, поворот и масштаб строят или изменяют матрицу преобразования. Операции с суффиксом `_to` записывают результат в отдельное назначение. При составлении преобразований порядок умножения определяет конечное положение точки.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| cglm | [Справка](../../docs/core_catalog/bindings/extras_cglm.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/math.lm2#L7752) | Векторы, матрицы, кватернионы и преобразования для графики. |

<a id="purpose-transforms"></a>
## Перенос, поворот и масштаб

Аффинные преобразования и разложение преобразования на перенос, поворот и масштаб.


<a id="family-decompose"></a>
### Параметры готового преобразования

| Аргументы | Назначение и использование |
| --- | --- |
| `m` | Исходная матрица преобразования 4 × 4. |
| `t`, `r`, `s` | Выходные компоненты разложения: перенос, поворот и масштаб; `s` содержит три коэффициента масштаба. |

- [`math\linear\decompose`](../../docs/core_catalog/bindings/math.lm2#L21211)

  разложить аффинное преобразование, TODO: извлечь коэффициенты сдвига. DON'T передает проецируемую матрицу здесь

  **Форма вызова [`glm_decompose`](../../docs/core_catalog/bindings/math.lm2#L21211):**

  ```lm2
  math\linear\cglm\decompose(input_m input_t input_r input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine.h:219](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine.h#L219) · [affine.h:230](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine.h#L230)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ee4e3350297a7afc).

- [`math\linear\decompose_rs`](../../docs/core_catalog/bindings/math.lm2#L20930)

  разложить матрицу вращения (mat4) и масштабный вектор [Sx, Sy, Sz] DON'T передать здесь проецируемую матрицу

  **Форма вызова [`glm_decompose_rs`](../../docs/core_catalog/bindings/math.lm2#L20930):**

  ```lm2
  math\linear\cglm\decompose_rs(input_m input_r input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine.h:180](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine.h#L180) · [affine.h:190](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine.h#L190)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0750098ddcf7d710).

- [`math\linear\decompose_scalev`](../../docs/core_catalog/bindings/math.lm2#L20966)

  разложить масштабный вектор

  **Форма вызова [`glm_decompose_scalev`](../../docs/core_catalog/bindings/math.lm2#L20966):**

  ```lm2
  math\linear\cglm\decompose_scalev(input_m input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine.h:150](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine.h#L150) · [affine.h:158](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine.h#L158)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_765c65b6bb15f26e).

- [`math\linear\glmc_decompose`](../../docs/core_catalog/bindings/math.lm2#L21219)

  **Форма вызова [`glmc_decompose`](../../docs/core_catalog/bindings/math.lm2#L21219):**

  ```lm2
  math\linear\cglm\glmc_decompose(input_m input_t input_r input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine.h:102](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/affine.h#L102) · [affine.c:205](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/affine.c#L205)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3236caa3369e151c).

- [`math\linear\glmc_decompose_rs`](../../docs/core_catalog/bindings/math.lm2#L20937)

  **Форма вызова [`glmc_decompose_rs`](../../docs/core_catalog/bindings/math.lm2#L20937):**

  ```lm2
  math\linear\cglm\glmc_decompose_rs(input_m input_r input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine.h:98](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/affine.h#L98) · [affine.c:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/affine.c#L133)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_98925863688f663d).

- [`math\linear\glmc_decompose_scalev`](../../docs/core_catalog/bindings/math.lm2#L20972)

  **Форма вызова [`glmc_decompose_scalev`](../../docs/core_catalog/bindings/math.lm2#L20972):**

  ```lm2
  math\linear\cglm\glmc_decompose_scalev(input_m input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine.h:90](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/affine.h#L90) · [affine.c:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/affine.c#L121)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_cf7337b30664a723).

- [`math\linear\glms_decompose`](../../docs/core_catalog/bindings/math.lm2#L22253)

  разложить аффинное преобразование, TODO: извлечь коэффициенты сдвига. DON'T передает проецируемую матрицу здесь

  **Форма вызова [`glms_decompose`](../../docs/core_catalog/bindings/math.lm2#L22253):**

  ```lm2
  math\linear\cglm\glms_decompose(input_m input_t input_r input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine.h:183](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine.h#L183) · [affine.h:194](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine.h#L194)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3966b093b128b866).

- [`math\linear\glms_decompose_rs`](../../docs/core_catalog/bindings/math.lm2#L22213)

  разложить матрицу вращения (mat4) и масштабный вектор [Sx, Sy, Sz] DON'T передать здесь проецируемую матрицу

  **Форма вызова [`glms_decompose_rs`](../../docs/core_catalog/bindings/math.lm2#L22213):**

  ```lm2
  math\linear\cglm\glms_decompose_rs(input_m input_r input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine.h:169](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine.h#L169) · [affine.h:179](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine.h#L179)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c354b7e8d10cf671).

- [`math\linear\glms_decompose_scalev`](../../docs/core_catalog/bindings/math.lm2#L11157)

  разложить масштабный вектор

  **Результат:** масштабный вектор (Sx, Sy, Sz)

  **Форма вызова [`glms_decompose_scalev`](../../docs/core_catalog/bindings/math.lm2#L11157):**

  ```lm2
  math\linear\cglm\glms_decompose_scalev(input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine.h:141](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine.h#L141) · [affine.h:149](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine.h#L149)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b88a7bfc8221aa22).

<a id="family-rotation"></a>
### Поворот

| Аргументы | Назначение и использование |
| --- | --- |
| `m` | Матрица 4 × 4 (для `rotate2d` — 3 × 3). В формах без отдельного назначения поворот меняет её на месте. |
| `angle`, `rad`, `angles` | Угол или три угла Euler в радианах. |
| `axis`, `pivot` | Трёхкомпонентная ось и центр поворота. |
| `ord` | Порядок осей Euler для операции с явным выбором порядка. |
| `dest` | Место для результирующей матрицы; `glms_*` возвращает её значением. |

- [`math\linear\euler`](../../docs/core_catalog/bindings/math.lm2#L23601)

  построить матрицу вращения по углам Эйлера

  **Форма вызова [`glm_euler`](../../docs/core_catalog/bindings/math.lm2#L23601):**

  ```lm2
  math\linear\cglm\euler(input_angles input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [euler.h:168](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/euler.h#L168) · [euler.h:176](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/euler.h#L176)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5b5a142f8a83dc26).

- [`math\linear\euler_angles`](../../docs/core_catalog/bindings/math.lm2#L20949)

  извлечь углы Эйлера (в радианах), используя порядок xyz

  **Форма вызова [`glm_euler_angles`](../../docs/core_catalog/bindings/math.lm2#L20949):**

  ```lm2
  math\linear\cglm\euler_angles(input_m input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [euler.h:92](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/euler.h#L92) · [euler.h:100](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/euler.h#L100)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6e2bac74ff3f0483).

- [`math\linear\euler_by_order`](../../docs/core_catalog/bindings/math.lm2#L23549)

  построить матрицу вращения по углам Эйлера

  **Форма вызова [`glm_euler_by_order`](../../docs/core_catalog/bindings/math.lm2#L23549):**

  ```lm2
  math\linear\cglm\euler_by_order(input_angles input_ord input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [euler.h:373](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/euler.h#L373) · [euler.h:382](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/euler.h#L382)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_25b0fb5a8eeaa8f2).

- [`math\linear\euler_order`](../../docs/core_catalog/bindings/math.lm2#L9528)

  type: перечисление glm_euler_seq

  **Форма вызова [`glm_euler_order`](../../docs/core_catalog/bindings/math.lm2#L9528):**

  ```lm2
  math\linear\cglm\euler_order(input_ord)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [euler.h:16](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/euler.h#L16) · [euler.h:88](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/euler.h#L88)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2367eaea45e994ce).

- [`math\linear\euler_xyz`](../../docs/core_catalog/bindings/math.lm2#L23608)

  построить матрицу вращения по углам Эйлера

  **Форма вызова [`glm_euler_xyz`](../../docs/core_catalog/bindings/math.lm2#L23608):**

  ```lm2
  math\linear\cglm\euler_xyz(input_angles input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [euler.h:130](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/euler.h#L130) · [euler.h:138](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/euler.h#L138)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_cd73a15c2f8d075c).

- [`math\linear\euler_xzy`](../../docs/core_catalog/bindings/math.lm2#L23615)

  построить матрицу вращения по углам Эйлера

  **Форма вызова [`glm_euler_xzy`](../../docs/core_catalog/bindings/math.lm2#L23615):**

  ```lm2
  math\linear\cglm\euler_xzy(input_angles input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [euler.h:180](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/euler.h#L180) · [euler.h:188](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/euler.h#L188)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3151f28edabae23f).

- [`math\linear\euler_yxz`](../../docs/core_catalog/bindings/math.lm2#L23622)

  построить матрицу вращения по углам Эйлера

  **Форма вызова [`glm_euler_yxz`](../../docs/core_catalog/bindings/math.lm2#L23622):**

  ```lm2
  math\linear\cglm\euler_yxz(input_angles input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [euler.h:219](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/euler.h#L219) · [euler.h:227](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/euler.h#L227)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d61e19178f28b2ac).

- [`math\linear\euler_yzx`](../../docs/core_catalog/bindings/math.lm2#L23629)

  построить матрицу вращения по углам Эйлера

  **Форма вызова [`glm_euler_yzx`](../../docs/core_catalog/bindings/math.lm2#L23629):**

  ```lm2
  math\linear\cglm\euler_yzx(input_angles input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [euler.h:258](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/euler.h#L258) · [euler.h:266](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/euler.h#L266)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f12ffc562ae2e325).

- [`math\linear\euler_zxy`](../../docs/core_catalog/bindings/math.lm2#L23636)

  построить матрицу вращения по углам Эйлера

  **Форма вызова [`glm_euler_zxy`](../../docs/core_catalog/bindings/math.lm2#L23636):**

  ```lm2
  math\linear\cglm\euler_zxy(input_angles input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [euler.h:297](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/euler.h#L297) · [euler.h:305](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/euler.h#L305)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_134aadb293e1d4c4).

- [`math\linear\euler_zyx`](../../docs/core_catalog/bindings/math.lm2#L23643)

  построить матрицу вращения по углам Эйлера

  **Форма вызова [`glm_euler_zyx`](../../docs/core_catalog/bindings/math.lm2#L23643):**

  ```lm2
  math\linear\cglm\euler_zyx(input_angles input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [euler.h:335](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/euler.h#L335) · [euler.h:343](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/euler.h#L343)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3d5f2c6009e708c3).

- [`math\linear\rotate`](../../docs/core_catalog/bindings/math.lm2#L21681)

  повернуть существующую матрицу преобразования вокруг заданной оси на угол ORIGIN (0,0,0)

  **Форма вызова [`glm_rotate`](../../docs/core_catalog/bindings/math.lm2#L21681):**

  ```lm2
  math\linear\cglm\rotate(input_m input_angle input_axis)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine-pre.h:209](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine-pre.h#L209) · [affine-pre.h:236](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine-pre.h#L236)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_674e797456f0faf7).

- [`math\linear\rotate2d`](../../docs/core_catalog/bindings/math.lm2#L19685)

  повернуть существующую матрицу 2D-преобразования вокруг оси Z на угол и сохранить результат в той же матрице

  **Форма вызова [`glm_rotate2d`](../../docs/core_catalog/bindings/math.lm2#L19685):**

  ```lm2
  math\linear\cglm\rotate2d(input_m input_angle)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine2d.h:209](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine2d.h#L209) · [affine2d.h:218](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine2d.h#L218)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f9961a304b5c67f7).

- [`math\linear\rotate2d_make`](../../docs/core_catalog/bindings/math.lm2#L19692)

  создает матрицу вращения NEW на угол вокруг оси Z

  **Форма вызова [`glm_rotate2d_make`](../../docs/core_catalog/bindings/math.lm2#L19692):**

  ```lm2
  math\linear\cglm\rotate2d_make(input_m input_angle)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine2d.h:182](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine2d.h#L182) · [affine2d.h:190](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine2d.h#L190)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3010c38543d4eac7).

- [`math\linear\rotate2d_to`](../../docs/core_catalog/bindings/math.lm2#L19809)

  повернуть существующую матрицу 2D-преобразования вокруг оси Z на угол и сохранить результат в dest

  **Форма вызова [`glm_rotate2d_to`](../../docs/core_catalog/bindings/math.lm2#L19809):**

  ```lm2
  math\linear\cglm\rotate2d_to(input_m input_angle input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine2d.h:236](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine2d.h#L236) · [affine2d.h:246](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine2d.h#L246)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ca370cce394b41f2).

- [`math\linear\rotate_at`](../../docs/core_catalog/bindings/math.lm2#L21154)

  повернуть существующее преобразование вокруг заданной оси на угол в заданной точке поворота (центре вращения)

  **Форма вызова [`glm_rotate_at`](../../docs/core_catalog/bindings/math.lm2#L21154):**

  ```lm2
  math\linear\cglm\rotate_at(input_m input_pivot input_angle input_axis)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine-pre.h:242](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine-pre.h#L242) · [affine-pre.h:253](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine-pre.h#L253)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_260c78ee7f12c095).

- [`math\linear\rotate_atm`](../../docs/core_catalog/bindings/math.lm2#L21163)

  создает матрицу вращения NEW по углу и оси в заданной точке

  **Форма вызова [`glm_rotate_atm`](../../docs/core_catalog/bindings/math.lm2#L21163):**

  ```lm2
  math\linear\cglm\rotate_atm(input_m input_pivot input_angle input_axis)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine-pre.h:263](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine-pre.h#L263) · [affine-pre.h:278](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine-pre.h#L278)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_994e77361ae3db02).

- [`math\linear\rotate_make`](../../docs/core_catalog/bindings/math.lm2#L21689)

  создает матрицу вращения NEW по углу и оси

  **Форма вызова [`glm_rotate_make`](../../docs/core_catalog/bindings/math.lm2#L21689):**

  ```lm2
  math\linear\cglm\rotate_make(input_m input_angle input_axis)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine.h:117](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine.h#L117) · [affine.h:128](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine.h#L128)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b1ec7a8aa41339ef).

- [`math\linear\rotate_x`](../../docs/core_catalog/bindings/math.lm2#L21566)

  повернуть существующую матрицу преобразования вокруг оси X на угол и сохранить результат в dest

  **Форма вызова [`glm_rotate_x`](../../docs/core_catalog/bindings/math.lm2#L21566):**

  ```lm2
  math\linear\cglm\rotate_x(input_m input_angle input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine-pre.h:134](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine-pre.h#L134) · [affine-pre.h:144](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine-pre.h#L144)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8e8c1251aace1671).

- [`math\linear\rotate_y`](../../docs/core_catalog/bindings/math.lm2#L21574)

  повернуть существующую матрицу преобразования вокруг оси Y на угол и сохранить результат в dest

  **Форма вызова [`glm_rotate_y`](../../docs/core_catalog/bindings/math.lm2#L21574):**

  ```lm2
  math\linear\cglm\rotate_y(input_m input_angle input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine-pre.h:159](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine-pre.h#L159) · [affine-pre.h:169](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine-pre.h#L169)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_45dfe06757905527).

- [`math\linear\rotate_z`](../../docs/core_catalog/bindings/math.lm2#L21582)

  повернуть существующую матрицу преобразования вокруг оси Z на угол и сохранить результат в dest

  **Форма вызова [`glm_rotate_z`](../../docs/core_catalog/bindings/math.lm2#L21582):**

  ```lm2
  math\linear\cglm\rotate_z(input_m input_angle input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine-pre.h:184](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine-pre.h#L184) · [affine-pre.h:194](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine-pre.h#L194)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4b7f12150a81bf3d).

- [`math\linear\rotated`](../../docs/core_catalog/bindings/math.lm2#L21697)

  повернуть существующую матрицу преобразования вокруг заданной оси на угол

  **Форма вызова [`glm_rotated`](../../docs/core_catalog/bindings/math.lm2#L21697):**

  ```lm2
  math\linear\cglm\rotated(input_m input_angle input_axis)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine-post.h:190](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine-post.h#L190) · [affine-post.h:201](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine-post.h#L201)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_848fc83c8915ade9).

- [`math\linear\rotated2d`](../../docs/core_catalog/bindings/math.lm2#L19699)

  повернуть существующую матрицу преобразования на угол

  **Форма вызова [`glm_rotated2d`](../../docs/core_catalog/bindings/math.lm2#L19699):**

  ```lm2
  math\linear\cglm\rotated2d(input_m input_angle)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine2d-post.h:66](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine2d-post.h#L66) · [affine2d-post.h:76](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine2d-post.h#L76)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_604e23129874b13a).

- [`math\linear\rotated_at`](../../docs/core_catalog/bindings/math.lm2#L21172)

  повернуть существующее преобразование вокруг заданной оси на угол в заданной точке поворота (центре вращения)

  **Форма вызова [`glm_rotated_at`](../../docs/core_catalog/bindings/math.lm2#L21172):**

  ```lm2
  math\linear\cglm\rotated_at(input_m input_pivot input_angle input_axis)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine-post.h:207](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine-post.h#L207) · [affine-post.h:220](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine-post.h#L220)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c8cd8e0db8076921).

- [`math\linear\rotated_x`](../../docs/core_catalog/bindings/math.lm2#L21590)

  повернуть существующую матрицу преобразования вокруг оси X на угол и сохранить результат в dest

  **Форма вызова [`glm_rotated_x`](../../docs/core_catalog/bindings/math.lm2#L21590):**

  ```lm2
  math\linear\cglm\rotated_x(input_m input_angle input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine-post.h:109](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine-post.h#L109) · [affine-post.h:121](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine-post.h#L121)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ced4a3765ba1660c).

- [`math\linear\rotated_y`](../../docs/core_catalog/bindings/math.lm2#L21598)

  повернуть существующую матрицу преобразования вокруг оси Y на угол и сохранить результат в dest

  **Форма вызова [`glm_rotated_y`](../../docs/core_catalog/bindings/math.lm2#L21598):**

  ```lm2
  math\linear\cglm\rotated_y(input_m input_angle input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine-post.h:136](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine-post.h#L136) · [affine-post.h:148](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine-post.h#L148)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4c082ad52be71356).

- [`math\linear\rotated_z`](../../docs/core_catalog/bindings/math.lm2#L21606)

  повернуть существующую матрицу преобразования вокруг оси Z на угол и сохранить результат в dest

  **Форма вызова [`glm_rotated_z`](../../docs/core_catalog/bindings/math.lm2#L21606):**

  ```lm2
  math\linear\cglm\rotated_z(input_m input_angle input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine-post.h:163](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine-post.h#L163) · [affine-post.h:175](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine-post.h#L175)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e7c3f3854b4b6eec).

- [`math\linear\spin`](../../docs/core_catalog/bindings/math.lm2#L21705)

  повернуть существующую матрицу преобразования вокруг заданной оси на угол вокруг себя (не зависит от положения)

  **Форма вызова [`glm_spin`](../../docs/core_catalog/bindings/math.lm2#L21705):**

  ```lm2
  math\linear\cglm\spin(input_m input_angle input_axis)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine-pre.h:288](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine-pre.h#L288) · [affine-pre.h:298](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine-pre.h#L298)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f188d36ef0d6a7e4).

- [`math\linear\spinned`](../../docs/core_catalog/bindings/math.lm2#L21713)

  повернуть существующую матрицу преобразования вокруг заданной оси на угол вокруг себя (не зависит от положения)

  **Форма вызова [`glm_spinned`](../../docs/core_catalog/bindings/math.lm2#L21713):**

  ```lm2
  math\linear\cglm\spinned(input_m input_angle input_axis)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine-post.h:230](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine-post.h#L230) · [affine-post.h:241](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine-post.h#L241)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_79f97dce923f2325).

- [`math\linear\glmc_euler`](../../docs/core_catalog/bindings/math.lm2#L23649)

  **Форма вызова [`glmc_euler`](../../docs/core_catalog/bindings/math.lm2#L23649):**

  ```lm2
  math\linear\cglm\glmc_euler(input_angles input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [euler.h:22](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/euler.h#L22) · [euler.c:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/euler.c#L19)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_24490ebfaa3b79b8).

- [`math\linear\glmc_euler_angles`](../../docs/core_catalog/bindings/math.lm2#L20955)

  **Форма вызова [`glmc_euler_angles`](../../docs/core_catalog/bindings/math.lm2#L20955):**

  ```lm2
  math\linear\cglm\glmc_euler_angles(input_m input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [euler.h:18](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/euler.h#L18) · [euler.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/euler.c#L13)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7bb82a22e4078e6d).

- [`math\linear\glmc_euler_by_order`](../../docs/core_catalog/bindings/math.lm2#L23536)

  **Форма вызова [`glmc_euler_by_order`](../../docs/core_catalog/bindings/math.lm2#L23536):**

  ```lm2
  math\linear\cglm\glmc_euler_by_order(input_angles input_axis input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [euler.h:50](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/euler.h#L50) · [euler.c:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/euler.c#L61)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_13687b33e6dd1e01).

- [`math\linear\glmc_euler_xyz`](../../docs/core_catalog/bindings/math.lm2#L23655)

  **Форма вызова [`glmc_euler_xyz`](../../docs/core_catalog/bindings/math.lm2#L23655):**

  ```lm2
  math\linear\cglm\glmc_euler_xyz(input_angles input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [euler.h:26](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/euler.h#L26) · [euler.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/euler.c#L25)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3b94690fd3109323).

- [`math\linear\glmc_euler_xzy`](../../docs/core_catalog/bindings/math.lm2#L23661)

  **Форма вызова [`glmc_euler_xzy`](../../docs/core_catalog/bindings/math.lm2#L23661):**

  ```lm2
  math\linear\cglm\glmc_euler_xzy(input_angles input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [euler.h:38](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/euler.h#L38) · [euler.c:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/euler.c#L43)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7cf29b3cc93f5966).

- [`math\linear\glmc_euler_yxz`](../../docs/core_catalog/bindings/math.lm2#L23667)

  **Форма вызова [`glmc_euler_yxz`](../../docs/core_catalog/bindings/math.lm2#L23667):**

  ```lm2
  math\linear\cglm\glmc_euler_yxz(input_angles input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [euler.h:46](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/euler.h#L46) · [euler.c:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/euler.c#L55)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_089e817ecfbdadfd).

- [`math\linear\glmc_euler_yzx`](../../docs/core_catalog/bindings/math.lm2#L23673)

  **Форма вызова [`glmc_euler_yzx`](../../docs/core_catalog/bindings/math.lm2#L23673):**

  ```lm2
  math\linear\cglm\glmc_euler_yzx(input_angles input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [euler.h:42](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/euler.h#L42) · [euler.c:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/euler.c#L49)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7e5c23f59835ffd5).

- [`math\linear\glmc_euler_zxy`](../../docs/core_catalog/bindings/math.lm2#L23679)

  **Форма вызова [`glmc_euler_zxy`](../../docs/core_catalog/bindings/math.lm2#L23679):**

  ```lm2
  math\linear\cglm\glmc_euler_zxy(input_angles input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [euler.h:34](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/euler.h#L34) · [euler.c:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/euler.c#L37)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c9743ec23174a74f).

- [`math\linear\glmc_euler_zyx`](../../docs/core_catalog/bindings/math.lm2#L23685)

  **Форма вызова [`glmc_euler_zyx`](../../docs/core_catalog/bindings/math.lm2#L23685):**

  ```lm2
  math\linear\cglm\glmc_euler_zyx(input_angles input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [euler.h:30](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/euler.h#L30) · [euler.c:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/euler.c#L31)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_687f287b1d6a5af8).

- [`math\linear\glmc_rotate`](../../docs/core_catalog/bindings/math.lm2#L21645)

  **Форма вызова [`glmc_rotate`](../../docs/core_catalog/bindings/math.lm2#L21645):**

  ```lm2
  math\linear\cglm\glmc_rotate(input_m input_angle input_axis)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine.h:74](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/affine.h#L74) · [affine.c:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/affine.c#L97)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_504c959727116bc2).

- [`math\linear\glmc_rotate2d`](../../docs/core_catalog/bindings/math.lm2#L19672)

  **Форма вызова [`glmc_rotate2d`](../../docs/core_catalog/bindings/math.lm2#L19672):**

  ```lm2
  math\linear\cglm\glmc_rotate2d(input_m input_angle)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine2d.h:58](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/affine2d.h#L58) · [affine2d.c:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/affine2d.c#L73)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b7fde0eb18d3f0bd).

- [`math\linear\glmc_rotate2d_make`](../../docs/core_catalog/bindings/math.lm2#L19678)

  **Форма вызова [`glmc_rotate2d_make`](../../docs/core_catalog/bindings/math.lm2#L19678):**

  ```lm2
  math\linear\cglm\glmc_rotate2d_make(input_m input_angle)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine2d.h:54](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/affine2d.h#L54) · [affine2d.c:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/affine2d.c#L67)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9c8bcac42bcc748a).

- [`math\linear\glmc_rotate2d_to`](../../docs/core_catalog/bindings/math.lm2#L19801)

  **Форма вызова [`glmc_rotate2d_to`](../../docs/core_catalog/bindings/math.lm2#L19801):**

  ```lm2
  math\linear\cglm\glmc_rotate2d_to(input_m input_angle input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine2d.h:62](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/affine2d.h#L62) · [affine2d.c:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/affine2d.c#L79)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d229b74c5f2ac8a3).

- [`math\linear\glmc_rotate_at`](../../docs/core_catalog/bindings/math.lm2#L21129)

  **Форма вызова [`glmc_rotate_at`](../../docs/core_catalog/bindings/math.lm2#L21129):**

  ```lm2
  math\linear\cglm\glmc_rotate_at(input_m input_pivot input_angle input_axis)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine.h:78](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/affine.h#L78) · [affine.c:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/affine.c#L103)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_808010da50ff98e3).

- [`math\linear\glmc_rotate_atm`](../../docs/core_catalog/bindings/math.lm2#L21137)

  **Форма вызова [`glmc_rotate_atm`](../../docs/core_catalog/bindings/math.lm2#L21137):**

  ```lm2
  math\linear\cglm\glmc_rotate_atm(input_m input_pivot input_angle input_axis)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine.h:82](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/affine.h#L82) · [affine.c:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/affine.c#L109)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6e9a2e88d2151de5).

- [`math\linear\glmc_rotate_make`](../../docs/core_catalog/bindings/math.lm2#L21652)

  **Форма вызова [`glmc_rotate_make`](../../docs/core_catalog/bindings/math.lm2#L21652):**

  ```lm2
  math\linear\cglm\glmc_rotate_make(input_m input_angle input_axis)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine.h:70](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/affine.h#L70) · [affine.c:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/affine.c#L91)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1963a26a41ea9ba4).

- [`math\linear\glmc_rotate_x`](../../docs/core_catalog/bindings/math.lm2#L21618)

  **Форма вызова [`glmc_rotate_x`](../../docs/core_catalog/bindings/math.lm2#L21618):**

  ```lm2
  math\linear\cglm\glmc_rotate_x(input_m input_rad input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine.h:58](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/affine.h#L58) · [affine.c:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/affine.c#L73)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f3e1eb07abd48f16).

- [`math\linear\glmc_rotate_y`](../../docs/core_catalog/bindings/math.lm2#L21625)

  **Форма вызова [`glmc_rotate_y`](../../docs/core_catalog/bindings/math.lm2#L21625):**

  ```lm2
  math\linear\cglm\glmc_rotate_y(input_m input_rad input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine.h:62](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/affine.h#L62) · [affine.c:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/affine.c#L79)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0c57e5bc4feafa26).

- [`math\linear\glmc_rotate_z`](../../docs/core_catalog/bindings/math.lm2#L21632)

  **Форма вызова [`glmc_rotate_z`](../../docs/core_catalog/bindings/math.lm2#L21632):**

  ```lm2
  math\linear\cglm\glmc_rotate_z(input_m input_rad input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine.h:66](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/affine.h#L66) · [affine.c:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/affine.c#L85)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_448f311b0c170f38).

- [`math\linear\glmc_rotated`](../../docs/core_catalog/bindings/math.lm2#L21659)

  **Форма вызова [`glmc_rotated`](../../docs/core_catalog/bindings/math.lm2#L21659):**

  ```lm2
  math\linear\cglm\glmc_rotated(input_m input_angle input_axis)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine.h:140](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/affine.h#L140) · [affine.c:187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/affine.c#L187)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2d7ee7b4be4a50c5).

- [`math\linear\glmc_rotated_at`](../../docs/core_catalog/bindings/math.lm2#L21145)

  **Форма вызова [`glmc_rotated_at`](../../docs/core_catalog/bindings/math.lm2#L21145):**

  ```lm2
  math\linear\cglm\glmc_rotated_at(input_m input_pivot input_angle input_axis)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine.h:144](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/affine.h#L144) · [affine.c:193](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/affine.c#L193)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2c7bc5e0d695c0cb).

- [`math\linear\glmc_rotated_x`](../../docs/core_catalog/bindings/math.lm2#L21544)

  **Форма вызова [`glmc_rotated_x`](../../docs/core_catalog/bindings/math.lm2#L21544):**

  ```lm2
  math\linear\cglm\glmc_rotated_x(input_m input_angle input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine.h:128](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/affine.h#L128) · [affine.c:169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/affine.c#L169)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e7f55c5a33a8f718).

- [`math\linear\glmc_rotated_y`](../../docs/core_catalog/bindings/math.lm2#L21551)

  **Форма вызова [`glmc_rotated_y`](../../docs/core_catalog/bindings/math.lm2#L21551):**

  ```lm2
  math\linear\cglm\glmc_rotated_y(input_m input_angle input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine.h:132](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/affine.h#L132) · [affine.c:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/affine.c#L175)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1131a1cd357db59a).

- [`math\linear\glmc_rotated_z`](../../docs/core_catalog/bindings/math.lm2#L21558)

  **Форма вызова [`glmc_rotated_z`](../../docs/core_catalog/bindings/math.lm2#L21558):**

  ```lm2
  math\linear\cglm\glmc_rotated_z(input_m input_angle input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine.h:136](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/affine.h#L136) · [affine.c:181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/affine.c#L181)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_faa3770f45edd9cc).

- [`math\linear\glmc_spin`](../../docs/core_catalog/bindings/math.lm2#L21666)

  **Форма вызова [`glmc_spin`](../../docs/core_catalog/bindings/math.lm2#L21666):**

  ```lm2
  math\linear\cglm\glmc_spin(input_m input_angle input_axis)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine.h:86](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/affine.h#L86) · [affine.c:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/affine.c#L115)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_53088fc0066ffbd7).

- [`math\linear\glmc_spinned`](../../docs/core_catalog/bindings/math.lm2#L21673)

  **Форма вызова [`glmc_spinned`](../../docs/core_catalog/bindings/math.lm2#L21673):**

  ```lm2
  math\linear\cglm\glmc_spinned(input_m input_angle input_axis)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine.h:148](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/affine.h#L148) · [affine.c:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/affine.c#L199)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_00ba0b6d639fe725).

- [`math\linear\glms_euler_angles`](../../docs/core_catalog/bindings/math.lm2#L11164)

  извлечь углы Эйлера (в радианах), используя порядок xyz

  **Результат:** вектор углов [x, y, z]

  **Форма вызова [`glms_euler_angles`](../../docs/core_catalog/bindings/math.lm2#L11164):**

  ```lm2
  math\linear\cglm\glms_euler_angles(input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [euler.h:44](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/euler.h#L44) · [euler.h:52](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/euler.h#L52)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_03bd77ff589b850d).

- [`math\linear\glms_euler_by_order`](../../docs/core_catalog/bindings/math.lm2#L24983)

  построить матрицу вращения по углам Эйлера

  **Результат:** матрица вращения

  **Форма вызова [`glms_euler_by_order`](../../docs/core_catalog/bindings/math.lm2#L24983):**

  ```lm2
  math\linear\cglm\glms_euler_by_order(input_angles input_ord)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [euler.h:143](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/euler.h#L143) · [euler.h:152](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/euler.h#L152)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f1e22124add70ee9).

- [`math\linear\glms_euler_xyz`](../../docs/core_catalog/bindings/math.lm2#L13582)

  построить матрицу вращения по углам Эйлера

  **Результат:** матрица вращения

  **Форма вызова [`glms_euler_xyz`](../../docs/core_catalog/bindings/math.lm2#L13582):**

  ```lm2
  math\linear\cglm\glms_euler_xyz(input_angles)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [euler.h:58](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/euler.h#L58) · [euler.h:66](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/euler.h#L66)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8aa101906f5ff035).

- [`math\linear\glms_euler_xzy`](../../docs/core_catalog/bindings/math.lm2#L13589)

  построить матрицу вращения по углам Эйлера

  **Результат:** матрица вращения

  **Форма вызова [`glms_euler_xzy`](../../docs/core_catalog/bindings/math.lm2#L13589):**

  ```lm2
  math\linear\cglm\glms_euler_xzy(input_angles)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [euler.h:72](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/euler.h#L72) · [euler.h:80](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/euler.h#L80)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_487f4d552ff46034).

- [`math\linear\glms_euler_yxz`](../../docs/core_catalog/bindings/math.lm2#L13596)

  построить матрицу вращения по углам Эйлера

  **Результат:** матрица вращения

  **Форма вызова [`glms_euler_yxz`](../../docs/core_catalog/bindings/math.lm2#L13596):**

  ```lm2
  math\linear\cglm\glms_euler_yxz(input_angles)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [euler.h:87](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/euler.h#L87) · [euler.h:95](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/euler.h#L95)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_404231bc66f827bc).

- [`math\linear\glms_euler_yzx`](../../docs/core_catalog/bindings/math.lm2#L13603)

  построить матрицу вращения по углам Эйлера

  **Результат:** матрица вращения

  **Форма вызова [`glms_euler_yzx`](../../docs/core_catalog/bindings/math.lm2#L13603):**

  ```lm2
  math\linear\cglm\glms_euler_yzx(input_angles)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [euler.h:101](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/euler.h#L101) · [euler.h:109](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/euler.h#L109)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2f5e3d9d504a6c62).

- [`math\linear\glms_euler_zxy`](../../docs/core_catalog/bindings/math.lm2#L13610)

  построить матрицу вращения по углам Эйлера

  **Результат:** матрица вращения

  **Форма вызова [`glms_euler_zxy`](../../docs/core_catalog/bindings/math.lm2#L13610):**

  ```lm2
  math\linear\cglm\glms_euler_zxy(input_angles)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [euler.h:115](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/euler.h#L115) · [euler.h:123](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/euler.h#L123)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1d25f7221f4843e6).

- [`math\linear\glms_euler_zyx`](../../docs/core_catalog/bindings/math.lm2#L13617)

  построить матрицу вращения по углам Эйлера

  **Результат:** матрица вращения

  **Форма вызова [`glms_euler_zyx`](../../docs/core_catalog/bindings/math.lm2#L13617):**

  ```lm2
  math\linear\cglm\glms_euler_zyx(input_angles)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [euler.h:129](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/euler.h#L129) · [euler.h:137](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/euler.h#L137)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4dca3d499e2d8e29).

- [`math\linear\glms_rotate`](../../docs/core_catalog/bindings/math.lm2#L22670)

  повернуть существующую матрицу преобразования вокруг заданной оси на угол

  **Результат:** аффинное преобразование

  **Форма вызова [`glms_rotate`](../../docs/core_catalog/bindings/math.lm2#L22670):**

  ```lm2
  math\linear\cglm\glms_rotate(input_m input_angle input_axis)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine-pre.h:137](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine-pre.h#L137) · [affine-pre.h:147](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine-pre.h#L147)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_79c1de3a9c9c3825).

- [`math\linear\glms_rotate2d`](../../docs/core_catalog/bindings/math.lm2#L19927)

  повернуть существующую матрицу 2D-преобразования вокруг заданной оси на угол

  **Результат:** аффинное преобразование

  **Форма вызова [`glms_rotate2d`](../../docs/core_catalog/bindings/math.lm2#L19927):**

  ```lm2
  math\linear\cglm\glms_rotate2d(input_m input_angle)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine2d.h:149](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine2d.h#L149) · [affine2d.h:158](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine2d.h#L158)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1761efb7885599e9).

- [`math\linear\glms_rotate2d_make`](../../docs/core_catalog/bindings/math.lm2#L15759)

  создает NEW 2d матрицу вращения по углу и оси

  **Результат:** аффинное преобразование

  **Форма вызова [`glms_rotate2d_make`](../../docs/core_catalog/bindings/math.lm2#L15759):**

  ```lm2
  math\linear\cglm\glms_rotate2d_make(input_angle)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine2d.h:133](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine2d.h#L133) · [affine2d.h:143](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine2d.h#L143)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3acabfab1c23df1f).

- [`math\linear\glms_rotate2d_to`](../../docs/core_catalog/bindings/math.lm2#L19935)

  повернуть существующую матрицу 2D-преобразования вокруг заданной оси на угол

  **Результат:** аффинное преобразование

  **Форма вызова [`glms_rotate2d_to`](../../docs/core_catalog/bindings/math.lm2#L19935):**

  ```lm2
  math\linear\cglm\glms_rotate2d_to(input_m input_angle)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine2d.h:163](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine2d.h#L163) · [affine2d.h:172](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine2d.h#L172)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0d3c88112b76ab2d).

- [`math\linear\glms_rotate_at`](../../docs/core_catalog/bindings/math.lm2#L22326)

  повернуть существующее преобразование вокруг заданной оси на угол в заданной точке поворота (центре вращения)

  **Результат:** аффинное преобразование

  **Форма вызова [`glms_rotate_at`](../../docs/core_catalog/bindings/math.lm2#L22326):**

  ```lm2
  math\linear\cglm\glms_rotate_at(input_m input_pivot input_angle input_axis)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine-pre.h:152](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine-pre.h#L152) · [affine-pre.h:164](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine-pre.h#L164)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6d1bf53f7ceb2572).

- [`math\linear\glms_rotate_atm`](../../docs/core_catalog/bindings/math.lm2#L25366)

  создает матрицу вращения NEW по углу и оси в заданной точке

  **Результат:** аффинное преобразование

  **Форма вызова [`glms_rotate_atm`](../../docs/core_catalog/bindings/math.lm2#L25366):**

  ```lm2
  math\linear\cglm\glms_rotate_atm(input_pivot input_angle input_axis)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine.h:120](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine.h#L120) · [affine.h:135](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine.h#L135)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8d03a608364ab0b2).

- [`math\linear\glms_rotate_make`](../../docs/core_catalog/bindings/math.lm2#L26907)

  создает матрицу вращения NEW по углу и оси

  **Результат:** аффинное преобразование

  **Форма вызова [`glms_rotate_make`](../../docs/core_catalog/bindings/math.lm2#L26907):**

  ```lm2
  math\linear\cglm\glms_rotate_make(input_angle input_axis)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine.h:103](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine.h#L103) · [affine.h:114](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine.h#L114)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_abc30726c7edb673).

- [`math\linear\glms_rotate_x`](../../docs/core_catalog/bindings/math.lm2#L22388)

  повернуть существующую матрицу преобразования вокруг оси X на угол и сохранить результат в dest

  **Результат:** повернутая матрица

  **Форма вызова [`glms_rotate_x`](../../docs/core_catalog/bindings/math.lm2#L22388):**

  ```lm2
  math\linear\cglm\glms_rotate_x(input_m input_angle)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine-pre.h:89](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine-pre.h#L89) · [affine-pre.h:99](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine-pre.h#L99)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_640cac6493bc0d69).

- [`math\linear\glms_rotate_y`](../../docs/core_catalog/bindings/math.lm2#L22396)

  повернуть существующую матрицу преобразования вокруг оси Y на угол и сохранить результат в dest

  **Результат:** повернутая матрица

  **Форма вызова [`glms_rotate_y`](../../docs/core_catalog/bindings/math.lm2#L22396):**

  ```lm2
  math\linear\cglm\glms_rotate_y(input_m input_angle)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine-pre.h:105](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine-pre.h#L105) · [affine-pre.h:115](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine-pre.h#L115)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4ad2dadf2660013d).

- [`math\linear\glms_rotate_z`](../../docs/core_catalog/bindings/math.lm2#L22404)

  повернуть существующую матрицу преобразования вокруг оси Z на угол и сохранить результат в dest

  **Результат:** повернутая матрица

  **Форма вызова [`glms_rotate_z`](../../docs/core_catalog/bindings/math.lm2#L22404):**

  ```lm2
  math\linear\cglm\glms_rotate_z(input_m input_angle)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine-pre.h:121](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine-pre.h#L121) · [affine-pre.h:131](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine-pre.h#L131)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7dce83d7b211f764).

- [`math\linear\glms_rotated`](../../docs/core_catalog/bindings/math.lm2#L22679)

  повернуть существующую матрицу преобразования вокруг заданной оси на угол

  **Результат:** аффинное преобразование

  **Форма вызова [`glms_rotated`](../../docs/core_catalog/bindings/math.lm2#L22679):**

  ```lm2
  math\linear\cglm\glms_rotated(input_m input_angle input_axis)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine-post.h:137](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine-post.h#L137) · [affine-post.h:147](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine-post.h#L147)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5f4738b9e1ffee8c).

- [`math\linear\glms_rotated_at`](../../docs/core_catalog/bindings/math.lm2#L22336)

  повернуть существующее преобразование вокруг заданной оси на угол в заданной точке поворота (центре вращения)

  **Результат:** аффинное преобразование

  **Форма вызова [`glms_rotated_at`](../../docs/core_catalog/bindings/math.lm2#L22336):**

  ```lm2
  math\linear\cglm\glms_rotated_at(input_m input_pivot input_angle input_axis)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine-post.h:152](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine-post.h#L152) · [affine-post.h:164](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine-post.h#L164)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f78dacd289a42016).

- [`math\linear\glms_rotated_x`](../../docs/core_catalog/bindings/math.lm2#L22412)

  повернуть существующую матрицу преобразования вокруг оси X на угол и сохранить результат в dest

  **Результат:** повернутая матрица

  **Форма вызова [`glms_rotated_x`](../../docs/core_catalog/bindings/math.lm2#L22412):**

  ```lm2
  math\linear\cglm\glms_rotated_x(input_m input_angle)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine-post.h:89](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine-post.h#L89) · [affine-post.h:99](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine-post.h#L99)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_95cb96c9ffc1b0a5).

- [`math\linear\glms_rotated_y`](../../docs/core_catalog/bindings/math.lm2#L22420)

  повернуть существующую матрицу преобразования вокруг оси Y на угол и сохранить результат в dest

  **Результат:** повернутая матрица

  **Форма вызова [`glms_rotated_y`](../../docs/core_catalog/bindings/math.lm2#L22420):**

  ```lm2
  math\linear\cglm\glms_rotated_y(input_m input_angle)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine-post.h:105](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine-post.h#L105) · [affine-post.h:115](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine-post.h#L115)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_fccbb0076ad6baf4).

- [`math\linear\glms_rotated_z`](../../docs/core_catalog/bindings/math.lm2#L22428)

  повернуть существующую матрицу преобразования вокруг оси Z на угол и сохранить результат в dest

  **Результат:** повернутая матрица

  **Форма вызова [`glms_rotated_z`](../../docs/core_catalog/bindings/math.lm2#L22428):**

  ```lm2
  math\linear\cglm\glms_rotated_z(input_m input_angle)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine-post.h:121](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine-post.h#L121) · [affine-post.h:131](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine-post.h#L131)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7e3d114dbc78b828).

- [`math\linear\glms_spin`](../../docs/core_catalog/bindings/math.lm2#L22688)

  повернуть существующую матрицу преобразования вокруг заданной оси на угол вокруг себя (не зависит от положения)

  **Результат:** аффинное преобразование

  **Форма вызова [`glms_spin`](../../docs/core_catalog/bindings/math.lm2#L22688):**

  ```lm2
  math\linear\cglm\glms_spin(input_m input_angle input_axis)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine-pre.h:169](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine-pre.h#L169) · [affine-pre.h:179](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine-pre.h#L179)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_26a958d89488bff9).

- [`math\linear\glms_spinned`](../../docs/core_catalog/bindings/math.lm2#L22697)

  повернуть существующую матрицу преобразования вокруг заданной оси на угол вокруг себя (не зависит от положения)

  **Результат:** аффинное преобразование

  **Форма вызова [`glms_spinned`](../../docs/core_catalog/bindings/math.lm2#L22697):**

  ```lm2
  math\linear\cglm\glms_spinned(input_m input_angle input_axis)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine-post.h:169](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine-post.h#L169) · [affine-post.h:179](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine-post.h#L179)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0071dd236521fa80).

<a id="family-composition"></a>
### Составление и обращение преобразований

| Аргументы | Назначение и использование |
| --- | --- |
| `m1`, `m2` | Матрицы преобразований 4 × 4, перемножаемые в порядке `m1 × m2`. |
| `dest` | Матрица результата; `glms_*` возвращает структуру значением. |
| `mat`, `m` | Матрица для обращения на месте. Быстрые формы для жёсткого преобразования рассчитаны на поворот и перенос. |

- [`math\linear\inv_tr`](../../docs/core_catalog/bindings/math.lm2#L10960)

  обратное ортонормированное вращение + матрица перевода (ridig-body)

  **Пример из документации:**

  ```c
  X = | R  T |   X' = | R' -R'T |
      | 0  1 |        | 0     1 |
  ```

  Пример из документации закреплённой версии исходников; здесь не запускался.

  **Форма вызова [`glm_inv_tr`](../../docs/core_catalog/bindings/math.lm2#L10960):**

  ```lm2
  math\linear\cglm\inv_tr(input_mat)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine-mat.h:155](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine-mat.h#L155) · [affine-mat.h:167](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine-mat.h#L167)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_19e57f9925f5bc06).

- [`math\linear\mul`](../../docs/core_catalog/bindings/math.lm2#L10761)

  это похоже на glm_mat4_mul, но специализировано для аффинного преобразования.

  **Форма вызова [`glm_mul`](../../docs/core_catalog/bindings/math.lm2#L10761):**

  ```lm2
  math\linear\cglm\mul(input_m1 input_m2 input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine-mat.h:38](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine-mat.h#L38) · [affine-mat.h:56](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine-mat.h#L56)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_abb128b2e2eccbd4).

- [`math\linear\mul_rot`](../../docs/core_catalog/bindings/math.lm2#L10769)

  это похоже на glm_mat4_mul, но специализировано для аффинного преобразования.

  **Форма вызова [`glm_mul_rot`](../../docs/core_catalog/bindings/math.lm2#L10769):**

  ```lm2
  math\linear\cglm\mul_rot(input_m1 input_m2 input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine-mat.h:98](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine-mat.h#L98) · [affine-mat.h:116](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine-mat.h#L116)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8b22350a52c100b7).

- [`math\linear\glmc_inv_tr`](../../docs/core_catalog/bindings/math.lm2#L10944)

  **Форма вызова [`glmc_inv_tr`](../../docs/core_catalog/bindings/math.lm2#L10944):**

  ```lm2
  math\linear\cglm\glmc_inv_tr(input_mat)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine.h:162](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/affine.h#L162) · [affine.c:223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/affine.c#L223)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a0b5fd4429197724).

- [`math\linear\glmc_mul`](../../docs/core_catalog/bindings/math.lm2#L10738)

  аффинный мат

  **Форма вызова [`glmc_mul`](../../docs/core_catalog/bindings/math.lm2#L10738):**

  ```lm2
  math\linear\cglm\glmc_mul(input_m1 input_m2 input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine.h:150](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/affine.h#L150) · [affine.h:154](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/affine.h#L154)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_467db865ea87fa70).

- [`math\linear\glmc_mul_rot`](../../docs/core_catalog/bindings/math.lm2#L10745)

  **Форма вызова [`glmc_mul_rot`](../../docs/core_catalog/bindings/math.lm2#L10745):**

  ```lm2
  math\linear\cglm\glmc_mul_rot(input_m1 input_m2 input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine.h:158](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/affine.h#L158) · [affine.c:217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/affine.c#L217)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d60c1167076b0276).

- [`math\linear\glms_inv_tr`](../../docs/core_catalog/bindings/math.lm2#L11103)

  обратное ортонормированное вращение + матрица перевода (ridig-body)

  **Результат:** матрица назначения

  **Пример из документации:**

  ```c
  X = | R  T |   X' = | R' -R'T |
      | 0  1 |        | 0     1 |
  ```

  Пример из документации закреплённой версии исходников; здесь не запускался.

  **Форма вызова [`glms_inv_tr`](../../docs/core_catalog/bindings/math.lm2#L11103):**

  ```lm2
  math\linear\cglm\glms_inv_tr(input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine-mat.h:73](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine-mat.h#L73) · [affine-mat.h:86](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine-mat.h#L86)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4d67d01b3093a633).

- [`math\linear\glms_mul`](../../docs/core_catalog/bindings/math.lm2#L11127)

  это похоже на glms_mat4_mul, но специализировано для аффинного преобразования.

  **Результат:** матрица назначения

  **Форма вызова [`glms_mul`](../../docs/core_catalog/bindings/math.lm2#L11127):**

  ```lm2
  math\linear\cglm\glms_mul(input_m1 input_m2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine-mat.h:25](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine-mat.h#L25) · [affine-mat.h:43](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine-mat.h#L43)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b3d8c2fae79ca6db).

- [`math\linear\glms_mul_rot`](../../docs/core_catalog/bindings/math.lm2#L11135)

  это похоже на glm_mat4_mul, но специализировано для аффинного преобразования.

  **Результат:** матрица назначения

  **Форма вызова [`glms_mul_rot`](../../docs/core_catalog/bindings/math.lm2#L11135):**

  ```lm2
  math\linear\cglm\glms_mul_rot(input_m1 input_m2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine-mat.h:49](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine-mat.h#L49) · [affine-mat.h:67](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine-mat.h#L67)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9694c76070b73a7d).

<a id="family-scaling"></a>
### Масштаб

| Аргументы | Назначение и использование |
| --- | --- |
| `m` | Матрица преобразования; `scale` меняет её на месте, `scale_make` строит матрицу масштаба. |
| `v`, `s` | `v` задаёт масштаб по осям (два или три компонента), `s` — одинаковый масштаб по всем осям. |
| `dest` | Отдельная матрица результата в формах `_to`; `glms_*` возвращает матрицу значением. |

- [`math\linear\scale`](../../docs/core_catalog/bindings/math.lm2#L21014)

  масштабирует существующую матрицу преобразования по вектору v и сохраняет результат в той же матрице

  **Форма вызова [`glm_scale`](../../docs/core_catalog/bindings/math.lm2#L21014):**

  ```lm2
  math\linear\cglm\scale(input_m input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine.h:90](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine.h#L90) · [affine.h:99](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine.h#L99)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_53c148b2166e98da).

- [`math\linear\scale2d`](../../docs/core_catalog/bindings/math.lm2#L19536)

  масштабирует существующую матрицу двумерного преобразования по вектору v и сохраняет результат в той же матрице

  **Форма вызова [`glm_scale2d`](../../docs/core_catalog/bindings/math.lm2#L19536):**

  ```lm2
  math\linear\cglm\scale2d(input_m input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine2d.h:144](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine2d.h#L144) · [affine2d.h:153](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine2d.h#L153)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_af764a2fede23380).

- [`math\linear\scale2d_make`](../../docs/core_catalog/bindings/math.lm2#L19543)

  создает матрицу двумерного масштаба NEW по вектору v

  **Форма вызова [`glm_scale2d_make`](../../docs/core_catalog/bindings/math.lm2#L19543):**

  ```lm2
  math\linear\cglm\scale2d_make(input_m input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine2d.h:130](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine2d.h#L130) · [affine2d.h:138](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine2d.h#L138)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f612b2ae40f1dfd9).

- [`math\linear\scale2d_to`](../../docs/core_catalog/bindings/math.lm2#L19599)

  масштабировать существующую матрицу 2D-преобразования с помощью вектора v и сохранять результат в dest

  **Форма вызова [`glm_scale2d_to`](../../docs/core_catalog/bindings/math.lm2#L19599):**

  ```lm2
  math\linear\cglm\scale2d_to(input_m input_v input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine2d.h:106](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine2d.h#L106) · [affine2d.h:116](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine2d.h#L116)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_644c881e932eb184).

- [`math\linear\scale2d_uni`](../../docs/core_catalog/bindings/math.lm2#L19745)

  применяет единый масштаб к существующей матрице двумерного преобразования v = [s, s] и сохраняет результат в той же матрице

  **Форма вызова [`glm_scale2d_uni`](../../docs/core_catalog/bindings/math.lm2#L19745):**

  ```lm2
  math\linear\cglm\scale2d_uni(input_m input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine2d.h:163](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine2d.h#L163) · [affine2d.h:172](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine2d.h#L172)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9a02c47a1c0722a2).

- [`math\linear\scale_make`](../../docs/core_catalog/bindings/math.lm2#L21021)

  создает матрицу масштаба NEW по вектору v

  **Форма вызова [`glm_scale_make`](../../docs/core_catalog/bindings/math.lm2#L21021):**

  ```lm2
  math\linear\cglm\scale_make(input_m input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine.h:75](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine.h#L75) · [affine.h:83](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine.h#L83)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1806d00676d6abb3).

- [`math\linear\scale_to`](../../docs/core_catalog/bindings/math.lm2#L21077)

  масштабировать существующую матрицу преобразования вектором v и сохранять результат в dest

  **Форма вызова [`glm_scale_to`](../../docs/core_catalog/bindings/math.lm2#L21077):**

  ```lm2
  math\linear\cglm\scale_to(input_m input_v input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine.h:57](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine.h#L57) · [affine.h:67](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine.h#L67)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_aa01f282a4e5bb3d).

- [`math\linear\scale_uni`](../../docs/core_catalog/bindings/math.lm2#L21386)

  применяет единый масштаб к существующей матрице преобразования v = [s, s, s] и сохраняет результат в той же матрице

  **Форма вызова [`glm_scale_uni`](../../docs/core_catalog/bindings/math.lm2#L21386):**

  ```lm2
  math\linear\cglm\scale_uni(input_m input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine.h:103](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine.h#L103) · [affine.h:112](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine.h#L112)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d9e31e8b46e60768).

- [`math\linear\scaled2d`](../../docs/core_catalog/bindings/math.lm2#L19550)

  масштабировать существующую матрицу двумерного преобразования с помощью вектора v

  **Форма вызова [`glm_scaled2d`](../../docs/core_catalog/bindings/math.lm2#L19550):**

  ```lm2
  math\linear\cglm\scaled2d(input_m input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine2d-post.h:92](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine2d-post.h#L92) · [affine2d-post.h:102](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine2d-post.h#L102)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_61f65cd24444f256).

- [`math\linear\scaled2d_uni`](../../docs/core_catalog/bindings/math.lm2#L19752)

  применяет единый масштаб к существующей матрице двумерного преобразования v = [s, s]

  **Форма вызова [`glm_scaled2d_uni`](../../docs/core_catalog/bindings/math.lm2#L19752):**

  ```lm2
  math\linear\cglm\scaled2d_uni(input_m input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine2d-post.h:112](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine2d-post.h#L112) · [affine2d-post.h:122](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine2d-post.h#L122)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e36ea5fbefbd1031).

- [`math\linear\uniscaled`](../../docs/core_catalog/bindings/math.lm2#L10797)

  возвращает true, если матрица имеет равномерный масштаб. Это полезно для создания нормальной матрицы.

  **Результат:** boolean значение

  **Форма вызова [`glm_uniscaled`](../../docs/core_catalog/bindings/math.lm2#L10797):**

  ```lm2
  math\linear\cglm\uniscaled(input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine.h:164](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine.h#L164) · [affine.h:174](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine.h#L174)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7929aedc1cfbbc4a).

- [`math\linear\glmc_scale`](../../docs/core_catalog/bindings/math.lm2#L20982)

  **Форма вызова [`glmc_scale`](../../docs/core_catalog/bindings/math.lm2#L20982):**

  ```lm2
  math\linear\cglm\glmc_scale(input_m input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine.h:50](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/affine.h#L50) · [affine.c:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/affine.c#L61)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a432ef5d8e387e80).

- [`math\linear\glmc_scale2d`](../../docs/core_catalog/bindings/math.lm2#L19511)

  **Форма вызова [`glmc_scale2d`](../../docs/core_catalog/bindings/math.lm2#L19511):**

  ```lm2
  math\linear\cglm\glmc_scale2d(input_m input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine2d.h:46](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/affine2d.h#L46) · [affine2d.c:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/affine2d.c#L55)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_81f8ab0a30082520).

- [`math\linear\glmc_scale2d_make`](../../docs/core_catalog/bindings/math.lm2#L19517)

  **Форма вызова [`glmc_scale2d_make`](../../docs/core_catalog/bindings/math.lm2#L19517):**

  ```lm2
  math\linear\cglm\glmc_scale2d_make(input_m input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine2d.h:42](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/affine2d.h#L42) · [affine2d.c:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/affine2d.c#L49)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2c9ed47d4995d312).

- [`math\linear\glmc_scale2d_to`](../../docs/core_catalog/bindings/math.lm2#L19584)

  **Форма вызова [`glmc_scale2d_to`](../../docs/core_catalog/bindings/math.lm2#L19584):**

  ```lm2
  math\linear\cglm\glmc_scale2d_to(input_m input_v input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine2d.h:38](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/affine2d.h#L38) · [affine2d.c:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/affine2d.c#L43)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0ebec7ec98570fd7).

- [`math\linear\glmc_scale2d_uni`](../../docs/core_catalog/bindings/math.lm2#L19731)

  **Форма вызова [`glmc_scale2d_uni`](../../docs/core_catalog/bindings/math.lm2#L19731):**

  ```lm2
  math\linear\cglm\glmc_scale2d_uni(input_m input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine2d.h:50](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/affine2d.h#L50) · [affine2d.c:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/affine2d.c#L61)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0236246fc67a950c).

- [`math\linear\glmc_scale_make`](../../docs/core_catalog/bindings/math.lm2#L20988)

  **Форма вызова [`glmc_scale_make`](../../docs/core_catalog/bindings/math.lm2#L20988):**

  ```lm2
  math\linear\cglm\glmc_scale_make(input_m input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine.h:42](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/affine.h#L42) · [affine.c:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/affine.c#L49)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_24ef697dae90c37c).

- [`math\linear\glmc_scale_to`](../../docs/core_catalog/bindings/math.lm2#L21055)

  **Форма вызова [`glmc_scale_to`](../../docs/core_catalog/bindings/math.lm2#L21055):**

  ```lm2
  math\linear\cglm\glmc_scale_to(input_m input_v input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine.h:46](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/affine.h#L46) · [affine.c:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/affine.c#L55)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_fe216667d0ac2873).

- [`math\linear\glmc_scale_uni`](../../docs/core_catalog/bindings/math.lm2#L21365)

  **Форма вызова [`glmc_scale_uni`](../../docs/core_catalog/bindings/math.lm2#L21365):**

  ```lm2
  math\linear\cglm\glmc_scale_uni(input_m input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine.h:54](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/affine.h#L54) · [affine.c:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/affine.c#L67)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a472e6c47cfed6bd).

- [`math\linear\glmc_uniscaled`](../../docs/core_catalog/bindings/math.lm2#L10806)

  **Форма вызова [`glmc_uniscaled`](../../docs/core_catalog/bindings/math.lm2#L10806):**

  ```lm2
  math\linear\cglm\glmc_uniscaled(input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine.h:94](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/affine.h#L94) · [affine.c:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/affine.c#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_195f22cde9da583d).

- [`math\linear\glms_scale`](../../docs/core_catalog/bindings/math.lm2#L22267)

  масштабирует существующую матрицу преобразования по вектору v и сохраняет результат в той же матрице

  **Результат:** аффинное преобразование

  **Форма вызова [`glms_scale`](../../docs/core_catalog/bindings/math.lm2#L22267):**

  ```lm2
  math\linear\cglm\glms_scale(input_m input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine.h:72](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine.h#L72) · [affine.h:82](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine.h#L82)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_fed5eb83a6784dbf).

- [`math\linear\glms_scale2d`](../../docs/core_catalog/bindings/math.lm2#L19887)

  масштабирует существующую матрицу двумерного преобразования по вектору v и сохраняет результат в той же матрице

  **Результат:** аффинное преобразование

  **Форма вызова [`glms_scale2d`](../../docs/core_catalog/bindings/math.lm2#L19887):**

  ```lm2
  math\linear\cglm\glms_scale2d(input_m input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine2d.h:102](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine2d.h#L102) · [affine2d.h:112](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine2d.h#L112)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_82d880d21bb4516a).

- [`math\linear\glms_scale2d_make`](../../docs/core_catalog/bindings/math.lm2#L12415)

  создает матрицу двумерного масштаба NEW по вектору v

  **Результат:** аффинное преобразование

  **Форма вызова [`glms_scale2d_make`](../../docs/core_catalog/bindings/math.lm2#L12415):**

  ```lm2
  math\linear\cglm\glms_scale2d_make(input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine2d.h:88](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine2d.h#L88) · [affine2d.h:96](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine2d.h#L96)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f04a5aa719e6c3c2).

- [`math\linear\glms_scale2d_uni`](../../docs/core_catalog/bindings/math.lm2#L19954)

  применяет единый масштаб к существующей матрице двумерного преобразования v = [s, s, s] и сохраняет результат в той же матрице

  **Результат:** аффинное преобразование

  **Форма вызова [`glms_scale2d_uni`](../../docs/core_catalog/bindings/math.lm2#L19954):**

  ```lm2
  math\linear\cglm\glms_scale2d_uni(input_m input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine2d.h:118](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine2d.h#L118) · [affine2d.h:128](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine2d.h#L128)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_85a6d8baf3b65bf6).

- [`math\linear\glms_scale_make`](../../docs/core_catalog/bindings/math.lm2#L14066)

  создает матрицу масштаба NEW по вектору v

  **Результат:** аффинное преобразование

  **Форма вызова [`glms_scale_make`](../../docs/core_catalog/bindings/math.lm2#L14066):**

  ```lm2
  math\linear\cglm\glms_scale_make(input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine.h:58](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine.h#L58) · [affine.h:66](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine.h#L66)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5f169d768f25403c).

- [`math\linear\glms_scale_uni`](../../docs/core_catalog/bindings/math.lm2#L22453)

  применяет единый масштаб к существующей матрице преобразования v = [s, s, s] и сохраняет результат в той же матрице

  **Результат:** аффинное преобразование

  **Форма вызова [`glms_scale_uni`](../../docs/core_catalog/bindings/math.lm2#L22453):**

  ```lm2
  math\linear\cglm\glms_scale_uni(input_m input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine.h:88](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine.h#L88) · [affine.h:98](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine.h#L98)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_04121f8d10bfe9b5).

- [`math\linear\glms_uniscaled`](../../docs/core_catalog/bindings/math.lm2#L11146)

  возвращает true, если матрица имеет равномерный масштаб. Это полезно для создания нормальной матрицы.

  **Результат:** boolean значение

  **Форма вызова [`glms_uniscaled`](../../docs/core_catalog/bindings/math.lm2#L11146):**

  ```lm2
  math\linear\cglm\glms_uniscaled(input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine.h:155](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine.h#L155) · [affine.h:165](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine.h#L165)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0cfef64aeab8a4a4).

<a id="family-translation"></a>
### Перенос

| Аргументы | Назначение и использование |
| --- | --- |
| `m` | Матрица 4 × 4 (3 × 3 для двухмерных форм), которую дополняют переносом или заполняют в `_make`. |
| `v`, `x`, `y`, `z` | Вектор смещения либо его компонент по указанной оси. |
| `dest`, `to` | Отдельная матрица результата. У форм без назначения меняется `m`; `glms_*` возвращает матрицу значением. |

- [`math\linear\translate`](../../docs/core_catalog/bindings/math.lm2#L21028)

  перевести существующую матрицу преобразования с помощью вектора v и сохранить результат в той же матрице

  **Форма вызова [`glm_translate`](../../docs/core_catalog/bindings/math.lm2#L21028):**

  ```lm2
  math\linear\cglm\translate(input_m input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine-pre.h:34](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine-pre.h#L34) · [affine-pre.h:43](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine-pre.h#L43)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6d6eba2295d625e1).

- [`math\linear\translate2d`](../../docs/core_catalog/bindings/math.lm2#L19557)

  перевести существующую матрицу 2D-преобразования с помощью вектора v и сохранить результат в той же матрице

  **Форма вызова [`glm_translate2d`](../../docs/core_catalog/bindings/math.lm2#L19557):**

  ```lm2
  math\linear\cglm\translate2d(input_m input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine2d.h:32](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine2d.h#L32) · [affine2d.h:41](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine2d.h#L41)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_bf53858322cb7a59).

- [`math\linear\translate2d_make`](../../docs/core_catalog/bindings/math.lm2#L19564)

  создает NEW, переводит матрицу двумерного преобразования с помощью вектора v

  **Форма вызова [`glm_translate2d_make`](../../docs/core_catalog/bindings/math.lm2#L19564):**

  ```lm2
  math\linear\cglm\translate2d_make(input_m input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine2d.h:92](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine2d.h#L92) · [affine2d.h:100](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine2d.h#L100)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c32cb9303e1c645a).

- [`math\linear\translate2d_to`](../../docs/core_catalog/bindings/math.lm2#L19607)

  перевести существующую матрицу двумерного преобразования с помощью вектора v и сохранить результат в dest

  **Форма вызова [`glm_translate2d_to`](../../docs/core_catalog/bindings/math.lm2#L19607):**

  ```lm2
  math\linear\cglm\translate2d_to(input_m input_v input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine2d.h:47](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine2d.h#L47) · [affine2d.h:59](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine2d.h#L59)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e2f67c42317f5a28).

- [`math\linear\translate2d_x`](../../docs/core_catalog/bindings/math.lm2#L19763)

  перевести существующую матрицу 2D-преобразования на коэффициент x

  **Форма вызова [`glm_translate2d_x`](../../docs/core_catalog/bindings/math.lm2#L19763):**

  ```lm2
  math\linear\cglm\translate2d_x(input_m input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine2d.h:64](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine2d.h#L64) · [affine2d.h:72](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine2d.h#L72)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_12a1f0b3e72f4dd9).

- [`math\linear\translate2d_y`](../../docs/core_catalog/bindings/math.lm2#L19781)

  перевести существующую матрицу 2D-преобразования на коэффициент y

  **Форма вызова [`glm_translate2d_y`](../../docs/core_catalog/bindings/math.lm2#L19781):**

  ```lm2
  math\linear\cglm\translate2d_y(input_m input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine2d.h:78](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine2d.h#L78) · [affine2d.h:86](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine2d.h#L86)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ab024df03c027cd9).

- [`math\linear\translate_make`](../../docs/core_catalog/bindings/math.lm2#L21035)

  создает матрицу преобразования NEW с помощью вектора v

  **Форма вызова [`glm_translate_make`](../../docs/core_catalog/bindings/math.lm2#L21035):**

  ```lm2
  math\linear\cglm\translate_make(input_m input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine.h:44](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine.h#L44) · [affine.h:52](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine.h#L52)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_269d58050d17e405).

- [`math\linear\translate_to`](../../docs/core_catalog/bindings/math.lm2#L21085)

  перевести существующую матрицу преобразования с помощью вектора v и сохранить результат в dest

  **Форма вызова [`glm_translate_to`](../../docs/core_catalog/bindings/math.lm2#L21085):**

  ```lm2
  math\linear\cglm\translate_to(input_m input_v input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine-pre.h:63](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine-pre.h#L63) · [affine-pre.h:75](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine-pre.h#L75)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5905c7f19f905f37).

- [`math\linear\translate_x`](../../docs/core_catalog/bindings/math.lm2#L21403)

  перевести существующую матрицу преобразования на коэффициент x

  **Форма вызова [`glm_translate_x`](../../docs/core_catalog/bindings/math.lm2#L21403):**

  ```lm2
  math\linear\cglm\translate_x(input_m input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine-pre.h:80](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine-pre.h#L80) · [affine-pre.h:88](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine-pre.h#L88)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_96053cbb0178f46e).

- [`math\linear\translate_y`](../../docs/core_catalog/bindings/math.lm2#L21427)

  перевести существующую матрицу преобразования на коэффициент y

  **Форма вызова [`glm_translate_y`](../../docs/core_catalog/bindings/math.lm2#L21427):**

  ```lm2
  math\linear\cglm\translate_y(input_m input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine-pre.h:98](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine-pre.h#L98) · [affine-pre.h:106](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine-pre.h#L106)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e0309d1552b5e9b6).

- [`math\linear\translate_z`](../../docs/core_catalog/bindings/math.lm2#L21451)

  перевести существующую матрицу преобразования на коэффициент z

  **Форма вызова [`glm_translate_z`](../../docs/core_catalog/bindings/math.lm2#L21451):**

  ```lm2
  math\linear\cglm\translate_z(input_m input_z)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine-pre.h:116](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine-pre.h#L116) · [affine-pre.h:124](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine-pre.h#L124)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_869f8c2fa412b8ac).

- [`math\linear\translated`](../../docs/core_catalog/bindings/math.lm2#L21042)

  перевести существующую матрицу преобразования с помощью вектора v и сохранить результат в той же матрице

  **Форма вызова [`glm_translated`](../../docs/core_catalog/bindings/math.lm2#L21042):**

  ```lm2
  math\linear\cglm\translated(input_m input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine-post.h:33](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine-post.h#L33) · [affine-post.h:44](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine-post.h#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8b77c48ea2eda439).

- [`math\linear\translated2d`](../../docs/core_catalog/bindings/math.lm2#L19571)

  перевести существующую матрицу преобразования с помощью вектора v и сохранить результат в той же матрице

  **Форма вызова [`glm_translated2d`](../../docs/core_catalog/bindings/math.lm2#L19571):**

  ```lm2
  math\linear\cglm\translated2d(input_m input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine2d-post.h:23](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine2d-post.h#L23) · [affine2d-post.h:34](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine2d-post.h#L34)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_622923ed467b06ed).

- [`math\linear\translated2d_x`](../../docs/core_catalog/bindings/math.lm2#L19770)

  перевести существующую матрицу преобразования на коэффициент x

  **Форма вызова [`glm_translated2d_x`](../../docs/core_catalog/bindings/math.lm2#L19770):**

  ```lm2
  math\linear\cglm\translated2d_x(input_m input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine2d-post.h:38](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine2d-post.h#L38) · [affine2d-post.h:48](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine2d-post.h#L48)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7bc28884ff3271e9).

- [`math\linear\translated2d_y`](../../docs/core_catalog/bindings/math.lm2#L19788)

  перевести существующую матрицу преобразования на коэффициент y

  **Форма вызова [`glm_translated2d_y`](../../docs/core_catalog/bindings/math.lm2#L19788):**

  ```lm2
  math\linear\cglm\translated2d_y(input_m input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine2d-post.h:52](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine2d-post.h#L52) · [affine2d-post.h:62](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine2d-post.h#L62)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f31467360826740e).

- [`math\linear\translated_to`](../../docs/core_catalog/bindings/math.lm2#L21093)

  перевести существующую матрицу преобразования с помощью вектора v и сохранить результат в dest

  **Форма вызова [`glm_translated_to`](../../docs/core_catalog/bindings/math.lm2#L21093):**

  ```lm2
  math\linear\cglm\translated_to(input_m input_v input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine-post.h:48](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine-post.h#L48) · [affine-post.h:62](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine-post.h#L62)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a2879d0e2e9fb865).

- [`math\linear\translated_x`](../../docs/core_catalog/bindings/math.lm2#L21410)

  перевести существующую матрицу преобразования на коэффициент x

  **Форма вызова [`glm_translated_x`](../../docs/core_catalog/bindings/math.lm2#L21410):**

  ```lm2
  math\linear\cglm\translated_x(input_m input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine-post.h:67](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine-post.h#L67) · [affine-post.h:77](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine-post.h#L77)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_cf8e2fbdadb74f6c).

- [`math\linear\translated_y`](../../docs/core_catalog/bindings/math.lm2#L21434)

  перевести существующую матрицу преобразования на коэффициент y

  **Форма вызова [`glm_translated_y`](../../docs/core_catalog/bindings/math.lm2#L21434):**

  ```lm2
  math\linear\cglm\translated_y(input_m input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine-post.h:81](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine-post.h#L81) · [affine-post.h:91](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine-post.h#L91)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_aa5a1f8259f59dff).

- [`math\linear\translated_z`](../../docs/core_catalog/bindings/math.lm2#L21458)

  перевести существующую матрицу преобразования на коэффициент z

  **Форма вызова [`glm_translated_z`](../../docs/core_catalog/bindings/math.lm2#L21458):**

  ```lm2
  math\linear\cglm\translated_z(input_m input_z)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine-post.h:95](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine-post.h#L95) · [affine-post.h:105](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/affine-post.h#L105)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_aaacc16b130be81d).

- [`math\linear\glmc_translate`](../../docs/core_catalog/bindings/math.lm2#L20994)

  **Форма вызова [`glmc_translate`](../../docs/core_catalog/bindings/math.lm2#L20994):**

  ```lm2
  math\linear\cglm\glmc_translate(input_m input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine.h:26](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/affine.h#L26) · [affine.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/affine.c#L25)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_cc07e9b43767bd3e).

- [`math\linear\glmc_translate2d`](../../docs/core_catalog/bindings/math.lm2#L19523)

  **Форма вызова [`glmc_translate2d`](../../docs/core_catalog/bindings/math.lm2#L19523):**

  ```lm2
  math\linear\cglm\glmc_translate2d(input_m input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine2d.h:26](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/affine2d.h#L26) · [affine2d.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/affine2d.c#L25)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1edda1cfe74a2ec9).

- [`math\linear\glmc_translate2d_make`](../../docs/core_catalog/bindings/math.lm2#L19529)

  **Форма вызова [`glmc_translate2d_make`](../../docs/core_catalog/bindings/math.lm2#L19529):**

  ```lm2
  math\linear\cglm\glmc_translate2d_make(input_m input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine2d.h:18](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/affine2d.h#L18) · [affine2d.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/affine2d.c#L13)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9e57098fa87b3d7c).

- [`math\linear\glmc_translate2d_to`](../../docs/core_catalog/bindings/math.lm2#L19591)

  **Форма вызова [`glmc_translate2d_to`](../../docs/core_catalog/bindings/math.lm2#L19591):**

  ```lm2
  math\linear\cglm\glmc_translate2d_to(input_m input_v input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine2d.h:22](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/affine2d.h#L22) · [affine2d.c:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/affine2d.c#L19)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2448c015c737cf0d).

- [`math\linear\glmc_translate2d_x`](../../docs/core_catalog/bindings/math.lm2#L19709)

  **Форма вызова [`glmc_translate2d_x`](../../docs/core_catalog/bindings/math.lm2#L19709):**

  ```lm2
  math\linear\cglm\glmc_translate2d_x(input_m input_to)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine2d.h:30](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/affine2d.h#L30) · [affine2d.c:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/affine2d.c#L31)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1abaf2af04240436).

- [`math\linear\glmc_translate2d_y`](../../docs/core_catalog/bindings/math.lm2#L19715)

  **Форма вызова [`glmc_translate2d_y`](../../docs/core_catalog/bindings/math.lm2#L19715):**

  ```lm2
  math\linear\cglm\glmc_translate2d_y(input_m input_to)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine2d.h:34](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/affine2d.h#L34) · [affine2d.c:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/affine2d.c#L37)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3650a98de0db1ae2).

- [`math\linear\glmc_translate_make`](../../docs/core_catalog/bindings/math.lm2#L21000)

  **Форма вызова [`glmc_translate_make`](../../docs/core_catalog/bindings/math.lm2#L21000):**

  ```lm2
  math\linear\cglm\glmc_translate_make(input_m input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine.h:18](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/affine.h#L18) · [affine.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/affine.c#L13)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c06d15c43334fa7b).

- [`math\linear\glmc_translate_to`](../../docs/core_catalog/bindings/math.lm2#L21062)

  **Форма вызова [`glmc_translate_to`](../../docs/core_catalog/bindings/math.lm2#L21062):**

  ```lm2
  math\linear\cglm\glmc_translate_to(input_m input_v input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine.h:22](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/affine.h#L22) · [affine.c:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/affine.c#L19)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2c44fcfa634d90e3).

- [`math\linear\glmc_translate_x`](../../docs/core_catalog/bindings/math.lm2#L21331)

  **Форма вызова [`glmc_translate_x`](../../docs/core_catalog/bindings/math.lm2#L21331):**

  ```lm2
  math\linear\cglm\glmc_translate_x(input_m input_to)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine.h:30](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/affine.h#L30) · [affine.c:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/affine.c#L31)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9a269feda1b43e05).

- [`math\linear\glmc_translate_y`](../../docs/core_catalog/bindings/math.lm2#L21337)

  **Форма вызова [`glmc_translate_y`](../../docs/core_catalog/bindings/math.lm2#L21337):**

  ```lm2
  math\linear\cglm\glmc_translate_y(input_m input_to)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine.h:34](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/affine.h#L34) · [affine.c:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/affine.c#L37)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_93989e2951d06c47).

- [`math\linear\glmc_translate_z`](../../docs/core_catalog/bindings/math.lm2#L21343)

  **Форма вызова [`glmc_translate_z`](../../docs/core_catalog/bindings/math.lm2#L21343):**

  ```lm2
  math\linear\cglm\glmc_translate_z(input_m input_to)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine.h:38](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/affine.h#L38) · [affine.c:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/affine.c#L43)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9ee71809b0b329ca).

- [`math\linear\glmc_translated`](../../docs/core_catalog/bindings/math.lm2#L21007)

  аффинная почта

  **Форма вызова [`glmc_translated`](../../docs/core_catalog/bindings/math.lm2#L21007):**

  ```lm2
  math\linear\cglm\glmc_translated(input_m input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine.h:104](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/affine.h#L104) · [affine.h:108](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/affine.h#L108)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1e6670757ec7485a).

- [`math\linear\glmc_translated_to`](../../docs/core_catalog/bindings/math.lm2#L21069)

  **Форма вызова [`glmc_translated_to`](../../docs/core_catalog/bindings/math.lm2#L21069):**

  ```lm2
  math\linear\cglm\glmc_translated_to(input_m input_v input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine.h:112](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/affine.h#L112) · [affine.c:145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/affine.c#L145)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c99153b3189874a9).

- [`math\linear\glmc_translated_x`](../../docs/core_catalog/bindings/math.lm2#L21396)

  **Форма вызова [`glmc_translated_x`](../../docs/core_catalog/bindings/math.lm2#L21396):**

  ```lm2
  math\linear\cglm\glmc_translated_x(input_m input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine.h:116](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/affine.h#L116) · [affine.c:151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/affine.c#L151)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3d8a343d7b275064).

- [`math\linear\glmc_translated_y`](../../docs/core_catalog/bindings/math.lm2#L21420)

  **Форма вызова [`glmc_translated_y`](../../docs/core_catalog/bindings/math.lm2#L21420):**

  ```lm2
  math\linear\cglm\glmc_translated_y(input_m input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine.h:120](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/affine.h#L120) · [affine.c:157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/affine.c#L157)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c543366b2ec1334c).

- [`math\linear\glmc_translated_z`](../../docs/core_catalog/bindings/math.lm2#L21444)

  **Форма вызова [`glmc_translated_z`](../../docs/core_catalog/bindings/math.lm2#L21444):**

  ```lm2
  math\linear\cglm\glmc_translated_z(input_m input_z)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine.h:124](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/affine.h#L124) · [affine.c:163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/affine.c#L163)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_153af0186915b98a).

- [`math\linear\glms_translate`](../../docs/core_catalog/bindings/math.lm2#L22275)

  перевести существующую матрицу преобразования с помощью вектора v и сохранить результат в той же матрице

  **Результат:** аффинное преобразование

  **Форма вызова [`glms_translate`](../../docs/core_catalog/bindings/math.lm2#L22275):**

  ```lm2
  math\linear\cglm\glms_translate(input_m input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine-pre.h:32](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine-pre.h#L32) · [affine-pre.h:42](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine-pre.h#L42)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d01a2e10164b7ff6).

- [`math\linear\glms_translate2d`](../../docs/core_catalog/bindings/math.lm2#L19895)

  перевести существующую матрицу 2D-преобразования с помощью вектора v и сохранить результат в той же матрице

  **Результат:** аффинное преобразование

  **Форма вызова [`glms_translate2d`](../../docs/core_catalog/bindings/math.lm2#L19895):**

  ```lm2
  math\linear\cglm\glms_translate2d(input_m input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine2d.h:31](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine2d.h#L31) · [affine2d.h:41](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine2d.h#L41)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_86988cb2dbcd8703).

- [`math\linear\glms_translate2d_make`](../../docs/core_catalog/bindings/math.lm2#L12422)

  создает NEW, переводит матрицу двумерного преобразования с помощью вектора v

  **Результат:** аффинное преобразование

  **Форма вызова [`glms_translate2d_make`](../../docs/core_catalog/bindings/math.lm2#L12422):**

  ```lm2
  math\linear\cglm\glms_translate2d_make(input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine2d.h:74](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine2d.h#L74) · [affine2d.h:82](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine2d.h#L82)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5c62b9eb5c544293).

- [`math\linear\glms_translate2d_x`](../../docs/core_catalog/bindings/math.lm2#L19967)

  перевести существующую матрицу 2D-преобразования на коэффициент x

  **Результат:** аффинное преобразование

  **Форма вызова [`glms_translate2d_x`](../../docs/core_catalog/bindings/math.lm2#L19967):**

  ```lm2
  math\linear\cglm\glms_translate2d_x(input_m input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine2d.h:46](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine2d.h#L46) · [affine2d.h:55](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine2d.h#L55)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e55aa34951ca891d).

- [`math\linear\glms_translate2d_y`](../../docs/core_catalog/bindings/math.lm2#L19980)

  перевести существующую матрицу 2D-преобразования на коэффициент y

  **Результат:** аффинное преобразование

  **Форма вызова [`glms_translate2d_y`](../../docs/core_catalog/bindings/math.lm2#L19980):**

  ```lm2
  math\linear\cglm\glms_translate2d_y(input_m input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine2d.h:60](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine2d.h#L60) · [affine2d.h:69](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine2d.h#L69)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_cbeaf44c40af8181).

- [`math\linear\glms_translate_make`](../../docs/core_catalog/bindings/math.lm2#L14073)

  создает матрицу преобразования NEW с помощью вектора v

  **Результат:** аффинное преобразование

  **Форма вызова [`glms_translate_make`](../../docs/core_catalog/bindings/math.lm2#L14073):**

  ```lm2
  math\linear\cglm\glms_translate_make(input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine.h:44](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine.h#L44) · [affine.h:52](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine.h#L52)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e49c93bffbd907de).

- [`math\linear\glms_translate_x`](../../docs/core_catalog/bindings/math.lm2#L22466)

  перевести существующую матрицу преобразования на коэффициент x

  **Результат:** аффинное преобразование

  **Форма вызова [`glms_translate_x`](../../docs/core_catalog/bindings/math.lm2#L22466):**

  ```lm2
  math\linear\cglm\glms_translate_x(input_m input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine-pre.h:47](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine-pre.h#L47) · [affine-pre.h:56](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine-pre.h#L56)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_243df55e019c91d6).

- [`math\linear\glms_translate_y`](../../docs/core_catalog/bindings/math.lm2#L22487)

  перевести существующую матрицу преобразования на коэффициент y

  **Результат:** аффинное преобразование

  **Форма вызова [`glms_translate_y`](../../docs/core_catalog/bindings/math.lm2#L22487):**

  ```lm2
  math\linear\cglm\glms_translate_y(input_m input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine-pre.h:61](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine-pre.h#L61) · [affine-pre.h:70](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine-pre.h#L70)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_129aaeb9b483c224).

- [`math\linear\glms_translate_z`](../../docs/core_catalog/bindings/math.lm2#L22508)

  перевести существующую матрицу преобразования на коэффициент z

  **Результат:** аффинное преобразование

  **Форма вызова [`glms_translate_z`](../../docs/core_catalog/bindings/math.lm2#L22508):**

  ```lm2
  math\linear\cglm\glms_translate_z(input_m input_z)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine-pre.h:75](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine-pre.h#L75) · [affine-pre.h:84](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine-pre.h#L84)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_85193743e88f4089).

- [`math\linear\glms_translated`](../../docs/core_catalog/bindings/math.lm2#L22283)

  перевести существующую матрицу преобразования с помощью вектора v и сохранить результат в той же матрице

  **Результат:** аффинное преобразование

  **Форма вызова [`glms_translated`](../../docs/core_catalog/bindings/math.lm2#L22283):**

  ```lm2
  math\linear\cglm\glms_translated(input_m input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine-post.h:32](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine-post.h#L32) · [affine-post.h:42](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine-post.h#L42)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6e26d4ad76d05854).

- [`math\linear\glms_translated_x`](../../docs/core_catalog/bindings/math.lm2#L22474)

  перевести существующую матрицу преобразования на коэффициент x

  **Результат:** аффинное преобразование

  **Форма вызова [`glms_translated_x`](../../docs/core_catalog/bindings/math.lm2#L22474):**

  ```lm2
  math\linear\cglm\glms_translated_x(input_m input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine-post.h:47](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine-post.h#L47) · [affine-post.h:56](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine-post.h#L56)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a54bd45f8d4f5004).

- [`math\linear\glms_translated_y`](../../docs/core_catalog/bindings/math.lm2#L22495)

  перевести существующую матрицу преобразования на коэффициент y

  **Результат:** аффинное преобразование

  **Форма вызова [`glms_translated_y`](../../docs/core_catalog/bindings/math.lm2#L22495):**

  ```lm2
  math\linear\cglm\glms_translated_y(input_m input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine-post.h:61](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine-post.h#L61) · [affine-post.h:70](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine-post.h#L70)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_57c8221e2cd33fb9).

- [`math\linear\glms_translated_z`](../../docs/core_catalog/bindings/math.lm2#L22516)

  перевести существующую матрицу преобразования на коэффициент z

  **Результат:** аффинное преобразование

  **Форма вызова [`glms_translated_z`](../../docs/core_catalog/bindings/math.lm2#L22516):**

  ```lm2
  math\linear\cglm\glms_translated_z(input_m input_z)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [affine-post.h:75](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine-post.h#L75) · [affine-post.h:84](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/affine-post.h#L84)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b7783bbbafc73ef7).

[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)
