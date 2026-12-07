# Векторы — 3

Векторы — библиотека cglm.

[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `math\linear`.

Векторные операции сгруппированы по числу компонентов. `dot` возвращает скаляр; трёхмерный `cross` — векторное произведение, а двумерный — величину `a₀b₁ − a₁b₀`. Варианты `glm_`, `glmc_` и `glms_` предоставляют разные формы одного семейства интерфейсов.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| cglm | [Справка](../../docs/core_catalog/bindings/extras_cglm.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/math.lm2#L7752) | Векторы, матрицы, кватернионы и преобразования для графики. |

<a id="purpose-vectors"></a>
## Векторы

Компоненты векторов, арифметика, нормы, направления и произведения.


<a id="family-v3"></a>
### Векторы из трёх компонентов

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b`, `v` | Входные векторы из 3 компонентов (`vec3`). В массивных формах `normalize` и `clamp` изменяют вектор на месте; `glms_*` возвращает новое значение. |
| `dest` | Результат записывается в этот вектор; накопительные формы `addadd`, `muladd` используют и его прежнее значение. У `glms_*` вектор-структура возвращается значением. |
| `s` | Скаляр для арифметики или заполнения; `minVal`/`maxVal` (либо `minval`/`maxval`) ограничивают каждый компонент. |
| `from`, `to`, `t`, `edge`, `edge0`, `edge1` | Концы интерполяции и её параметр `t`; `edge`, `edge0`, `edge1` задают пороги функций `step`/`smoothstep`. |
| `angle`, `axis` | В отражении `n` — нормаль, в преломлении `eta` — отношение показателей преломления. `angle` измеряется в радианах; `axis` задаёт ось поворота. |
| `mask` | `pack`/`unpack` преобразуют `len` векторов между массивами и структурами, записывая `dst`; `mask` выбирает компоненты для `swizzle`. |

- [`math\linear\glmc_vec3_rotate`](../../docs/core_catalog/bindings/math.lm2#L24809)

  **Форма вызова [`glmc_vec3_rotate`](../../docs/core_catalog/bindings/math.lm2#L24809):**

  ```lm2
  math\linear\cglm\glmc_vec3_rotate(input_v input_angle input_axis)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec3.h:174](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L174) · [vec3.c:235](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec3.c#L235)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_964137407eab76a3).

- [`math\linear\glmc_vec3_rotate_m3`](../../docs/core_catalog/bindings/math.lm2#L19627)

  **Форма вызова [`glmc_vec3_rotate_m3`](../../docs/core_catalog/bindings/math.lm2#L19627):**

  ```lm2
  math\linear\cglm\glmc_vec3_rotate_m3(input_m input_v input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec3.h:182](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L182) · [vec3.c:247](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec3.c#L247)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_fcc05bff28d8dd8b).

- [`math\linear\glmc_vec3_rotate_m4`](../../docs/core_catalog/bindings/math.lm2#L21106)

  **Форма вызова [`glmc_vec3_rotate_m4`](../../docs/core_catalog/bindings/math.lm2#L21106):**

  ```lm2
  math\linear\cglm\glmc_vec3_rotate_m4(input_m input_v input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec3.h:178](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L178) · [vec3.c:241](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec3.c#L241)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4ed622c3e0088806).

- [`math\linear\glmc_vec3_scale`](../../docs/core_catalog/bindings/math.lm2#L24843)

  **Форма вызова [`glmc_vec3_scale`](../../docs/core_catalog/bindings/math.lm2#L24843):**

  ```lm2
  math\linear\cglm\glmc_vec3_scale(input_v input_s input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec3.h:98](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L98) · [vec3.c:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec3.c#L121)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_735e8dfb2745dae5).

- [`math\linear\glmc_vec3_scale_as`](../../docs/core_catalog/bindings/math.lm2#L24850)

  **Форма вызова [`glmc_vec3_scale_as`](../../docs/core_catalog/bindings/math.lm2#L24850):**

  ```lm2
  math\linear\cglm\glmc_vec3_scale_as(input_v input_s input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec3.h:102](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L102) · [vec3.c:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec3.c#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_81497592774d5bec).

- [`math\linear\glmc_vec3_sign`](../../docs/core_catalog/bindings/math.lm2#L13062)

  **Форма вызова [`glmc_vec3_sign`](../../docs/core_catalog/bindings/math.lm2#L13062):**

  ```lm2
  math\linear\cglm\glmc_vec3_sign(input_v input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec3.h:316](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L316) · [vec3.c:429](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec3.c#L429)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2436e875cd71af0b).

- [`math\linear\glmc_vec3_smoothinterp`](../../docs/core_catalog/bindings/math.lm2#L24375)

  **Форма вызова [`glmc_vec3_smoothinterp`](../../docs/core_catalog/bindings/math.lm2#L24375):**

  ```lm2
  math\linear\cglm\glmc_vec3_smoothinterp(input_from input_to input_t input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec3.h:250](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L250) · [vec3.c:331](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec3.c#L331)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_09a80e002ee4a5cb).

- [`math\linear\glmc_vec3_smoothinterpc`](../../docs/core_catalog/bindings/math.lm2#L24383)

  **Форма вызова [`glmc_vec3_smoothinterpc`](../../docs/core_catalog/bindings/math.lm2#L24383):**

  ```lm2
  math\linear\cglm\glmc_vec3_smoothinterpc(input_from input_to input_t input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec3.h:254](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L254) · [vec3.c:337](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec3.c#L337)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8d95072ebc15df79).

- [`math\linear\glmc_vec3_smoothstep`](../../docs/core_catalog/bindings/math.lm2#L12938)

  **Форма вызова [`glmc_vec3_smoothstep`](../../docs/core_catalog/bindings/math.lm2#L12938):**

  ```lm2
  math\linear\cglm\glmc_vec3_smoothstep(input_edge0 input_edge1 input_x input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec3.h:246](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L246) · [vec3.c:325](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec3.c#L325)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f31c9550d7777fd0).

- [`math\linear\glmc_vec3_smoothstep_uni`](../../docs/core_catalog/bindings/math.lm2#L27099)

  **Форма вызова [`glmc_vec3_smoothstep_uni`](../../docs/core_catalog/bindings/math.lm2#L27099):**

  ```lm2
  math\linear\cglm\glmc_vec3_smoothstep_uni(input_edge0 input_edge1 input_x input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec3.h:242](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L242) · [vec3.c:319](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec3.c#L319)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8407edb77b5b75b9).

- [`math\linear\glmc_vec3_sqrt`](../../docs/core_catalog/bindings/math.lm2#L13068)

  **Форма вызова [`glmc_vec3_sqrt`](../../docs/core_catalog/bindings/math.lm2#L13068):**

  ```lm2
  math\linear\cglm\glmc_vec3_sqrt(input_v input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec3.h:348](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L348) · [vec3.c:477](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec3.c#L477)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_76d5ac459b8ffab1).

- [`math\linear\glmc_vec3_step`](../../docs/core_catalog/bindings/math.lm2#L12959)

  **Форма вызова [`glmc_vec3_step`](../../docs/core_catalog/bindings/math.lm2#L12959):**

  ```lm2
  math\linear\cglm\glmc_vec3_step(input_edge input_x input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec3.h:238](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L238) · [vec3.c:313](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec3.c#L313)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_344bf0c75fc12e4c).

- [`math\linear\glmc_vec3_stepr`](../../docs/core_catalog/bindings/math.lm2#L24789)

  **Форма вызова [`glmc_vec3_stepr`](../../docs/core_catalog/bindings/math.lm2#L24789):**

  ```lm2
  math\linear\cglm\glmc_vec3_stepr(input_edge input_x input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec3.h:340](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L340) · [vec3.c:465](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec3.c#L465)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1042a9970e967c1e).

- [`math\linear\glmc_vec3_steps`](../../docs/core_catalog/bindings/math.lm2#L26885)

  **Форма вызова [`glmc_vec3_steps`](../../docs/core_catalog/bindings/math.lm2#L26885):**

  ```lm2
  math\linear\cglm\glmc_vec3_steps(input_edge input_x input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec3.h:336](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L336) · [vec3.c:459](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec3.c#L459)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a7612204faf84174).

- [`math\linear\glmc_vec3_sub`](../../docs/core_catalog/bindings/math.lm2#L12583)

  **Форма вызова [`glmc_vec3_sub`](../../docs/core_catalog/bindings/math.lm2#L12583):**

  ```lm2
  math\linear\cglm\glmc_vec3_sub(input_a input_b input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec3.h:86](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L86) · [vec3.c:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec3.c#L103)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_288b7c39893b1cf3).

- [`math\linear\glmc_vec3_subadd`](../../docs/core_catalog/bindings/math.lm2#L12590)

  **Форма вызова [`glmc_vec3_subadd`](../../docs/core_catalog/bindings/math.lm2#L12590):**

  ```lm2
  math\linear\cglm\glmc_vec3_subadd(input_a input_b input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec3.h:118](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L118) · [vec3.c:151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec3.c#L151)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_87f2481e73a86c33).

- [`math\linear\glmc_vec3_subs`](../../docs/core_catalog/bindings/math.lm2#L24857)

  **Форма вызова [`glmc_vec3_subs`](../../docs/core_catalog/bindings/math.lm2#L24857):**

  ```lm2
  math\linear\cglm\glmc_vec3_subs(input_v input_s input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec3.h:90](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L90) · [vec3.c:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec3.c#L109)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_965923029aaf254d).

- [`math\linear\glmc_vec3_subsub`](../../docs/core_catalog/bindings/math.lm2#L12597)

  **Форма вызова [`glmc_vec3_subsub`](../../docs/core_catalog/bindings/math.lm2#L12597):**

  ```lm2
  math\linear\cglm\glmc_vec3_subsub(input_a input_b input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec3.h:138](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L138) · [vec3.c:181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec3.c#L181)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8ef0175dd6b3adee).

- [`math\linear\glmc_vec3_swap`](../../docs/core_catalog/bindings/math.lm2#L12889)

  **Форма вызова [`glmc_vec3_swap`](../../docs/core_catalog/bindings/math.lm2#L12889):**

  ```lm2
  math\linear\cglm\glmc_vec3_swap(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec3.h:368](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L368) · [vec3.c:507](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec3.c#L507)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1ce9085f46df01ef).

- [`math\linear\glmc_vec3_swizzle`](../../docs/core_catalog/bindings/math.lm2#L24961)

  **Форма вызова [`glmc_vec3_swizzle`](../../docs/core_catalog/bindings/math.lm2#L24961):**

  ```lm2
  math\linear\cglm\glmc_vec3_swizzle(input_v input_mask input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec3.h:258](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L258) · [vec3.c:343](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec3.c#L343)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c6be6c68a339fe57).

- [`math\linear\glmc_vec3_zero`](../../docs/core_catalog/bindings/math.lm2#L13326)

  **Форма вызова [`glmc_vec3_zero`](../../docs/core_catalog/bindings/math.lm2#L13326):**

  ```lm2
  math\linear\cglm\glmc_vec3_zero(input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec3.h:34](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec3.h#L34) · [vec3.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec3.c#L25)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9ba35fcde2634a75).

- [`math\linear\glms_cross`](../../docs/core_catalog/bindings/math.lm2#L13446)

  векторное произведение vec3

  **Результат:** пункт назначения

  **Форма вызова [`glms_cross`](../../docs/core_catalog/bindings/math.lm2#L13446):**

  ```lm2
  math\linear\cglm\glms_cross(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec3.h:1001](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec3.h#L1001) · [vec3.h:1012](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec3.h#L1012)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_171dfead5822f570).

- [`math\linear\glms_dot`](../../docs/core_catalog/bindings/math.lm2#L13547)

  скалярное произведение vec3

  **Результат:** скалярное произведение

  **Форма вызова [`glms_dot`](../../docs/core_catalog/bindings/math.lm2#L13547):**

  ```lm2
  math\linear\cglm\glms_dot(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec3.h:1018](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec3.h#L1018) · [vec3.h:1029](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec3.h#L1029)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_30ae0ea4f7fa0edb).

- [`math\linear\glms_normalize`](../../docs/core_catalog/bindings/math.lm2#L13975)

  нормализовать vec3 и сохранить результат в том же vec

  **Результат:** нормализованный вектор

  **Форма вызова [`glms_normalize`](../../docs/core_catalog/bindings/math.lm2#L13975):**

  ```lm2
  math\linear\cglm\glms_normalize(input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec3.h:1033](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec3.h#L1033) · [vec3.h:1043](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec3.h#L1043)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b91dd39bad6795c8).

- [`math\linear\glms_perlin_vec3`](../../docs/core_catalog/bindings/math.lm2#L13954)

  Классический шум Перлина

  **Результат:** значение шума Перлина

  **Форма вызова [`glms_perlin_vec3`](../../docs/core_catalog/bindings/math.lm2#L13954):**

  ```lm2
  math\linear\cglm\glms_perlin_vec3(input_point)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [noise.h:33](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/noise.h#L33) · [noise.h:41](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/noise.h#L41)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a4b46fc31a5dac65).

- [`math\linear\glms_vec3`](../../docs/core_catalog/bindings/math.lm2#L15253)

  инициализировать vec3 с помощью vec4

  **Результат:** пункт назначения

  **Форма вызова [`glms_vec3`](../../docs/core_catalog/bindings/math.lm2#L15253):**

  ```lm2
  math\linear\cglm\glms_vec3(input_v4)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec3.h:113](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec3.h#L113) · [vec3.h:121](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec3.h#L121)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ee95f5079bdaa764).

- [`math\linear\glms_vec3_`](../../docs/core_catalog/bindings/math.lm2#L7760)

  **Форма вызова [`glms_vec3_`](../../docs/core_catalog/bindings/math.lm2#L7760):**

  ```lm2
  math\linear\cglm\glms_vec3_(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [applesimd.h:118](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/applesimd.h#L118)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_eb0e0e52f27d13e2).

- [`math\linear\glms_vec3_abs`](../../docs/core_catalog/bindings/math.lm2#L13980)

  **Форма вызова [`glms_vec3_abs`](../../docs/core_catalog/bindings/math.lm2#L13980):**

  ```lm2
  math\linear\cglm\glms_vec3_abs(input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec3-ext.h:217](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec3-ext.h#L217)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_457aef206fa9b61d).

<a id="family-v4"></a>
### Векторы из четырёх компонентов

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b`, `v`, `src` | Входные векторы из 4 компонентов (`vec4`). В массивных формах `normalize` и `clamp` изменяют вектор на месте; `glms_*` возвращает новое значение. |
| `dest` | Результат записывается в этот вектор; накопительные формы `addadd`, `muladd` используют и его прежнее значение. У `glms_*` вектор-структура возвращается значением. |
| `s`, `val`, `minVal`, `maxVal` | Скаляр для арифметики или заполнения; `minVal`/`maxVal` (либо `minval`/`maxval`) ограничивают каждый компонент. |
| `from`, `to`, `t`, `edge`, `edge0`, `edge1` | Концы интерполяции и её параметр `t`; `edge`, `edge0`, `edge1` задают пороги функций `step`/`smoothstep`. |
| `n`, `eta` | В отражении `n` — нормаль, в преломлении `eta` — отношение показателей преломления. `angle` измеряется в радианах; `axis` задаёт ось поворота. |
| `mask` | `pack`/`unpack` преобразуют `len` векторов между массивами и структурами, записывая `dst`; `mask` выбирает компоненты для `swizzle`. |

- [`math\linear\glmc_vec4`](../../docs/core_catalog/bindings/math.lm2#L24919)

  устарел! используйте версии _copy, _ucopy

  **Форма вызова [`glmc_vec4`](../../docs/core_catalog/bindings/math.lm2#L24919):**

  ```lm2
  math\linear\cglm\glmc_vec4(input_v3 input_last input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec4.h:16](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L16) · [vec4.h:27](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L27)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7abc67b1d9d5bdfe).

- [`math\linear\glmc_vec4_abs`](../../docs/core_catalog/bindings/math.lm2#L14624)

  **Форма вызова [`glmc_vec4_abs`](../../docs/core_catalog/bindings/math.lm2#L14624):**

  ```lm2
  math\linear\cglm\glmc_vec4_abs(input_v input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec4.h:297](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L297) · [vec4.c:399](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec4.c#L399)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b7a370573d7036a3).

- [`math\linear\glmc_vec4_add`](../../docs/core_catalog/bindings/math.lm2#L14136)

  **Форма вызова [`glmc_vec4_add`](../../docs/core_catalog/bindings/math.lm2#L14136):**

  ```lm2
  math\linear\cglm\glmc_vec4_add(input_a input_b input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec4.h:79](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L79) · [vec4.c:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec4.c#L91)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_eb8f1c253eceeb05).

- [`math\linear\glmc_vec4_addadd`](../../docs/core_catalog/bindings/math.lm2#L14143)

  **Форма вызова [`glmc_vec4_addadd`](../../docs/core_catalog/bindings/math.lm2#L14143):**

  ```lm2
  math\linear\cglm\glmc_vec4_addadd(input_a input_b input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec4.h:115](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L115) · [vec4.c:145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec4.c#L145)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_70b7c1060c9be319).

- [`math\linear\glmc_vec4_adds`](../../docs/core_catalog/bindings/math.lm2#L25791)

  **Форма вызова [`glmc_vec4_adds`](../../docs/core_catalog/bindings/math.lm2#L25791):**

  ```lm2
  math\linear\cglm\glmc_vec4_adds(input_v input_s input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec4.h:83](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L83) · [vec4.c:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec4.c#L97)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a7bcb48e265017aa).

- [`math\linear\glmc_vec4_addsub`](../../docs/core_catalog/bindings/math.lm2#L14150)

  **Форма вызова [`glmc_vec4_addsub`](../../docs/core_catalog/bindings/math.lm2#L14150):**

  ```lm2
  math\linear\cglm\glmc_vec4_addsub(input_a input_b input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec4.h:143](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L143) · [vec4.c:187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec4.c#L187)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0612415b6a0c0534).

- [`math\linear\glmc_vec4_broadcast`](../../docs/core_catalog/bindings/math.lm2#L26959)

  **Форма вызова [`glmc_vec4_broadcast`](../../docs/core_catalog/bindings/math.lm2#L26959):**

  ```lm2
  math\linear\cglm\glmc_vec4_broadcast(input_val input_d)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec4.h:245](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L245) · [vec4.c:321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec4.c#L321)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4a681f264ac3ddfe).

- [`math\linear\glmc_vec4_clamp`](../../docs/core_catalog/bindings/math.lm2#L25887)

  **Форма вызова [`glmc_vec4_clamp`](../../docs/core_catalog/bindings/math.lm2#L25887):**

  ```lm2
  math\linear\cglm\glmc_vec4_clamp(input_v input_minVal input_maxVal)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec4.h:187](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L187) · [vec4.c:253](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec4.c#L253)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_093785655921f3c1).

- [`math\linear\glmc_vec4_copy`](../../docs/core_catalog/bindings/math.lm2#L14630)

  **Форма вызова [`glmc_vec4_copy`](../../docs/core_catalog/bindings/math.lm2#L14630):**

  ```lm2
  math\linear\cglm\glmc_vec4_copy(input_v input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec4.h:43](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L43) · [vec4.c:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec4.c#L37)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_bf94e7c58306287c).

- [`math\linear\glmc_vec4_copy3`](../../docs/core_catalog/bindings/math.lm2#L25528)

  **Форма вызова [`glmc_vec4_copy3`](../../docs/core_catalog/bindings/math.lm2#L25528):**

  ```lm2
  math\linear\cglm\glmc_vec4_copy3(input_v input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec4.h:39](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L39) · [vec4.c:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec4.c#L31)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2a3a672e6225e5b1).

- [`math\linear\glmc_vec4_cubic`](../../docs/core_catalog/bindings/math.lm2#L26942)

  **Форма вызова [`glmc_vec4_cubic`](../../docs/core_catalog/bindings/math.lm2#L26942):**

  ```lm2
  math\linear\cglm\glmc_vec4_cubic(input_s input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec4.h:231](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L231) · [vec4.c:301](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec4.c#L301)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_28ce63fe2b4eb443).

- [`math\linear\glmc_vec4_distance`](../../docs/core_catalog/bindings/math.lm2#L14409)

  **Форма вызова [`glmc_vec4_distance`](../../docs/core_catalog/bindings/math.lm2#L14409):**

  ```lm2
  math\linear\cglm\glmc_vec4_distance(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec4.h:171](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L171) · [vec4.c:229](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec4.c#L229)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6b8660890fe1ebab).

- [`math\linear\glmc_vec4_distance2`](../../docs/core_catalog/bindings/math.lm2#L14415)

  **Форма вызова [`glmc_vec4_distance2`](../../docs/core_catalog/bindings/math.lm2#L14415):**

  ```lm2
  math\linear\cglm\glmc_vec4_distance2(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec4.h:175](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L175) · [vec4.c:235](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec4.c#L235)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_654da458de57a833).

- [`math\linear\glmc_vec4_div`](../../docs/core_catalog/bindings/math.lm2#L14157)

  **Форма вызова [`glmc_vec4_div`](../../docs/core_catalog/bindings/math.lm2#L14157):**

  ```lm2
  math\linear\cglm\glmc_vec4_div(input_a input_b input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec4.h:107](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L107) · [vec4.c:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec4.c#L133)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_872bf3768b6ef37a).

- [`math\linear\glmc_vec4_divs`](../../docs/core_catalog/bindings/math.lm2#L25798)

  **Форма вызова [`glmc_vec4_divs`](../../docs/core_catalog/bindings/math.lm2#L25798):**

  ```lm2
  math\linear\cglm\glmc_vec4_divs(input_v input_s input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec4.h:111](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L111) · [vec4.c:139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec4.c#L139)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1c63d790a8e8c865).

- [`math\linear\glmc_vec4_dot`](../../docs/core_catalog/bindings/math.lm2#L14421)

  **Форма вызова [`glmc_vec4_dot`](../../docs/core_catalog/bindings/math.lm2#L14421):**

  ```lm2
  math\linear\cglm\glmc_vec4_dot(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec4.h:51](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L51) · [vec4.c:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec4.c#L49)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_47a0e10dffdf4d3f).

- [`math\linear\glmc_vec4_eq`](../../docs/core_catalog/bindings/math.lm2#L25700)

  **Форма вызова [`glmc_vec4_eq`](../../docs/core_catalog/bindings/math.lm2#L25700):**

  ```lm2
  math\linear\cglm\glmc_vec4_eq(input_v input_val)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec4.h:253](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L253) · [vec4.c:333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec4.c#L333)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9247743fad1448da).

- [`math\linear\glmc_vec4_eq_all`](../../docs/core_catalog/bindings/math.lm2#L14792)

  **Форма вызова [`glmc_vec4_eq_all`](../../docs/core_catalog/bindings/math.lm2#L14792):**

  ```lm2
  math\linear\cglm\glmc_vec4_eq_all(input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec4.h:261](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L261) · [vec4.c:345](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec4.c#L345)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_df679d6c7ca2af79).

- [`math\linear\glmc_vec4_eq_eps`](../../docs/core_catalog/bindings/math.lm2#L25706)

  **Форма вызова [`glmc_vec4_eq_eps`](../../docs/core_catalog/bindings/math.lm2#L25706):**

  ```lm2
  math\linear\cglm\glmc_vec4_eq_eps(input_v input_val)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec4.h:257](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L257) · [vec4.c:339](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec4.c#L339)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_de05b05dd4737db1).

- [`math\linear\glmc_vec4_eqv`](../../docs/core_catalog/bindings/math.lm2#L14392)

  **Форма вызова [`glmc_vec4_eqv`](../../docs/core_catalog/bindings/math.lm2#L14392):**

  ```lm2
  math\linear\cglm\glmc_vec4_eqv(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec4.h:265](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L265) · [vec4.c:351](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec4.c#L351)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_753ce1edf96f2be2).

- [`math\linear\glmc_vec4_eqv_eps`](../../docs/core_catalog/bindings/math.lm2#L14398)

  **Форма вызова [`glmc_vec4_eqv_eps`](../../docs/core_catalog/bindings/math.lm2#L14398):**

  ```lm2
  math\linear\cglm\glmc_vec4_eqv_eps(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec4.h:269](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L269) · [vec4.c:357](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec4.c#L357)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3c0d13c571132bfa).

- [`math\linear\glmc_vec4_fill`](../../docs/core_catalog/bindings/math.lm2#L25716)

  **Форма вызова [`glmc_vec4_fill`](../../docs/core_catalog/bindings/math.lm2#L25716):**

  ```lm2
  math\linear\cglm\glmc_vec4_fill(input_v input_val)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec4.h:249](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L249) · [vec4.c:327](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec4.c#L327)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7ac50038683f8e7b).

- [`math\linear\glmc_vec4_floor`](../../docs/core_catalog/bindings/math.lm2#L14636)

  **Форма вызова [`glmc_vec4_floor`](../../docs/core_catalog/bindings/math.lm2#L14636):**

  ```lm2
  math\linear\cglm\glmc_vec4_floor(input_v input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec4.h:305](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L305) · [vec4.c:411](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec4.c#L411)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7ef7e7102f70738d).

- [`math\linear\glmc_vec4_fract`](../../docs/core_catalog/bindings/math.lm2#L14642)

  **Форма вызова [`glmc_vec4_fract`](../../docs/core_catalog/bindings/math.lm2#L14642):**

  ```lm2
  math\linear\cglm\glmc_vec4_fract(input_v input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec4.h:301](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L301) · [vec4.c:405](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec4.c#L405)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d05777e907140571).

- [`math\linear\glmc_vec4_hadd`](../../docs/core_catalog/bindings/math.lm2#L14827)

  **Форма вызова [`glmc_vec4_hadd`](../../docs/core_catalog/bindings/math.lm2#L14827):**

  ```lm2
  math\linear\cglm\glmc_vec4_hadd(input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec4.h:321](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L321) · [vec4.c:435](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec4.c#L435)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_383f8d715e9ae223).

- [`math\linear\glmc_vec4_isinf`](../../docs/core_catalog/bindings/math.lm2#L14797)

  **Форма вызова [`glmc_vec4_isinf`](../../docs/core_catalog/bindings/math.lm2#L14797):**

  ```lm2
  math\linear\cglm\glmc_vec4_isinf(input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec4.h:285](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L285) · [vec4.c:381](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec4.c#L381)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8e084092172a529c).

- [`math\linear\glmc_vec4_isnan`](../../docs/core_catalog/bindings/math.lm2#L14802)

  **Форма вызова [`glmc_vec4_isnan`](../../docs/core_catalog/bindings/math.lm2#L14802):**

  ```lm2
  math\linear\cglm\glmc_vec4_isnan(input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec4.h:281](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L281) · [vec4.c:375](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec4.c#L375)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e57b22321bd2fbda).

- [`math\linear\glmc_vec4_isvalid`](../../docs/core_catalog/bindings/math.lm2#L14807)

  **Форма вызова [`glmc_vec4_isvalid`](../../docs/core_catalog/bindings/math.lm2#L14807):**

  ```lm2
  math\linear\cglm\glmc_vec4_isvalid(input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec4.h:289](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L289) · [vec4.c:387](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec4.c#L387)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d60e330e61617168).

- [`math\linear\glmc_vec4_lerp`](../../docs/core_catalog/bindings/math.lm2#L25543)

  **Форма вызова [`glmc_vec4_lerp`](../../docs/core_catalog/bindings/math.lm2#L25543):**

  ```lm2
  math\linear\cglm\glmc_vec4_lerp(input_from input_to input_t input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec4.h:191](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L191) · [vec4.c:259](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec4.c#L259)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a5761f866583cb62).

- [`math\linear\glmc_vec4_lerpc`](../../docs/core_catalog/bindings/math.lm2#L25551)

  **Форма вызова [`glmc_vec4_lerpc`](../../docs/core_catalog/bindings/math.lm2#L25551):**

  ```lm2
  math\linear\cglm\glmc_vec4_lerpc(input_from input_to input_t input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec4.h:195](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L195) · [vec4.c:265](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec4.c#L265)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3580faa2788ad989).

- [`math\linear\glmc_vec4_make`](../../docs/core_catalog/bindings/math.lm2#L18254)

  **Форма вызова [`glmc_vec4_make`](../../docs/core_catalog/bindings/math.lm2#L18254):**

  ```lm2
  math\linear\cglm\glmc_vec4_make(input_src input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec4.h:329](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L329) · [vec4.c:447](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec4.c#L447)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_da30287bc14efbf0).

- [`math\linear\glmc_vec4_max`](../../docs/core_catalog/bindings/math.lm2#L14832)

  **Форма вызова [`glmc_vec4_max`](../../docs/core_catalog/bindings/math.lm2#L14832):**

  ```lm2
  math\linear\cglm\glmc_vec4_max(input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec4.h:273](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L273) · [vec4.c:363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec4.c#L363)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_35c9f5a8e265324c).

- [`math\linear\glmc_vec4_maxadd`](../../docs/core_catalog/bindings/math.lm2#L14164)

  **Форма вызова [`glmc_vec4_maxadd`](../../docs/core_catalog/bindings/math.lm2#L14164):**

  ```lm2
  math\linear\cglm\glmc_vec4_maxadd(input_a input_b input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec4.h:131](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L131) · [vec4.c:169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec4.c#L169)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_dedafefc066bc40f).

- [`math\linear\glmc_vec4_maxsub`](../../docs/core_catalog/bindings/math.lm2#L14171)

  **Форма вызова [`glmc_vec4_maxsub`](../../docs/core_catalog/bindings/math.lm2#L14171):**

  ```lm2
  math\linear\cglm\glmc_vec4_maxsub(input_a input_b input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec4.h:155](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L155) · [vec4.c:205](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec4.c#L205)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_89511c50fdec2535).

- [`math\linear\glmc_vec4_maxv`](../../docs/core_catalog/bindings/math.lm2#L14178)

  **Форма вызова [`glmc_vec4_maxv`](../../docs/core_catalog/bindings/math.lm2#L14178):**

  ```lm2
  math\linear\cglm\glmc_vec4_maxv(input_a input_b input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec4.h:179](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L179) · [vec4.c:241](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec4.c#L241)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_28ff990343845ef3).

- [`math\linear\glmc_vec4_min`](../../docs/core_catalog/bindings/math.lm2#L14837)

  **Форма вызова [`glmc_vec4_min`](../../docs/core_catalog/bindings/math.lm2#L14837):**

  ```lm2
  math\linear\cglm\glmc_vec4_min(input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec4.h:277](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L277) · [vec4.c:369](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec4.c#L369)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e9b62fdebe0beda5).

- [`math\linear\glmc_vec4_minadd`](../../docs/core_catalog/bindings/math.lm2#L14185)

  **Форма вызова [`glmc_vec4_minadd`](../../docs/core_catalog/bindings/math.lm2#L14185):**

  ```lm2
  math\linear\cglm\glmc_vec4_minadd(input_a input_b input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec4.h:135](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L135) · [vec4.c:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec4.c#L175)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3beffdc7eb6e4e12).

- [`math\linear\glmc_vec4_minsub`](../../docs/core_catalog/bindings/math.lm2#L14192)

  **Форма вызова [`glmc_vec4_minsub`](../../docs/core_catalog/bindings/math.lm2#L14192):**

  ```lm2
  math\linear\cglm\glmc_vec4_minsub(input_a input_b input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec4.h:159](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L159) · [vec4.c:211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec4.c#L211)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4b9d64131fcd64f3).

- [`math\linear\glmc_vec4_minv`](../../docs/core_catalog/bindings/math.lm2#L14199)

  **Форма вызова [`glmc_vec4_minv`](../../docs/core_catalog/bindings/math.lm2#L14199):**

  ```lm2
  math\linear\cglm\glmc_vec4_minv(input_a input_b input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec4.h:183](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L183) · [vec4.c:247](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec4.c#L247)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_13293f96e3f00005).

- [`math\linear\glmc_vec4_mix`](../../docs/core_catalog/bindings/math.lm2#L25559)

  **Форма вызова [`glmc_vec4_mix`](../../docs/core_catalog/bindings/math.lm2#L25559):**

  ```lm2
  math\linear\cglm\glmc_vec4_mix(input_from input_to input_t input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec4.h:199](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L199) · [vec4.h:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec4.h#L199)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0e7755162fbe26d7).

- [`math\linear\glmc_vec4_mixc`](../../docs/core_catalog/bindings/math.lm2#L25567)

  **Форма вызова [`glmc_vec4_mixc`](../../docs/core_catalog/bindings/math.lm2#L25567):**

  ```lm2
  math\linear\cglm\glmc_vec4_mixc(input_from input_to input_t input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec4.h:205](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L205) · [vec4.h:205](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/include/cglm/call/vec4.h#L205)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9daeeaef6d273018).

- [`math\linear\glmc_vec4_mods`](../../docs/core_catalog/bindings/math.lm2#L25805)

  **Форма вызова [`glmc_vec4_mods`](../../docs/core_catalog/bindings/math.lm2#L25805):**

  ```lm2
  math\linear\cglm\glmc_vec4_mods(input_v input_s input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec4.h:309](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L309) · [vec4.c:417](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec4.c#L417)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ec50f2ab641d64cb).

- [`math\linear\glmc_vec4_mul`](../../docs/core_catalog/bindings/math.lm2#L14474)

  **Форма вызова [`glmc_vec4_mul`](../../docs/core_catalog/bindings/math.lm2#L14474):**

  ```lm2
  math\linear\cglm\glmc_vec4_mul(input_a input_b input_d)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec4.h:95](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L95) · [vec4.c:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec4.c#L115)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ff313e58121f2b77).

- [`math\linear\glmc_vec4_muladd`](../../docs/core_catalog/bindings/math.lm2#L14206)

  **Форма вызова [`glmc_vec4_muladd`](../../docs/core_catalog/bindings/math.lm2#L14206):**

  ```lm2
  math\linear\cglm\glmc_vec4_muladd(input_a input_b input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec4.h:123](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L123) · [vec4.c:157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec4.c#L157)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_fa1221f6b1a4a580).

- [`math\linear\glmc_vec4_muladds`](../../docs/core_catalog/bindings/math.lm2#L25736)

  **Форма вызова [`glmc_vec4_muladds`](../../docs/core_catalog/bindings/math.lm2#L25736):**

  ```lm2
  math\linear\cglm\glmc_vec4_muladds(input_a input_s input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec4.h:127](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L127) · [vec4.c:163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec4.c#L163)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_fe7346e73a5dd8d9).

- [`math\linear\glmc_vec4_mulsub`](../../docs/core_catalog/bindings/math.lm2#L14213)

  **Форма вызова [`glmc_vec4_mulsub`](../../docs/core_catalog/bindings/math.lm2#L14213):**

  ```lm2
  math\linear\cglm\glmc_vec4_mulsub(input_a input_b input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec4.h:147](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L147) · [vec4.c:193](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec4.c#L193)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7170537208da2085).

- [`math\linear\glmc_vec4_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L25743)

  **Форма вызова [`glmc_vec4_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L25743):**

  ```lm2
  math\linear\cglm\glmc_vec4_mulsubs(input_a input_s input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec4.h:151](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L151) · [vec4.c:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec4.c#L199)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ee3531dbdafa897f).

- [`math\linear\glmc_vec4_mulv`](../../docs/core_catalog/bindings/math.lm2#L14482)

  доб.

  **Форма вызова [`glmc_vec4_mulv`](../../docs/core_catalog/bindings/math.lm2#L14482):**

  ```lm2
  math\linear\cglm\glmc_vec4_mulv(input_a input_b input_d)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec4.c:311](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/src/vec4.c#L311) · [vec4.h:237](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L237)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7b3d811911805cba).

- [`math\linear\glmc_vec4_negate`](../../docs/core_catalog/bindings/math.lm2#L14915)

  **Форма вызова [`glmc_vec4_negate`](../../docs/core_catalog/bindings/math.lm2#L14915):**

  ```lm2
  math\linear\cglm\glmc_vec4_negate(input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec4.h:163](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L163) · [vec4.c:217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec4.c#L217)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_062589d4f16cfa65).

- [`math\linear\glmc_vec4_negate_to`](../../docs/core_catalog/bindings/math.lm2#L14648)

  **Форма вызова [`glmc_vec4_negate_to`](../../docs/core_catalog/bindings/math.lm2#L14648):**

  ```lm2
  math\linear\cglm\glmc_vec4_negate_to(input_v input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec4.h:167](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L167) · [vec4.c:223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec4.c#L223)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c1d342b731dd817d).

- [`math\linear\glmc_vec4_norm`](../../docs/core_catalog/bindings/math.lm2#L14842)

  **Форма вызова [`glmc_vec4_norm`](../../docs/core_catalog/bindings/math.lm2#L14842):**

  ```lm2
  math\linear\cglm\glmc_vec4_norm(input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec4.h:55](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L55) · [vec4.c:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec4.c#L55)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8bf9eddad400e29a).

- [`math\linear\glmc_vec4_norm2`](../../docs/core_catalog/bindings/math.lm2#L14847)

  **Форма вызова [`glmc_vec4_norm2`](../../docs/core_catalog/bindings/math.lm2#L14847):**

  ```lm2
  math\linear\cglm\glmc_vec4_norm2(input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec4.h:59](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L59) · [vec4.c:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec4.c#L73)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_185c16506eb04bec).

- [`math\linear\glmc_vec4_norm_inf`](../../docs/core_catalog/bindings/math.lm2#L14852)

  **Форма вызова [`glmc_vec4_norm_inf`](../../docs/core_catalog/bindings/math.lm2#L14852):**

  ```lm2
  math\linear\cglm\glmc_vec4_norm_inf(input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec4.h:67](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L67) · [vec4.c:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec4.c#L85)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_fd6c26a8b2f52a89).

- [`math\linear\glmc_vec4_norm_one`](../../docs/core_catalog/bindings/math.lm2#L14857)

  **Форма вызова [`glmc_vec4_norm_one`](../../docs/core_catalog/bindings/math.lm2#L14857):**

  ```lm2
  math\linear\cglm\glmc_vec4_norm_one(input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec4.h:63](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L63) · [vec4.c:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec4.c#L79)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5c95d9efc60a1e33).

- [`math\linear\glmc_vec4_normalize`](../../docs/core_catalog/bindings/math.lm2#L14920)

  **Форма вызова [`glmc_vec4_normalize`](../../docs/core_catalog/bindings/math.lm2#L14920):**

  ```lm2
  math\linear\cglm\glmc_vec4_normalize(input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec4.h:75](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L75) · [vec4.c:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec4.c#L67)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e2bd0d138650146d).

- [`math\linear\glmc_vec4_normalize_to`](../../docs/core_catalog/bindings/math.lm2#L14654)

  **Форма вызова [`glmc_vec4_normalize_to`](../../docs/core_catalog/bindings/math.lm2#L14654):**

  ```lm2
  math\linear\cglm\glmc_vec4_normalize_to(input_v input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec4.h:71](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L71) · [vec4.c:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec4.c#L61)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_bd7bb17ff8a315d9).

- [`math\linear\glmc_vec4_one`](../../docs/core_catalog/bindings/math.lm2#L14925)

  **Форма вызова [`glmc_vec4_one`](../../docs/core_catalog/bindings/math.lm2#L14925):**

  ```lm2
  math\linear\cglm\glmc_vec4_one(input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec4.h:35](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L35) · [vec4.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec4.c#L25)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_10a25949cc0b395b).

- [`math\linear\glmc_vec4_print`](../../docs/core_catalog/bindings/math.lm2#L25416)

  **Форма вызова [`glmc_vec4_print`](../../docs/core_catalog/bindings/math.lm2#L25416):**

  ```lm2
  math\linear\cglm\glmc_vec4_print(input_vec input_ostream)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [io.h:30](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/io.h#L30)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_01817173fa9dc0d3).

- [`math\linear\glmc_vec4_reflect`](../../docs/core_catalog/bindings/math.lm2#L14747)

  **Форма вызова [`glmc_vec4_reflect`](../../docs/core_catalog/bindings/math.lm2#L14747):**

  ```lm2
  math\linear\cglm\glmc_vec4_reflect(input_v input_n input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec4.h:333](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L333) · [vec4.c:453](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec4.c#L453)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5a065f13e1bd52d5).

- [`math\linear\glmc_vec4_refract`](../../docs/core_catalog/bindings/math.lm2#L25669)

  **Форма вызова [`glmc_vec4_refract`](../../docs/core_catalog/bindings/math.lm2#L25669):**

  ```lm2
  math\linear\cglm\glmc_vec4_refract(input_v input_n input_eta input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec4.h:337](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L337) · [vec4.c:459](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec4.c#L459)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_579c21bfb3b70999).

- [`math\linear\glmc_vec4_scale`](../../docs/core_catalog/bindings/math.lm2#L25812)

  **Форма вызова [`glmc_vec4_scale`](../../docs/core_catalog/bindings/math.lm2#L25812):**

  ```lm2
  math\linear\cglm\glmc_vec4_scale(input_v input_s input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec4.h:99](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L99) · [vec4.c:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec4.c#L121)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4e2ab882f79caca6).

- [`math\linear\glmc_vec4_scale_as`](../../docs/core_catalog/bindings/math.lm2#L25819)

  **Форма вызова [`glmc_vec4_scale_as`](../../docs/core_catalog/bindings/math.lm2#L25819):**

  ```lm2
  math\linear\cglm\glmc_vec4_scale_as(input_v input_s input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec4.h:103](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L103) · [vec4.c:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec4.c#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e1686c00d6674e51).

- [`math\linear\glmc_vec4_sign`](../../docs/core_catalog/bindings/math.lm2#L14660)

  **Форма вызова [`glmc_vec4_sign`](../../docs/core_catalog/bindings/math.lm2#L14660):**

  ```lm2
  math\linear\cglm\glmc_vec4_sign(input_v input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec4.h:293](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L293) · [vec4.c:393](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec4.c#L393)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_97709c87fb4bc107).

- [`math\linear\glmc_vec4_smoothinterp`](../../docs/core_catalog/bindings/math.lm2#L25575)

  **Форма вызова [`glmc_vec4_smoothinterp`](../../docs/core_catalog/bindings/math.lm2#L25575):**

  ```lm2
  math\linear\cglm\glmc_vec4_smoothinterp(input_from input_to input_t input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec4.h:223](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L223) · [vec4.c:289](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec4.c#L289)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a4b49599ccaa9800).

- [`math\linear\glmc_vec4_smoothinterpc`](../../docs/core_catalog/bindings/math.lm2#L25583)

  **Форма вызова [`glmc_vec4_smoothinterpc`](../../docs/core_catalog/bindings/math.lm2#L25583):**

  ```lm2
  math\linear\cglm\glmc_vec4_smoothinterpc(input_from input_to input_t input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec4.h:227](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L227) · [vec4.c:295](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec4.c#L295)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_20561a6fb5eb230f).

- [`math\linear\glmc_vec4_smoothstep`](../../docs/core_catalog/bindings/math.lm2#L14496)

  **Форма вызова [`glmc_vec4_smoothstep`](../../docs/core_catalog/bindings/math.lm2#L14496):**

  ```lm2
  math\linear\cglm\glmc_vec4_smoothstep(input_edge0 input_edge1 input_x input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec4.h:219](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L219) · [vec4.c:283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec4.c#L283)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1641ef5cb9b02d10).

- [`math\linear\glmc_vec4_smoothstep_uni`](../../docs/core_catalog/bindings/math.lm2#L27137)

  **Форма вызова [`glmc_vec4_smoothstep_uni`](../../docs/core_catalog/bindings/math.lm2#L27137):**

  ```lm2
  math\linear\cglm\glmc_vec4_smoothstep_uni(input_edge0 input_edge1 input_x input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec4.h:215](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L215) · [vec4.c:277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec4.c#L277)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d50d945646880e16).

- [`math\linear\glmc_vec4_sqrt`](../../docs/core_catalog/bindings/math.lm2#L14666)

  **Форма вызова [`glmc_vec4_sqrt`](../../docs/core_catalog/bindings/math.lm2#L14666):**

  ```lm2
  math\linear\cglm\glmc_vec4_sqrt(input_v input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec4.h:325](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L325) · [vec4.c:441](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec4.c#L441)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b810d97b29be37d3).

- [`math\linear\glmc_vec4_step`](../../docs/core_catalog/bindings/math.lm2#L14517)

  **Форма вызова [`glmc_vec4_step`](../../docs/core_catalog/bindings/math.lm2#L14517):**

  ```lm2
  math\linear\cglm\glmc_vec4_step(input_edge input_x input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec4.h:211](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L211) · [vec4.c:271](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec4.c#L271)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4657ec759c1b2d8b).

- [`math\linear\glmc_vec4_stepr`](../../docs/core_catalog/bindings/math.lm2#L25771)

  **Форма вызова [`glmc_vec4_stepr`](../../docs/core_catalog/bindings/math.lm2#L25771):**

  ```lm2
  math\linear\cglm\glmc_vec4_stepr(input_edge input_x input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec4.h:317](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L317) · [vec4.c:429](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec4.c#L429)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a55f284599e472cf).

- [`math\linear\glmc_vec4_steps`](../../docs/core_catalog/bindings/math.lm2#L26979)

  **Форма вызова [`glmc_vec4_steps`](../../docs/core_catalog/bindings/math.lm2#L26979):**

  ```lm2
  math\linear\cglm\glmc_vec4_steps(input_edge input_x input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec4.h:313](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L313) · [vec4.c:423](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec4.c#L423)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_31b299ade369b05f).

- [`math\linear\glmc_vec4_sub`](../../docs/core_catalog/bindings/math.lm2#L14220)

  **Форма вызова [`glmc_vec4_sub`](../../docs/core_catalog/bindings/math.lm2#L14220):**

  ```lm2
  math\linear\cglm\glmc_vec4_sub(input_a input_b input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec4.h:87](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L87) · [vec4.c:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec4.c#L103)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_06647fe36487f62e).

- [`math\linear\glmc_vec4_subadd`](../../docs/core_catalog/bindings/math.lm2#L14227)

  **Форма вызова [`glmc_vec4_subadd`](../../docs/core_catalog/bindings/math.lm2#L14227):**

  ```lm2
  math\linear\cglm\glmc_vec4_subadd(input_a input_b input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec4.h:119](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L119) · [vec4.c:151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec4.c#L151)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a0e3bd7d530605da).

- [`math\linear\glmc_vec4_subs`](../../docs/core_catalog/bindings/math.lm2#L25826)

  **Форма вызова [`glmc_vec4_subs`](../../docs/core_catalog/bindings/math.lm2#L25826):**

  ```lm2
  math\linear\cglm\glmc_vec4_subs(input_v input_s input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec4.h:91](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L91) · [vec4.c:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec4.c#L109)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_263acc641d3bf3ca).

- [`math\linear\glmc_vec4_subsub`](../../docs/core_catalog/bindings/math.lm2#L14234)

  **Форма вызова [`glmc_vec4_subsub`](../../docs/core_catalog/bindings/math.lm2#L14234):**

  ```lm2
  math\linear\cglm\glmc_vec4_subsub(input_a input_b input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec4.h:139](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L139) · [vec4.c:181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec4.c#L181)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_cab26d2e4f219397).

- [`math\linear\glmc_vec4_swap`](../../docs/core_catalog/bindings/math.lm2#L14455)

  **Форма вызова [`glmc_vec4_swap`](../../docs/core_catalog/bindings/math.lm2#L14455):**

  ```lm2
  math\linear\cglm\glmc_vec4_swap(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec4.h:341](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L341) · [vec4.c:465](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec4.c#L465)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_821563afe1916533).

- [`math\linear\glmc_vec4_swizzle`](../../docs/core_catalog/bindings/math.lm2#L25908)

  **Форма вызова [`glmc_vec4_swizzle`](../../docs/core_catalog/bindings/math.lm2#L25908):**

  ```lm2
  math\linear\cglm\glmc_vec4_swizzle(input_v input_mask input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec4.h:235](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L235) · [vec4.c:307](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec4.c#L307)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_490d4bc32a314fc3).

- [`math\linear\glmc_vec4_ucopy`](../../docs/core_catalog/bindings/math.lm2#L14672)

  **Форма вызова [`glmc_vec4_ucopy`](../../docs/core_catalog/bindings/math.lm2#L14672):**

  ```lm2
  math\linear\cglm\glmc_vec4_ucopy(input_v input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec4.h:47](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L47) · [vec4.c:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec4.c#L43)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a0ebfb9678c0f564).

- [`math\linear\glmc_vec4_zero`](../../docs/core_catalog/bindings/math.lm2#L14930)

  **Форма вызова [`glmc_vec4_zero`](../../docs/core_catalog/bindings/math.lm2#L14930):**

  ```lm2
  math\linear\cglm\glmc_vec4_zero(input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec4.h:31](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/vec4.h#L31) · [vec4.c:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/vec4.c#L19)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0f72216fc6f39b60).

- [`math\linear\glms_perlin_vec4`](../../docs/core_catalog/bindings/math.lm2#L15158)

  Классический шум Перлина

  **Результат:** значение шума Перлина

  **Форма вызова [`glms_perlin_vec4`](../../docs/core_catalog/bindings/math.lm2#L15158):**

  ```lm2
  math\linear\cglm\glms_perlin_vec4(input_point)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [noise.h:21](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/noise.h#L21) · [noise.h:29](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/noise.h#L29)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_47e0082feda965bf).

- [`math\linear\glms_plane_normalize`](../../docs/core_catalog/bindings/math.lm2#L15147)

  нормализует самолет

  **Результат:** нормализованная плоскость

  **Форма вызова [`glms_plane_normalize`](../../docs/core_catalog/bindings/math.lm2#L15147):**

  ```lm2
  math\linear\cglm\glms_plane_normalize(input_plane)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [plane.h:27](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/plane.h#L27) · [plane.h:35](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/plane.h#L35)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d4960171311af15a).

<a id="family-iv2"></a>
### Целочисленные векторы из двух компонентов

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b`, `v`, `src` | Входные векторы из 2 целочисленных компонентов (`ivec2`); массивная форма `clamp` меняет его на месте, `glms_*` возвращает значение. |
| `dest` | Результат записывается в этот вектор; накопительные формы `addadd`, `muladd` используют и его прежнее значение. У `glms_*` вектор-структура возвращается значением. |
| `s`, `val`, `minVal`, `maxVal` | Скаляр для арифметики или заполнения; `minVal`/`maxVal` (либо `minval`/`maxval`) ограничивают каждый компонент. |
| `dst`, `len` | `pack`/`unpack` преобразуют `len` векторов между массивами и структурами, записывая `dst`; `mask` выбирает компоненты для `swizzle`. |

- [`math\linear\glms_ivec2`](../../docs/core_catalog/bindings/math.lm2#L9540)

  инициализировать ivec2, используя ivec3 или ivec4

  **Результат:** пункт назначения

  **Форма вызова [`glms_ivec2`](../../docs/core_catalog/bindings/math.lm2#L9540):**

  ```lm2
  math\linear\cglm\glms_ivec2(input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ivec2.h:74](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec2.h#L74) · [ivec2.h:82](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec2.h#L82)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_813038b6eb65600d).

- [`math\linear\glms_ivec2_`](../../docs/core_catalog/bindings/math.lm2#L11396)

  упаковать array ivec2 в array ivec2s

  **Форма вызова [`glms_ivec2_`](../../docs/core_catalog/bindings/math.lm2#L11396):**

  ```lm2
  math\linear\cglm\glms_ivec2_(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ivec2.h:88](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec2.h#L88) · [ivec2.h:97](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec2.h#L97)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_438349d0c6cb00f8).

- [`math\linear\glms_ivec2_abs`](../../docs/core_catalog/bindings/math.lm2#L8398)

  **Форма вызова [`glms_ivec2_abs`](../../docs/core_catalog/bindings/math.lm2#L8398):**

  ```lm2
  math\linear\cglm\glms_ivec2_abs(input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ivec2.h:702](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec2.h#L702)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_80ad61ca3ee96454).

- [`math\linear\glms_ivec2_add`](../../docs/core_catalog/bindings/math.lm2#L8308)

  **Форма вызова [`glms_ivec2_add`](../../docs/core_catalog/bindings/math.lm2#L8308):**

  ```lm2
  math\linear\cglm\glms_ivec2_add(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ivec2.h:187](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec2.h#L187)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_56ec08dd59e2946b).

- [`math\linear\glms_ivec2_addadd`](../../docs/core_catalog/bindings/math.lm2#L8234)

  **Форма вызова [`glms_ivec2_addadd`](../../docs/core_catalog/bindings/math.lm2#L8234):**

  ```lm2
  math\linear\cglm\glms_ivec2_addadd(input_a input_b input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ivec2.h:325](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec2.h#L325)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1a6020b99d6f3833).

- [`math\linear\glms_ivec2_addadds`](../../docs/core_catalog/bindings/math.lm2#L17085)

  **Форма вызова [`glms_ivec2_addadds`](../../docs/core_catalog/bindings/math.lm2#L17085):**

  ```lm2
  math\linear\cglm\glms_ivec2_addadds(input_a input_s input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ivec2.h:342](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec2.h#L342)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ec51f6bc7a165ca5).

- [`math\linear\glms_ivec2_adds`](../../docs/core_catalog/bindings/math.lm2#L17053)

  **Форма вызова [`glms_ivec2_adds`](../../docs/core_catalog/bindings/math.lm2#L17053):**

  ```lm2
  math\linear\cglm\glms_ivec2_adds(input_v input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ivec2.h:202](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec2.h#L202)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2ec57a150c8401d9).

- [`math\linear\glms_ivec2_addsub`](../../docs/core_catalog/bindings/math.lm2#L8241)

  **Форма вызова [`glms_ivec2_addsub`](../../docs/core_catalog/bindings/math.lm2#L8241):**

  ```lm2
  math\linear\cglm\glms_ivec2_addsub(input_a input_b input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ivec2.h:495](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec2.h#L495)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5857271aa4084c5e).

- [`math\linear\glms_ivec2_addsubs`](../../docs/core_catalog/bindings/math.lm2#L17092)

  **Форма вызова [`glms_ivec2_addsubs`](../../docs/core_catalog/bindings/math.lm2#L17092):**

  ```lm2
  math\linear\cglm\glms_ivec2_addsubs(input_a input_s input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ivec2.h:512](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec2.h#L512)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1097ab0ae85b3c2b).

- [`math\linear\glms_ivec2_clamp`](../../docs/core_catalog/bindings/math.lm2#L17134)

  **Форма вызова [`glms_ivec2_clamp`](../../docs/core_catalog/bindings/math.lm2#L17134):**

  ```lm2
  math\linear\cglm\glms_ivec2_clamp(input_v input_minVal input_maxVal)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ivec2.h:689](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec2.h#L689)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9af7ebd3e4a4442b).

- [`math\linear\glms_ivec2_cross`](../../docs/core_catalog/bindings/math.lm2#L8377)

  **Форма вызова [`glms_ivec2_cross`](../../docs/core_catalog/bindings/math.lm2#L8377):**

  ```lm2
  math\linear\cglm\glms_ivec2_cross(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ivec2.h:174](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec2.h#L174)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_bede2ee9c3fc43b2).

- [`math\linear\glms_ivec2_distance`](../../docs/core_catalog/bindings/math.lm2#L8366)

  **Форма вызова [`glms_ivec2_distance`](../../docs/core_catalog/bindings/math.lm2#L8366):**

  ```lm2
  math\linear\cglm\glms_ivec2_distance(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ivec2.h:607](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec2.h#L607)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b72871360feb2e70).

- [`math\linear\glms_ivec2_distance2`](../../docs/core_catalog/bindings/math.lm2#L8383)

  **Форма вызова [`glms_ivec2_distance2`](../../docs/core_catalog/bindings/math.lm2#L8383):**

  ```lm2
  math\linear\cglm\glms_ivec2_distance2(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ivec2.h:594](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec2.h#L594)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e2c6ef968e5a03f9).

- [`math\linear\glms_ivec2_div`](../../docs/core_catalog/bindings/math.lm2#L8314)

  **Форма вызова [`glms_ivec2_div`](../../docs/core_catalog/bindings/math.lm2#L8314):**

  ```lm2
  math\linear\cglm\glms_ivec2_div(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ivec2.h:277](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec2.h#L277)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_dd3dafd4f19f5b2c).

- [`math\linear\glms_ivec2_divs`](../../docs/core_catalog/bindings/math.lm2#L17059)

  **Форма вызова [`glms_ivec2_divs`](../../docs/core_catalog/bindings/math.lm2#L17059):**

  ```lm2
  math\linear\cglm\glms_ivec2_divs(input_v input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ivec2.h:292](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec2.h#L292)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6ed968fd0e2b526d).

- [`math\linear\glms_ivec2_dot`](../../docs/core_catalog/bindings/math.lm2#L8389)

  **Форма вызова [`glms_ivec2_dot`](../../docs/core_catalog/bindings/math.lm2#L8389):**

  ```lm2
  math\linear\cglm\glms_ivec2_dot(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ivec2.h:158](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec2.h#L158)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f0ebe09f10f19729).

- [`math\linear\glms_ivec2_eq`](../../docs/core_catalog/bindings/math.lm2#L17042)

  **Форма вызова [`glms_ivec2_eq`](../../docs/core_catalog/bindings/math.lm2#L17042):**

  ```lm2
  math\linear\cglm\glms_ivec2_eq(input_v input_val)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ivec2.h:633](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec2.h#L633)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_42fef36fe882a07a).

- [`math\linear\glms_ivec2_eqv`](../../docs/core_catalog/bindings/math.lm2#L8355)

  **Форма вызова [`glms_ivec2_eqv`](../../docs/core_catalog/bindings/math.lm2#L8355):**

  ```lm2
  math\linear\cglm\glms_ivec2_eqv(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ivec2.h:645](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec2.h#L645)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1b74f1f7b61daa4b).

- [`math\linear\glms_ivec2_fill`](../../docs/core_catalog/bindings/math.lm2#L16776)

  **Форма вызова [`glms_ivec2_fill`](../../docs/core_catalog/bindings/math.lm2#L16776):**

  ```lm2
  math\linear\cglm\glms_ivec2_fill(input_val)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ivec2.h:619](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec2.h#L619)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_25e9cd32caf94178).

- [`math\linear\glms_ivec2_maxadd`](../../docs/core_catalog/bindings/math.lm2#L8248)

  **Форма вызова [`glms_ivec2_maxadd`](../../docs/core_catalog/bindings/math.lm2#L8248):**

  ```lm2
  math\linear\cglm\glms_ivec2_maxadd(input_a input_b input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ivec2.h:427](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec2.h#L427)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_87d4bd8eba2bde78).

- [`math\linear\glms_ivec2_maxsub`](../../docs/core_catalog/bindings/math.lm2#L8255)

  **Форма вызова [`glms_ivec2_maxsub`](../../docs/core_catalog/bindings/math.lm2#L8255):**

  ```lm2
  math\linear\cglm\glms_ivec2_maxsub(input_a input_b input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ivec2.h:563](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec2.h#L563)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b5efd8d7508cd50d).

- [`math\linear\glms_ivec2_maxv`](../../docs/core_catalog/bindings/math.lm2#L8320)

  **Форма вызова [`glms_ivec2_maxv`](../../docs/core_catalog/bindings/math.lm2#L8320):**

  ```lm2
  math\linear\cglm\glms_ivec2_maxv(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ivec2.h:658](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec2.h#L658)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9933cc105e534c89).

- [`math\linear\glms_ivec2_minadd`](../../docs/core_catalog/bindings/math.lm2#L8262)

  **Форма вызова [`glms_ivec2_minadd`](../../docs/core_catalog/bindings/math.lm2#L8262):**

  ```lm2
  math\linear\cglm\glms_ivec2_minadd(input_a input_b input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ivec2.h:444](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec2.h#L444)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e6041d2b90cf8799).

- [`math\linear\glms_ivec2_minsub`](../../docs/core_catalog/bindings/math.lm2#L8269)

  **Форма вызова [`glms_ivec2_minsub`](../../docs/core_catalog/bindings/math.lm2#L8269):**

  ```lm2
  math\linear\cglm\glms_ivec2_minsub(input_a input_b input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ivec2.h:580](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec2.h#L580)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_64e615ff072a4287).

- [`math\linear\glms_ivec2_minv`](../../docs/core_catalog/bindings/math.lm2#L8326)

  **Форма вызова [`glms_ivec2_minv`](../../docs/core_catalog/bindings/math.lm2#L8326):**

  ```lm2
  math\linear\cglm\glms_ivec2_minv(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ivec2.h:673](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec2.h#L673)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1f7dc9b1bc8014b4).

- [`math\linear\glms_ivec2_mod`](../../docs/core_catalog/bindings/math.lm2#L8332)

  **Форма вызова [`glms_ivec2_mod`](../../docs/core_catalog/bindings/math.lm2#L8332):**

  ```lm2
  math\linear\cglm\glms_ivec2_mod(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ivec2.h:307](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec2.h#L307)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2f18fe755afcf5de).

- [`math\linear\glms_ivec2_mul`](../../docs/core_catalog/bindings/math.lm2#L8338)

  **Форма вызова [`glms_ivec2_mul`](../../docs/core_catalog/bindings/math.lm2#L8338):**

  ```lm2
  math\linear\cglm\glms_ivec2_mul(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ivec2.h:247](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec2.h#L247)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d653bb9bead227d7).

- [`math\linear\glms_ivec2_muladd`](../../docs/core_catalog/bindings/math.lm2#L8276)

  **Форма вызова [`glms_ivec2_muladd`](../../docs/core_catalog/bindings/math.lm2#L8276):**

  ```lm2
  math\linear\cglm\glms_ivec2_muladd(input_a input_b input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ivec2.h:393](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec2.h#L393)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_554701327206b5ca).

- [`math\linear\glms_ivec2_muladds`](../../docs/core_catalog/bindings/math.lm2#L17099)

  **Форма вызова [`glms_ivec2_muladds`](../../docs/core_catalog/bindings/math.lm2#L17099):**

  ```lm2
  math\linear\cglm\glms_ivec2_muladds(input_a input_s input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ivec2.h:410](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec2.h#L410)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_344f8d81e329f6fd).

- [`math\linear\glms_ivec2_mulsub`](../../docs/core_catalog/bindings/math.lm2#L8283)

  **Форма вызова [`glms_ivec2_mulsub`](../../docs/core_catalog/bindings/math.lm2#L8283):**

  ```lm2
  math\linear\cglm\glms_ivec2_mulsub(input_a input_b input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ivec2.h:529](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec2.h#L529)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_35990844016726f0).

- [`math\linear\glms_ivec2_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L17106)

  **Форма вызова [`glms_ivec2_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L17106):**

  ```lm2
  math\linear\cglm\glms_ivec2_mulsubs(input_a input_s input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ivec2.h:546](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec2.h#L546)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8c51273c80bbc65f).

- [`math\linear\glms_ivec2_one`](../../docs/core_catalog/bindings/math.lm2#L27639)

  **Форма вызова [`glms_ivec2_one`](../../docs/core_catalog/bindings/math.lm2#L27639):**

  ```lm2
  math\linear\cglm\glms_ivec2_one()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [ivec2.h:142](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec2.h#L142)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d213acac722be01f).

- [`math\linear\glms_ivec2_pack`](../../docs/core_catalog/bindings/math.lm2#L17873)

  **Форма вызова [`glms_ivec2_pack`](../../docs/core_catalog/bindings/math.lm2#L17873):**

  ```lm2
  math\linear\cglm\glms_ivec2_pack(input_dst input_src input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ivec2.h:97](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec2.h#L97)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c70859e2783ae367).

- [`math\linear\glms_ivec2_print`](../../docs/core_catalog/bindings/math.lm2#L17030)

  **Форма вызова [`glms_ivec2_print`](../../docs/core_catalog/bindings/math.lm2#L17030):**

  ```lm2
  math\linear\cglm\glms_ivec2_print(input_vec input_ostream)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [io.h:84](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/io.h#L84)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0605bcb56a5f5514).

- [`math\linear\glms_ivec2_scale`](../../docs/core_catalog/bindings/math.lm2#L17065)

  **Форма вызова [`glms_ivec2_scale`](../../docs/core_catalog/bindings/math.lm2#L17065):**

  ```lm2
  math\linear\cglm\glms_ivec2_scale(input_v input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ivec2.h:262](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec2.h#L262)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d4e2ae255f58110e).

- [`math\linear\glms_ivec2_sub`](../../docs/core_catalog/bindings/math.lm2#L8344)

  **Форма вызова [`glms_ivec2_sub`](../../docs/core_catalog/bindings/math.lm2#L8344):**

  ```lm2
  math\linear\cglm\glms_ivec2_sub(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ivec2.h:217](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec2.h#L217)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c08ae1e3b47f41d8).

- [`math\linear\glms_ivec2_subadd`](../../docs/core_catalog/bindings/math.lm2#L8290)

  **Форма вызова [`glms_ivec2_subadd`](../../docs/core_catalog/bindings/math.lm2#L8290):**

  ```lm2
  math\linear\cglm\glms_ivec2_subadd(input_a input_b input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ivec2.h:359](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec2.h#L359)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ee932213ebff2538).

- [`math\linear\glms_ivec2_subadds`](../../docs/core_catalog/bindings/math.lm2#L17113)

  **Форма вызова [`glms_ivec2_subadds`](../../docs/core_catalog/bindings/math.lm2#L17113):**

  ```lm2
  math\linear\cglm\glms_ivec2_subadds(input_a input_s input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ivec2.h:376](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec2.h#L376)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b232892dcb172a24).

- [`math\linear\glms_ivec2_subs`](../../docs/core_catalog/bindings/math.lm2#L17071)

  **Форма вызова [`glms_ivec2_subs`](../../docs/core_catalog/bindings/math.lm2#L17071):**

  ```lm2
  math\linear\cglm\glms_ivec2_subs(input_v input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ivec2.h:232](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec2.h#L232)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_dccaf2880f1b2e79).

- [`math\linear\glms_ivec2_subsub`](../../docs/core_catalog/bindings/math.lm2#L8297)

  **Форма вызова [`glms_ivec2_subsub`](../../docs/core_catalog/bindings/math.lm2#L8297):**

  ```lm2
  math\linear\cglm\glms_ivec2_subsub(input_a input_b input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ivec2.h:461](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec2.h#L461)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_28e0babb24f63b57).

- [`math\linear\glms_ivec2_subsubs`](../../docs/core_catalog/bindings/math.lm2#L17120)

  **Форма вызова [`glms_ivec2_subsubs`](../../docs/core_catalog/bindings/math.lm2#L17120):**

  ```lm2
  math\linear\cglm\glms_ivec2_subsubs(input_a input_s input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ivec2.h:478](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec2.h#L478)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4fe30fc36881df5c).

- [`math\linear\glms_ivec2_unpack`](../../docs/core_catalog/bindings/math.lm2#L17860)

  **Форма вызова [`glms_ivec2_unpack`](../../docs/core_catalog/bindings/math.lm2#L17860):**

  ```lm2
  math\linear\cglm\glms_ivec2_unpack(input_dst input_src input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ivec2.h:114](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec2.h#L114)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8544584ac4ec0cfa).

- [`math\linear\glms_ivec2_zero`](../../docs/core_catalog/bindings/math.lm2#L27644)

  **Форма вызова [`glms_ivec2_zero`](../../docs/core_catalog/bindings/math.lm2#L27644):**

  ```lm2
  math\linear\cglm\glms_ivec2_zero()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [ivec2.h:129](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec2.h#L129)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e98b27b83d933802).

<a id="family-iv3"></a>
### Целочисленные векторы из трёх компонентов

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b`, `v`, `src` | Входные векторы из 3 целочисленных компонентов (`ivec3`); массивная форма `clamp` меняет его на месте, `glms_*` возвращает значение. |
| `dest` | Результат записывается в этот вектор; накопительные формы `addadd`, `muladd` используют и его прежнее значение. У `glms_*` вектор-структура возвращается значением. |
| `s`, `val`, `minVal`, `maxVal` | Скаляр для арифметики или заполнения; `minVal`/`maxVal` (либо `minval`/`maxval`) ограничивают каждый компонент. |
| `dst`, `len` | `pack`/`unpack` преобразуют `len` векторов между массивами и структурами, записывая `dst`; `mask` выбирает компоненты для `swizzle`. |

- [`math\linear\glms_ivec3`](../../docs/core_catalog/bindings/math.lm2#L9489)

  инициализировать ivec3 с помощью ivec4

  **Результат:** пункт назначения

  **Форма вызова [`glms_ivec3`](../../docs/core_catalog/bindings/math.lm2#L9489):**

  ```lm2
  math\linear\cglm\glms_ivec3(input_v4)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ivec3.h:74](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec3.h#L74) · [ivec3.h:82](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec3.h#L82)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ccc0ce92f63c0623).

- [`math\linear\glms_ivec3_`](../../docs/core_catalog/bindings/math.lm2#L11402)

  Упаковать array ivec3 в array ivec3s.

  **Форма вызова [`glms_ivec3_`](../../docs/core_catalog/bindings/math.lm2#L11402):**

  ```lm2
  math\linear\cglm\glms_ivec3_(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ivec3.h:88](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec3.h#L88) · [ivec3.h:97](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec3.h#L97)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8de817da840f6000).

- [`math\linear\glms_ivec3_abs`](../../docs/core_catalog/bindings/math.lm2#L8993)

  **Форма вызова [`glms_ivec3_abs`](../../docs/core_catalog/bindings/math.lm2#L8993):**

  ```lm2
  math\linear\cglm\glms_ivec3_abs(input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ivec3.h:719](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec3.h#L719)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_504ae1572969a5f4).

- [`math\linear\glms_ivec3_add`](../../docs/core_catalog/bindings/math.lm2#L8909)

  **Форма вызова [`glms_ivec3_add`](../../docs/core_catalog/bindings/math.lm2#L8909):**

  ```lm2
  math\linear\cglm\glms_ivec3_add(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ivec3.h:202](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec3.h#L202)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_63eb0a3163da92bb).

- [`math\linear\glms_ivec3_addadd`](../../docs/core_catalog/bindings/math.lm2#L8835)

  **Форма вызова [`glms_ivec3_addadd`](../../docs/core_catalog/bindings/math.lm2#L8835):**

  ```lm2
  math\linear\cglm\glms_ivec3_addadd(input_a input_b input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ivec3.h:342](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec3.h#L342)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6e224b8a6c612d92).

- [`math\linear\glms_ivec3_addadds`](../../docs/core_catalog/bindings/math.lm2#L17468)

  **Форма вызова [`glms_ivec3_addadds`](../../docs/core_catalog/bindings/math.lm2#L17468):**

  ```lm2
  math\linear\cglm\glms_ivec3_addadds(input_a input_s input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ivec3.h:359](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec3.h#L359)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6e21e9df2e29dc43).

- [`math\linear\glms_ivec3_adds`](../../docs/core_catalog/bindings/math.lm2#L17436)

  **Форма вызова [`glms_ivec3_adds`](../../docs/core_catalog/bindings/math.lm2#L17436):**

  ```lm2
  math\linear\cglm\glms_ivec3_adds(input_v input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ivec3.h:217](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec3.h#L217)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_68a2e7bdbaeb90b7).

- [`math\linear\glms_ivec3_addsub`](../../docs/core_catalog/bindings/math.lm2#L8842)

  **Форма вызова [`glms_ivec3_addsub`](../../docs/core_catalog/bindings/math.lm2#L8842):**

  ```lm2
  math\linear\cglm\glms_ivec3_addsub(input_a input_b input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ivec3.h:512](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec3.h#L512)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0df256a5b224574a).

- [`math\linear\glms_ivec3_addsubs`](../../docs/core_catalog/bindings/math.lm2#L17475)

  **Форма вызова [`glms_ivec3_addsubs`](../../docs/core_catalog/bindings/math.lm2#L17475):**

  ```lm2
  math\linear\cglm\glms_ivec3_addsubs(input_a input_s input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ivec3.h:529](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec3.h#L529)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_60f1214e5fd89ef8).

- [`math\linear\glms_ivec3_clamp`](../../docs/core_catalog/bindings/math.lm2#L17517)

  **Форма вызова [`glms_ivec3_clamp`](../../docs/core_catalog/bindings/math.lm2#L17517):**

  ```lm2
  math\linear\cglm\glms_ivec3_clamp(input_v input_minVal input_maxVal)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ivec3.h:706](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec3.h#L706)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_dbe01074bbeb0b9c).

- [`math\linear\glms_ivec3_distance`](../../docs/core_catalog/bindings/math.lm2#L8967)

  **Форма вызова [`glms_ivec3_distance`](../../docs/core_catalog/bindings/math.lm2#L8967):**

  ```lm2
  math\linear\cglm\glms_ivec3_distance(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ivec3.h:624](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec3.h#L624)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ec3a17f8aef0550b).

- [`math\linear\glms_ivec3_distance2`](../../docs/core_catalog/bindings/math.lm2#L8978)

  **Форма вызова [`glms_ivec3_distance2`](../../docs/core_catalog/bindings/math.lm2#L8978):**

  ```lm2
  math\linear\cglm\glms_ivec3_distance2(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ivec3.h:611](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec3.h#L611)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_574749e61a2a09e2).

- [`math\linear\glms_ivec3_div`](../../docs/core_catalog/bindings/math.lm2#L8915)

  **Форма вызова [`glms_ivec3_div`](../../docs/core_catalog/bindings/math.lm2#L8915):**

  ```lm2
  math\linear\cglm\glms_ivec3_div(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ivec3.h:292](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec3.h#L292)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b9396b5089d9d1c8).

- [`math\linear\glms_ivec3_divs`](../../docs/core_catalog/bindings/math.lm2#L17442)

  **Форма вызова [`glms_ivec3_divs`](../../docs/core_catalog/bindings/math.lm2#L17442):**

  ```lm2
  math\linear\cglm\glms_ivec3_divs(input_v input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ivec3.h:307](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec3.h#L307)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ebfa8d3e8ac5656a).

- [`math\linear\glms_ivec3_dot`](../../docs/core_catalog/bindings/math.lm2#L8984)

  **Форма вызова [`glms_ivec3_dot`](../../docs/core_catalog/bindings/math.lm2#L8984):**

  ```lm2
  math\linear\cglm\glms_ivec3_dot(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ivec3.h:158](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec3.h#L158)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e68deeff8750fa8a).

- [`math\linear\glms_ivec3_eq`](../../docs/core_catalog/bindings/math.lm2#L17425)

  **Форма вызова [`glms_ivec3_eq`](../../docs/core_catalog/bindings/math.lm2#L17425):**

  ```lm2
  math\linear\cglm\glms_ivec3_eq(input_v input_val)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ivec3.h:650](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec3.h#L650)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e94ec4ca15ddee30).

- [`math\linear\glms_ivec3_eqv`](../../docs/core_catalog/bindings/math.lm2#L8956)

  **Форма вызова [`glms_ivec3_eqv`](../../docs/core_catalog/bindings/math.lm2#L8956):**

  ```lm2
  math\linear\cglm\glms_ivec3_eqv(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ivec3.h:662](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec3.h#L662)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_55e0dd213851bef7).

- [`math\linear\glms_ivec3_fill`](../../docs/core_catalog/bindings/math.lm2#L16785)

  **Форма вызова [`glms_ivec3_fill`](../../docs/core_catalog/bindings/math.lm2#L16785):**

  ```lm2
  math\linear\cglm\glms_ivec3_fill(input_val)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ivec3.h:636](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec3.h#L636)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4156aa026a09644a).

- [`math\linear\glms_ivec3_maxadd`](../../docs/core_catalog/bindings/math.lm2#L8849)

  **Форма вызова [`glms_ivec3_maxadd`](../../docs/core_catalog/bindings/math.lm2#L8849):**

  ```lm2
  math\linear\cglm\glms_ivec3_maxadd(input_a input_b input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ivec3.h:444](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec3.h#L444)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_fe77667afb46db98).

- [`math\linear\glms_ivec3_maxsub`](../../docs/core_catalog/bindings/math.lm2#L8856)

  **Форма вызова [`glms_ivec3_maxsub`](../../docs/core_catalog/bindings/math.lm2#L8856):**

  ```lm2
  math\linear\cglm\glms_ivec3_maxsub(input_a input_b input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ivec3.h:580](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec3.h#L580)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_53ecfd876df7d6c6).

- [`math\linear\glms_ivec3_maxv`](../../docs/core_catalog/bindings/math.lm2#L8921)

  **Форма вызова [`glms_ivec3_maxv`](../../docs/core_catalog/bindings/math.lm2#L8921):**

  ```lm2
  math\linear\cglm\glms_ivec3_maxv(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ivec3.h:675](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec3.h#L675)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c608326292be055a).

- [`math\linear\glms_ivec3_minadd`](../../docs/core_catalog/bindings/math.lm2#L8863)

  **Форма вызова [`glms_ivec3_minadd`](../../docs/core_catalog/bindings/math.lm2#L8863):**

  ```lm2
  math\linear\cglm\glms_ivec3_minadd(input_a input_b input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ivec3.h:461](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec3.h#L461)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_20e43de99aad01d4).

- [`math\linear\glms_ivec3_minsub`](../../docs/core_catalog/bindings/math.lm2#L8870)

  **Форма вызова [`glms_ivec3_minsub`](../../docs/core_catalog/bindings/math.lm2#L8870):**

  ```lm2
  math\linear\cglm\glms_ivec3_minsub(input_a input_b input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ivec3.h:597](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec3.h#L597)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_87b2c09680dfc722).

- [`math\linear\glms_ivec3_minv`](../../docs/core_catalog/bindings/math.lm2#L8927)

  **Форма вызова [`glms_ivec3_minv`](../../docs/core_catalog/bindings/math.lm2#L8927):**

  ```lm2
  math\linear\cglm\glms_ivec3_minv(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ivec3.h:690](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec3.h#L690)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b1df7cc5f98cc18e).

- [`math\linear\glms_ivec3_mod`](../../docs/core_catalog/bindings/math.lm2#L8933)

  **Форма вызова [`glms_ivec3_mod`](../../docs/core_catalog/bindings/math.lm2#L8933):**

  ```lm2
  math\linear\cglm\glms_ivec3_mod(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ivec3.h:324](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec3.h#L324)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4c33ea2ef8d69271).

- [`math\linear\glms_ivec3_mul`](../../docs/core_catalog/bindings/math.lm2#L8939)

  **Форма вызова [`glms_ivec3_mul`](../../docs/core_catalog/bindings/math.lm2#L8939):**

  ```lm2
  math\linear\cglm\glms_ivec3_mul(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ivec3.h:262](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec3.h#L262)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9b4db4a4e8e286c3).

- [`math\linear\glms_ivec3_muladd`](../../docs/core_catalog/bindings/math.lm2#L8877)

  **Форма вызова [`glms_ivec3_muladd`](../../docs/core_catalog/bindings/math.lm2#L8877):**

  ```lm2
  math\linear\cglm\glms_ivec3_muladd(input_a input_b input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ivec3.h:410](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec3.h#L410)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_549fe0de1d5dd782).

- [`math\linear\glms_ivec3_muladds`](../../docs/core_catalog/bindings/math.lm2#L17482)

  **Форма вызова [`glms_ivec3_muladds`](../../docs/core_catalog/bindings/math.lm2#L17482):**

  ```lm2
  math\linear\cglm\glms_ivec3_muladds(input_a input_s input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ivec3.h:427](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec3.h#L427)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_83b9734749f3b4e4).

- [`math\linear\glms_ivec3_mulsub`](../../docs/core_catalog/bindings/math.lm2#L8884)

  **Форма вызова [`glms_ivec3_mulsub`](../../docs/core_catalog/bindings/math.lm2#L8884):**

  ```lm2
  math\linear\cglm\glms_ivec3_mulsub(input_a input_b input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ivec3.h:546](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec3.h#L546)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9683c50655de9592).

- [`math\linear\glms_ivec3_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L17489)

  **Форма вызова [`glms_ivec3_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L17489):**

  ```lm2
  math\linear\cglm\glms_ivec3_mulsubs(input_a input_s input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ivec3.h:563](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec3.h#L563)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_34ee37956730fc0f).

- [`math\linear\glms_ivec3_norm`](../../docs/core_catalog/bindings/math.lm2#L9002)

  **Форма вызова [`glms_ivec3_norm`](../../docs/core_catalog/bindings/math.lm2#L9002):**

  ```lm2
  math\linear\cglm\glms_ivec3_norm(input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ivec3.h:189](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec3.h#L189)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6d32a0a5ae6fcebc).

- [`math\linear\glms_ivec3_norm2`](../../docs/core_catalog/bindings/math.lm2#L9007)

  **Форма вызова [`glms_ivec3_norm2`](../../docs/core_catalog/bindings/math.lm2#L9007):**

  ```lm2
  math\linear\cglm\glms_ivec3_norm2(input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ivec3.h:175](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec3.h#L175)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e3839883fc4909a7).

- [`math\linear\glms_ivec3_one`](../../docs/core_catalog/bindings/math.lm2#L27652)

  **Форма вызова [`glms_ivec3_one`](../../docs/core_catalog/bindings/math.lm2#L27652):**

  ```lm2
  math\linear\cglm\glms_ivec3_one()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [ivec3.h:142](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec3.h#L142)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1cd6f9987d7fd5d7).

- [`math\linear\glms_ivec3_pack`](../../docs/core_catalog/bindings/math.lm2#L17899)

  **Форма вызова [`glms_ivec3_pack`](../../docs/core_catalog/bindings/math.lm2#L17899):**

  ```lm2
  math\linear\cglm\glms_ivec3_pack(input_dst input_src input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ivec3.h:97](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec3.h#L97)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_31ba2fd71c28ed02).

- [`math\linear\glms_ivec3_print`](../../docs/core_catalog/bindings/math.lm2#L17400)

  **Форма вызова [`glms_ivec3_print`](../../docs/core_catalog/bindings/math.lm2#L17400):**

  ```lm2
  math\linear\cglm\glms_ivec3_print(input_vec input_ostream)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [io.h:70](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/io.h#L70)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d8ddb5be0ac3c7cf).

- [`math\linear\glms_ivec3_scale`](../../docs/core_catalog/bindings/math.lm2#L17448)

  **Форма вызова [`glms_ivec3_scale`](../../docs/core_catalog/bindings/math.lm2#L17448):**

  ```lm2
  math\linear\cglm\glms_ivec3_scale(input_v input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ivec3.h:277](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec3.h#L277)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_54eb9903a5581250).

- [`math\linear\glms_ivec3_sub`](../../docs/core_catalog/bindings/math.lm2#L8945)

  **Форма вызова [`glms_ivec3_sub`](../../docs/core_catalog/bindings/math.lm2#L8945):**

  ```lm2
  math\linear\cglm\glms_ivec3_sub(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ivec3.h:232](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec3.h#L232)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4d3055d4f7d7ad99).

- [`math\linear\glms_ivec3_subadd`](../../docs/core_catalog/bindings/math.lm2#L8891)

  **Форма вызова [`glms_ivec3_subadd`](../../docs/core_catalog/bindings/math.lm2#L8891):**

  ```lm2
  math\linear\cglm\glms_ivec3_subadd(input_a input_b input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ivec3.h:376](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec3.h#L376)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_04590704e13869b5).

- [`math\linear\glms_ivec3_subadds`](../../docs/core_catalog/bindings/math.lm2#L17496)

  **Форма вызова [`glms_ivec3_subadds`](../../docs/core_catalog/bindings/math.lm2#L17496):**

  ```lm2
  math\linear\cglm\glms_ivec3_subadds(input_a input_s input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ivec3.h:393](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec3.h#L393)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_24c6ee2bba2e17c1).

- [`math\linear\glms_ivec3_subs`](../../docs/core_catalog/bindings/math.lm2#L17454)

  **Форма вызова [`glms_ivec3_subs`](../../docs/core_catalog/bindings/math.lm2#L17454):**

  ```lm2
  math\linear\cglm\glms_ivec3_subs(input_v input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ivec3.h:247](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec3.h#L247)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e7421cc0064257d7).

- [`math\linear\glms_ivec3_subsub`](../../docs/core_catalog/bindings/math.lm2#L8898)

  **Форма вызова [`glms_ivec3_subsub`](../../docs/core_catalog/bindings/math.lm2#L8898):**

  ```lm2
  math\linear\cglm\glms_ivec3_subsub(input_a input_b input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ivec3.h:478](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec3.h#L478)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_16d277ba3bbc26f5).

- [`math\linear\glms_ivec3_subsubs`](../../docs/core_catalog/bindings/math.lm2#L17503)

  **Форма вызова [`glms_ivec3_subsubs`](../../docs/core_catalog/bindings/math.lm2#L17503):**

  ```lm2
  math\linear\cglm\glms_ivec3_subsubs(input_a input_s input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ivec3.h:495](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec3.h#L495)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f51b3a4eb14fe1fd).

- [`math\linear\glms_ivec3_unpack`](../../docs/core_catalog/bindings/math.lm2#L17886)

  **Форма вызова [`glms_ivec3_unpack`](../../docs/core_catalog/bindings/math.lm2#L17886):**

  ```lm2
  math\linear\cglm\glms_ivec3_unpack(input_dst input_src input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ivec3.h:114](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec3.h#L114)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_375ef378f51dbb9c).

- [`math\linear\glms_ivec3_zero`](../../docs/core_catalog/bindings/math.lm2#L27657)

  **Форма вызова [`glms_ivec3_zero`](../../docs/core_catalog/bindings/math.lm2#L27657):**

  ```lm2
  math\linear\cglm\glms_ivec3_zero()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [ivec3.h:129](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec3.h#L129)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_17443aa362ded5c2).

<a id="family-iv4"></a>
### Целочисленные векторы из четырёх компонентов

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b`, `v`, `src` | Входные векторы из 4 целочисленных компонентов (`ivec4`); массивная форма `clamp` меняет его на месте, `glms_*` возвращает значение. |
| `dest` | Результат записывается в этот вектор; накопительные формы `addadd`, `muladd` используют и его прежнее значение. У `glms_*` вектор-структура возвращается значением. |
| `s`, `minVal`, `maxVal` | Скаляр для арифметики или заполнения; `minVal`/`maxVal` (либо `minval`/`maxval`) ограничивают каждый компонент. |
| `dst`, `len` | `pack`/`unpack` преобразуют `len` векторов между массивами и структурами, записывая `dst`; `mask` выбирает компоненты для `swizzle`. |

- [`math\linear\glms_ivec4`](../../docs/core_catalog/bindings/math.lm2#L17414)

  инициализировать ivec4 с помощью ivec3

  **Результат:** пункт назначения

  **Форма вызова [`glms_ivec4`](../../docs/core_catalog/bindings/math.lm2#L17414):**

  ```lm2
  math\linear\cglm\glms_ivec4(input_v3 input_last)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ivec4.h:66](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec4.h#L66) · [ivec4.h:75](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec4.h#L75)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b6e7fd51febd3329).

- [`math\linear\glms_ivec4_`](../../docs/core_catalog/bindings/math.lm2#L11408)

  Упаковать array ivec4 в array ivec4s

  **Форма вызова [`glms_ivec4_`](../../docs/core_catalog/bindings/math.lm2#L11408):**

  ```lm2
  math\linear\cglm\glms_ivec4_(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ivec4.h:81](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec4.h#L81) · [ivec4.h:90](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec4.h#L90)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_bb5145c17ad5307d).

- [`math\linear\glms_ivec4_abs`](../../docs/core_catalog/bindings/math.lm2#L9478)

  **Форма вызова [`glms_ivec4_abs`](../../docs/core_catalog/bindings/math.lm2#L9478):**

  ```lm2
  math\linear\cglm\glms_ivec4_abs(input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ivec4.h:582](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec4.h#L582)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2c7bd45b9b324170).

- [`math\linear\glms_ivec4_add`](../../docs/core_catalog/bindings/math.lm2#L9423)

  **Форма вызова [`glms_ivec4_add`](../../docs/core_catalog/bindings/math.lm2#L9423):**

  ```lm2
  math\linear\cglm\glms_ivec4_add(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ivec4.h:150](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec4.h#L150)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e5702213a24b1ce2).

- [`math\linear\glms_ivec4_addadd`](../../docs/core_catalog/bindings/math.lm2#L9349)

  **Форма вызова [`glms_ivec4_addadd`](../../docs/core_catalog/bindings/math.lm2#L9349):**

  ```lm2
  math\linear\cglm\glms_ivec4_addadd(input_a input_b input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ivec4.h:243](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec4.h#L243)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f690030ceddc690b).

- [`math\linear\glms_ivec4_addadds`](../../docs/core_catalog/bindings/math.lm2#L17762)

  **Форма вызова [`glms_ivec4_addadds`](../../docs/core_catalog/bindings/math.lm2#L17762):**

  ```lm2
  math\linear\cglm\glms_ivec4_addadds(input_a input_s input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ivec4.h:260](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec4.h#L260)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2c2d5edf65dcde89).

- [`math\linear\glms_ivec4_adds`](../../docs/core_catalog/bindings/math.lm2#L17736)

  **Форма вызова [`glms_ivec4_adds`](../../docs/core_catalog/bindings/math.lm2#L17736):**

  ```lm2
  math\linear\cglm\glms_ivec4_adds(input_v input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ivec4.h:165](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec4.h#L165)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_716106faa6929ea5).

- [`math\linear\glms_ivec4_addsub`](../../docs/core_catalog/bindings/math.lm2#L9356)

  **Форма вызова [`glms_ivec4_addsub`](../../docs/core_catalog/bindings/math.lm2#L9356):**

  ```lm2
  math\linear\cglm\glms_ivec4_addsub(input_a input_b input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ivec4.h:413](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec4.h#L413)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_786bbd368522c6c5).

- [`math\linear\glms_ivec4_addsubs`](../../docs/core_catalog/bindings/math.lm2#L17769)

  **Форма вызова [`glms_ivec4_addsubs`](../../docs/core_catalog/bindings/math.lm2#L17769):**

  ```lm2
  math\linear\cglm\glms_ivec4_addsubs(input_a input_s input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ivec4.h:430](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec4.h#L430)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_be12bedecf0a3c47).

- [`math\linear\glms_ivec4_clamp`](../../docs/core_catalog/bindings/math.lm2#L17811)

  **Форма вызова [`glms_ivec4_clamp`](../../docs/core_catalog/bindings/math.lm2#L17811):**

  ```lm2
  math\linear\cglm\glms_ivec4_clamp(input_v input_minVal input_maxVal)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ivec4.h:569](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec4.h#L569)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9968aeb1b59c423b).

- [`math\linear\glms_ivec4_distance`](../../docs/core_catalog/bindings/math.lm2#L9458)

  **Форма вызова [`glms_ivec4_distance`](../../docs/core_catalog/bindings/math.lm2#L9458):**

  ```lm2
  math\linear\cglm\glms_ivec4_distance(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ivec4.h:525](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec4.h#L525)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7578ed40e2e2bdb5).

- [`math\linear\glms_ivec4_distance2`](../../docs/core_catalog/bindings/math.lm2#L9469)

  **Форма вызова [`glms_ivec4_distance2`](../../docs/core_catalog/bindings/math.lm2#L9469):**

  ```lm2
  math\linear\cglm\glms_ivec4_distance2(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ivec4.h:512](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec4.h#L512)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a82c8f2ca133bf75).

- [`math\linear\glms_ivec4_maxadd`](../../docs/core_catalog/bindings/math.lm2#L9363)

  **Форма вызова [`glms_ivec4_maxadd`](../../docs/core_catalog/bindings/math.lm2#L9363):**

  ```lm2
  math\linear\cglm\glms_ivec4_maxadd(input_a input_b input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ivec4.h:345](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec4.h#L345)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9a9904c301a412de).

- [`math\linear\glms_ivec4_maxsub`](../../docs/core_catalog/bindings/math.lm2#L9370)

  **Форма вызова [`glms_ivec4_maxsub`](../../docs/core_catalog/bindings/math.lm2#L9370):**

  ```lm2
  math\linear\cglm\glms_ivec4_maxsub(input_a input_b input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ivec4.h:481](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec4.h#L481)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_badebb3422fc47e7).

- [`math\linear\glms_ivec4_maxv`](../../docs/core_catalog/bindings/math.lm2#L9429)

  **Форма вызова [`glms_ivec4_maxv`](../../docs/core_catalog/bindings/math.lm2#L9429):**

  ```lm2
  math\linear\cglm\glms_ivec4_maxv(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ivec4.h:538](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec4.h#L538)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6eed71288f0307d4).

- [`math\linear\glms_ivec4_minadd`](../../docs/core_catalog/bindings/math.lm2#L9377)

  **Форма вызова [`glms_ivec4_minadd`](../../docs/core_catalog/bindings/math.lm2#L9377):**

  ```lm2
  math\linear\cglm\glms_ivec4_minadd(input_a input_b input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ivec4.h:362](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec4.h#L362)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3637e7448c3f0b69).

- [`math\linear\glms_ivec4_minsub`](../../docs/core_catalog/bindings/math.lm2#L9384)

  **Форма вызова [`glms_ivec4_minsub`](../../docs/core_catalog/bindings/math.lm2#L9384):**

  ```lm2
  math\linear\cglm\glms_ivec4_minsub(input_a input_b input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ivec4.h:498](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec4.h#L498)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1ca6aedbbed4095b).

- [`math\linear\glms_ivec4_minv`](../../docs/core_catalog/bindings/math.lm2#L9435)

  **Форма вызова [`glms_ivec4_minv`](../../docs/core_catalog/bindings/math.lm2#L9435):**

  ```lm2
  math\linear\cglm\glms_ivec4_minv(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ivec4.h:553](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec4.h#L553)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b514b53f019ca002).

- [`math\linear\glms_ivec4_mul`](../../docs/core_catalog/bindings/math.lm2#L9441)

  **Форма вызова [`glms_ivec4_mul`](../../docs/core_catalog/bindings/math.lm2#L9441):**

  ```lm2
  math\linear\cglm\glms_ivec4_mul(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ivec4.h:210](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec4.h#L210)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b8a7f2fc4ec93f09).

- [`math\linear\glms_ivec4_muladd`](../../docs/core_catalog/bindings/math.lm2#L9391)

  **Форма вызова [`glms_ivec4_muladd`](../../docs/core_catalog/bindings/math.lm2#L9391):**

  ```lm2
  math\linear\cglm\glms_ivec4_muladd(input_a input_b input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ivec4.h:311](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec4.h#L311)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0a7f404ba499fa82).

- [`math\linear\glms_ivec4_muladds`](../../docs/core_catalog/bindings/math.lm2#L17776)

  **Форма вызова [`glms_ivec4_muladds`](../../docs/core_catalog/bindings/math.lm2#L17776):**

  ```lm2
  math\linear\cglm\glms_ivec4_muladds(input_a input_s input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ivec4.h:328](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec4.h#L328)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7698f12dd6b31dce).

- [`math\linear\glms_ivec4_mulsub`](../../docs/core_catalog/bindings/math.lm2#L9398)

  **Форма вызова [`glms_ivec4_mulsub`](../../docs/core_catalog/bindings/math.lm2#L9398):**

  ```lm2
  math\linear\cglm\glms_ivec4_mulsub(input_a input_b input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ivec4.h:447](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec4.h#L447)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7adb909e89c13471).

- [`math\linear\glms_ivec4_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L17783)

  **Форма вызова [`glms_ivec4_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L17783):**

  ```lm2
  math\linear\cglm\glms_ivec4_mulsubs(input_a input_s input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ivec4.h:464](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec4.h#L464)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_98948854cad31388).

- [`math\linear\glms_ivec4_one`](../../docs/core_catalog/bindings/math.lm2#L27665)

  **Форма вызова [`glms_ivec4_one`](../../docs/core_catalog/bindings/math.lm2#L27665):**

  ```lm2
  math\linear\cglm\glms_ivec4_one()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [ivec4.h:135](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec4.h#L135)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9de8ca8d56c67faf).

- [`math\linear\glms_ivec4_pack`](../../docs/core_catalog/bindings/math.lm2#L17925)

  **Форма вызова [`glms_ivec4_pack`](../../docs/core_catalog/bindings/math.lm2#L17925):**

  ```lm2
  math\linear\cglm\glms_ivec4_pack(input_dst input_src input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ivec4.h:90](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec4.h#L90)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d199febb71634391).

- [`math\linear\glms_ivec4_print`](../../docs/core_catalog/bindings/math.lm2#L17724)

  **Форма вызова [`glms_ivec4_print`](../../docs/core_catalog/bindings/math.lm2#L17724):**

  ```lm2
  math\linear\cglm\glms_ivec4_print(input_vec input_ostream)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [io.h:56](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/io.h#L56)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_80afe3662856579e).

- [`math\linear\glms_ivec4_scale`](../../docs/core_catalog/bindings/math.lm2#L17742)

  **Форма вызова [`glms_ivec4_scale`](../../docs/core_catalog/bindings/math.lm2#L17742):**

  ```lm2
  math\linear\cglm\glms_ivec4_scale(input_v input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ivec4.h:225](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec4.h#L225)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_04b2526c38b12994).

- [`math\linear\glms_ivec4_sub`](../../docs/core_catalog/bindings/math.lm2#L9447)

  **Форма вызова [`glms_ivec4_sub`](../../docs/core_catalog/bindings/math.lm2#L9447):**

  ```lm2
  math\linear\cglm\glms_ivec4_sub(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ivec4.h:180](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec4.h#L180)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_53c278f0f54416ae).

- [`math\linear\glms_ivec4_subadd`](../../docs/core_catalog/bindings/math.lm2#L9405)

  **Форма вызова [`glms_ivec4_subadd`](../../docs/core_catalog/bindings/math.lm2#L9405):**

  ```lm2
  math\linear\cglm\glms_ivec4_subadd(input_a input_b input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ivec4.h:277](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec4.h#L277)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c39dd3244c8af110).

- [`math\linear\glms_ivec4_subadds`](../../docs/core_catalog/bindings/math.lm2#L17790)

  **Форма вызова [`glms_ivec4_subadds`](../../docs/core_catalog/bindings/math.lm2#L17790):**

  ```lm2
  math\linear\cglm\glms_ivec4_subadds(input_a input_s input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ivec4.h:294](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec4.h#L294)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_70d38c807958e3d2).

- [`math\linear\glms_ivec4_subs`](../../docs/core_catalog/bindings/math.lm2#L17748)

  **Форма вызова [`glms_ivec4_subs`](../../docs/core_catalog/bindings/math.lm2#L17748):**

  ```lm2
  math\linear\cglm\glms_ivec4_subs(input_v input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ivec4.h:195](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec4.h#L195)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_12917d86a2211145).

- [`math\linear\glms_ivec4_subsub`](../../docs/core_catalog/bindings/math.lm2#L9412)

  **Форма вызова [`glms_ivec4_subsub`](../../docs/core_catalog/bindings/math.lm2#L9412):**

  ```lm2
  math\linear\cglm\glms_ivec4_subsub(input_a input_b input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ivec4.h:379](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec4.h#L379)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_99f9b24c5df7b1e9).

- [`math\linear\glms_ivec4_subsubs`](../../docs/core_catalog/bindings/math.lm2#L17797)

  **Форма вызова [`glms_ivec4_subsubs`](../../docs/core_catalog/bindings/math.lm2#L17797):**

  ```lm2
  math\linear\cglm\glms_ivec4_subsubs(input_a input_s input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ivec4.h:396](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec4.h#L396)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f22d54d2be3d6ff0).

- [`math\linear\glms_ivec4_unpack`](../../docs/core_catalog/bindings/math.lm2#L17912)

  **Форма вызова [`glms_ivec4_unpack`](../../docs/core_catalog/bindings/math.lm2#L17912):**

  ```lm2
  math\linear\cglm\glms_ivec4_unpack(input_dst input_src input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ivec4.h:107](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec4.h#L107)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_be7645672f5c410c).

- [`math\linear\glms_ivec4_zero`](../../docs/core_catalog/bindings/math.lm2#L27670)

  **Форма вызова [`glms_ivec4_zero`](../../docs/core_catalog/bindings/math.lm2#L27670):**

  ```lm2
  math\linear\cglm\glms_ivec4_zero()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [ivec4.h:122](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/ivec4.h#L122)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a1d19ee99e4ea579).

<a id="family-v2"></a>
### Векторы из двух компонентов

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b`, `v`, `src` | Входные векторы из 2 компонентов (`vec2`). В массивных формах `normalize` и `clamp` изменяют вектор на месте; `glms_*` возвращает новое значение. |
| `dest` | Результат записывается в этот вектор; накопительные формы `addadd`, `muladd` используют и его прежнее значение. У `glms_*` вектор-структура возвращается значением. |
| `s`, `val`, `minVal`, `maxVal` | Скаляр для арифметики или заполнения; `minVal`/`maxVal` (либо `minval`/`maxval`) ограничивают каждый компонент. |
| `from`, `to`, `t`, `edge` | Концы интерполяции и её параметр `t`; `edge`, `edge0`, `edge1` задают пороги функций `step`/`smoothstep`. |
| `n`, `eta`, `angle` | В отражении `n` — нормаль, в преломлении `eta` — отношение показателей преломления. `angle` измеряется в радианах; `axis` задаёт ось поворота. |
| `dst`, `len` | `pack`/`unpack` преобразуют `len` векторов между массивами и структурами, записывая `dst`; `mask` выбирает компоненты для `swizzle`. |

- [`math\linear\glms_perlin_vec2`](../../docs/core_catalog/bindings/math.lm2#L12340)

  Классический шум Перлина

  **Результат:** значение шума Перлина

  **Форма вызова [`glms_perlin_vec2`](../../docs/core_catalog/bindings/math.lm2#L12340):**

  ```lm2
  math\linear\cglm\glms_perlin_vec2(input_point)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [noise.h:45](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/noise.h#L45) · [noise.h:53](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/noise.h#L53)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e7688779b84e8705).

- [`math\linear\glms_vec2`](../../docs/core_catalog/bindings/math.lm2#L14031)

  инициализировать vec2 с помощью vec2

  **Результат:** пункт назначения

  **Форма вызова [`glms_vec2`](../../docs/core_catalog/bindings/math.lm2#L14031):**

  ```lm2
  math\linear\cglm\glms_vec2(input_v3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec2.h:77](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2.h#L77) · [vec2.h:85](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2.h#L85)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_66f80bdb67c7950a).

- [`math\linear\glms_vec2_`](../../docs/core_catalog/bindings/math.lm2#L7799)

  заполнить вектор указанным значением

  **Результат:** место назначения

  **Форма вызова [`glms_vec2_`](../../docs/core_catalog/bindings/math.lm2#L7799):**

  ```lm2
  math\linear\cglm\glms_vec2_(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec2-ext.h:46](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2-ext.h#L46) · [vec2-ext.h:54](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2-ext.h#L54)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b9ad6f4297e968b4).

- [`math\linear\glms_vec2_abs`](../../docs/core_catalog/bindings/math.lm2#L12349)

  **Форма вызова [`glms_vec2_abs`](../../docs/core_catalog/bindings/math.lm2#L12349):**

  ```lm2
  math\linear\cglm\glms_vec2_abs(input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec2-ext.h:201](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2-ext.h#L201)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9bf7b55cc4bf30d9).

- [`math\linear\glms_vec2_add`](../../docs/core_catalog/bindings/math.lm2#L12236)

  **Форма вызова [`glms_vec2_add`](../../docs/core_catalog/bindings/math.lm2#L12236):**

  ```lm2
  math\linear\cglm\glms_vec2_add(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec2.h:220](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2.h#L220)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c63262bdfbd2df91).

- [`math\linear\glms_vec2_addadd`](../../docs/core_catalog/bindings/math.lm2#L12137)

  **Форма вызова [`glms_vec2_addadd`](../../docs/core_catalog/bindings/math.lm2#L12137):**

  ```lm2
  math\linear\cglm\glms_vec2_addadd(input_a input_b input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec2.h:357](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2.h#L357)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_29a3ca306e53fa43).

- [`math\linear\glms_vec2_adds`](../../docs/core_catalog/bindings/math.lm2#L23414)

  **Форма вызова [`glms_vec2_adds`](../../docs/core_catalog/bindings/math.lm2#L23414):**

  ```lm2
  math\linear\cglm\glms_vec2_adds(input_a input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec2.h:235](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2.h#L235)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b8e07de14a0ca3a6).

- [`math\linear\glms_vec2_addsub`](../../docs/core_catalog/bindings/math.lm2#L12144)

  **Форма вызова [`glms_vec2_addsub`](../../docs/core_catalog/bindings/math.lm2#L12144):**

  ```lm2
  math\linear\cglm\glms_vec2_addsub(input_a input_b input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec2.h:469](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2.h#L469)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2853a040e2749551).

- [`math\linear\glms_vec2_center`](../../docs/core_catalog/bindings/math.lm2#L12242)

  **Форма вызова [`glms_vec2_center`](../../docs/core_catalog/bindings/math.lm2#L12242):**

  ```lm2
  math\linear\cglm\glms_vec2_center(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec2.h:588](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2.h#L588)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_451211045032c1ad).

- [`math\linear\glms_vec2_clamp`](../../docs/core_catalog/bindings/math.lm2#L23523)

  **Форма вызова [`glms_vec2_clamp`](../../docs/core_catalog/bindings/math.lm2#L23523):**

  ```lm2
  math\linear\cglm\glms_vec2_clamp(input_v input_minVal input_maxVal)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec2.h:660](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2.h#L660)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e7262b6b427ae35a).

- [`math\linear\glms_vec2_complex_conjugate`](../../docs/core_catalog/bindings/math.lm2#L12225)

  **Форма вызова [`glms_vec2_complex_conjugate`](../../docs/core_catalog/bindings/math.lm2#L12225):**

  ```lm2
  math\linear\cglm\glms_vec2_complex_conjugate(input_a input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec2-ext.h:332](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2-ext.h#L332)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_446a4b0a596caadd).

- [`math\linear\glms_vec2_complex_div`](../../docs/core_catalog/bindings/math.lm2#L12151)

  **Форма вызова [`glms_vec2_complex_div`](../../docs/core_catalog/bindings/math.lm2#L12151):**

  ```lm2
  math\linear\cglm\glms_vec2_complex_div(input_a input_b input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec2-ext.h:319](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2-ext.h#L319)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8b0cc0768307d6b9).

- [`math\linear\glms_vec2_complex_mul`](../../docs/core_catalog/bindings/math.lm2#L12158)

  **Форма вызова [`glms_vec2_complex_mul`](../../docs/core_catalog/bindings/math.lm2#L12158):**

  ```lm2
  math\linear\cglm\glms_vec2_complex_mul(input_a input_b input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec2-ext.h:305](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2-ext.h#L305)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2da922a1aed3167f).

- [`math\linear\glms_vec2_cross`](../../docs/core_catalog/bindings/math.lm2#L12300)

  **Форма вызова [`glms_vec2_cross`](../../docs/core_catalog/bindings/math.lm2#L12300):**

  ```lm2
  math\linear\cglm\glms_vec2_cross(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec2.h:177](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2.h#L177)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7a389e2953773a8c).

- [`math\linear\glms_vec2_distance`](../../docs/core_catalog/bindings/math.lm2#L12306)

  **Форма вызова [`glms_vec2_distance`](../../docs/core_catalog/bindings/math.lm2#L12306):**

  ```lm2
  math\linear\cglm\glms_vec2_distance(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec2.h:603](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2.h#L603)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_240adb1a3f987b6f).

- [`math\linear\glms_vec2_distance2`](../../docs/core_catalog/bindings/math.lm2#L12312)

  **Форма вызова [`glms_vec2_distance2`](../../docs/core_catalog/bindings/math.lm2#L12312):**

  ```lm2
  math\linear\cglm\glms_vec2_distance2(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec2.h:616](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2.h#L616)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e35a79950647b5dd).

- [`math\linear\glms_vec2_div`](../../docs/core_catalog/bindings/math.lm2#L12248)

  **Форма вызова [`glms_vec2_div`](../../docs/core_catalog/bindings/math.lm2#L12248):**

  ```lm2
  math\linear\cglm\glms_vec2_div(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec2.h:325](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2.h#L325)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a8c4a8ee6c5dacd4).

- [`math\linear\glms_vec2_divs`](../../docs/core_catalog/bindings/math.lm2#L23420)

  **Форма вызова [`glms_vec2_divs`](../../docs/core_catalog/bindings/math.lm2#L23420):**

  ```lm2
  math\linear\cglm\glms_vec2_divs(input_a input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec2.h:340](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2.h#L340)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_15916f463889a6ac).

- [`math\linear\glms_vec2_dot`](../../docs/core_catalog/bindings/math.lm2#L12318)

  **Форма вызова [`glms_vec2_dot`](../../docs/core_catalog/bindings/math.lm2#L12318):**

  ```lm2
  math\linear\cglm\glms_vec2_dot(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec2.h:161](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2.h#L161)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2e98ac174b5f65d8).

- [`math\linear\glms_vec2_eq`](../../docs/core_catalog/bindings/math.lm2#L23459)

  **Форма вызова [`glms_vec2_eq`](../../docs/core_catalog/bindings/math.lm2#L23459):**

  ```lm2
  math\linear\cglm\glms_vec2_eq(input_v input_val)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec2-ext.h:68](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2-ext.h#L68)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_dbd4f2cf5c5395e3).

- [`math\linear\glms_vec2_eq_all`](../../docs/core_catalog/bindings/math.lm2#L12388)

  **Форма вызова [`glms_vec2_eq_all`](../../docs/core_catalog/bindings/math.lm2#L12388):**

  ```lm2
  math\linear\cglm\glms_vec2_eq_all(input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec2-ext.h:91](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2-ext.h#L91)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_844a65f983593474).

- [`math\linear\glms_vec2_eq_eps`](../../docs/core_catalog/bindings/math.lm2#L23465)

  **Форма вызова [`glms_vec2_eq_eps`](../../docs/core_catalog/bindings/math.lm2#L23465):**

  ```lm2
  math\linear\cglm\glms_vec2_eq_eps(input_v input_val)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec2-ext.h:80](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2-ext.h#L80)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0f8df5c981747252).

- [`math\linear\glms_vec2_eqv`](../../docs/core_catalog/bindings/math.lm2#L12283)

  **Форма вызова [`glms_vec2_eqv`](../../docs/core_catalog/bindings/math.lm2#L12283):**

  ```lm2
  math\linear\cglm\glms_vec2_eqv(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec2-ext.h:103](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2-ext.h#L103)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e4be5fd895d588db).

- [`math\linear\glms_vec2_eqv_eps`](../../docs/core_catalog/bindings/math.lm2#L12289)

  **Форма вызова [`glms_vec2_eqv_eps`](../../docs/core_catalog/bindings/math.lm2#L12289):**

  ```lm2
  math\linear\cglm\glms_vec2_eqv_eps(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec2-ext.h:115](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2-ext.h#L115)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8998b675f55f7c13).

- [`math\linear\glms_vec2_fill`](../../docs/core_catalog/bindings/math.lm2#L16682)

  **Форма вызова [`glms_vec2_fill`](../../docs/core_catalog/bindings/math.lm2#L16682):**

  ```lm2
  math\linear\cglm\glms_vec2_fill(input_val)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec2-ext.h:54](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2-ext.h#L54)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b0aed6727f075498).

- [`math\linear\glms_vec2_floor`](../../docs/core_catalog/bindings/math.lm2#L12354)

  **Форма вызова [`glms_vec2_floor`](../../docs/core_catalog/bindings/math.lm2#L12354):**

  ```lm2
  math\linear\cglm\glms_vec2_floor(input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec2-ext.h:229](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2-ext.h#L229)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_970663e5033b7e5d).

- [`math\linear\glms_vec2_fract`](../../docs/core_catalog/bindings/math.lm2#L12359)

  **Форма вызова [`glms_vec2_fract`](../../docs/core_catalog/bindings/math.lm2#L12359):**

  ```lm2
  math\linear\cglm\glms_vec2_fract(input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec2-ext.h:215](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2-ext.h#L215)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_65452a45c072f512).

- [`math\linear\glms_vec2_isinf`](../../docs/core_catalog/bindings/math.lm2#L12393)

  **Форма вызова [`glms_vec2_isinf`](../../docs/core_catalog/bindings/math.lm2#L12393):**

  ```lm2
  math\linear\cglm\glms_vec2_isinf(input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec2-ext.h:161](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2-ext.h#L161)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_dcaa5e3aaceaef76).

- [`math\linear\glms_vec2_isnan`](../../docs/core_catalog/bindings/math.lm2#L12398)

  **Форма вызова [`glms_vec2_isnan`](../../docs/core_catalog/bindings/math.lm2#L12398):**

  ```lm2
  math\linear\cglm\glms_vec2_isnan(input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec2-ext.h:149](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2-ext.h#L149)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d6664421e77b8d10).

- [`math\linear\glms_vec2_isvalid`](../../docs/core_catalog/bindings/math.lm2#L12404)

  проверьте, все ли элементы действительны. Номер следует использовать только в режиме DEBUG или при очень критических утверждениях.

  **Форма вызова [`glms_vec2_isvalid`](../../docs/core_catalog/bindings/math.lm2#L12404):**

  ```lm2
  math\linear\cglm\glms_vec2_isvalid(input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec2-ext.h:165](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2-ext.h#L165) · [vec2-ext.h:173](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2-ext.h#L173)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2f298bb0f68aa142).

- [`math\linear\glms_vec2_lerp`](../../docs/core_catalog/bindings/math.lm2#L23386)

  **Форма вызова [`glms_vec2_lerp`](../../docs/core_catalog/bindings/math.lm2#L23386):**

  ```lm2
  math\linear\cglm\glms_vec2_lerp(input_from input_to input_t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec2.h:677](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2.h#L677)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5f68f9bfab7dc3f3).

- [`math\linear\glms_vec2_make`](../../docs/core_catalog/bindings/math.lm2#L9631)

  **Форма вызова [`glms_vec2_make`](../../docs/core_catalog/bindings/math.lm2#L9631):**

  ```lm2
  math\linear\cglm\glms_vec2_make(input_src)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec2.h:706](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2.h#L706)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6d3d3f18eb7d7962).

- [`math\linear\glms_vec2_max`](../../docs/core_catalog/bindings/math.lm2#L12431)

  **Форма вызова [`glms_vec2_max`](../../docs/core_catalog/bindings/math.lm2#L12431):**

  ```lm2
  math\linear\cglm\glms_vec2_max(input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec2-ext.h:126](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2-ext.h#L126)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_02f65dd15da76318).

- [`math\linear\glms_vec2_maxadd`](../../docs/core_catalog/bindings/math.lm2#L12165)

  **Форма вызова [`glms_vec2_maxadd`](../../docs/core_catalog/bindings/math.lm2#L12165):**

  ```lm2
  math\linear\cglm\glms_vec2_maxadd(input_a input_b input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec2.h:421](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2.h#L421)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_96c19d69469293d3).

- [`math\linear\glms_vec2_maxsub`](../../docs/core_catalog/bindings/math.lm2#L12172)

  **Форма вызова [`glms_vec2_maxsub`](../../docs/core_catalog/bindings/math.lm2#L12172):**

  ```lm2
  math\linear\cglm\glms_vec2_maxsub(input_a input_b input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec2.h:517](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2.h#L517)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2c00c4a50addf0df).

- [`math\linear\glms_vec2_maxv`](../../docs/core_catalog/bindings/math.lm2#L12254)

  **Форма вызова [`glms_vec2_maxv`](../../docs/core_catalog/bindings/math.lm2#L12254):**

  ```lm2
  math\linear\cglm\glms_vec2_maxv(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec2.h:629](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2.h#L629)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_dd2e188c3e1da98d).

- [`math\linear\glms_vec2_min`](../../docs/core_catalog/bindings/math.lm2#L12437)

  минимальное значение вектора

  **Форма вызова [`glms_vec2_min`](../../docs/core_catalog/bindings/math.lm2#L12437):**

  ```lm2
  math\linear\cglm\glms_vec2_min(input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec2-ext.h:130](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2-ext.h#L130) · [vec2-ext.h:137](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2-ext.h#L137)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1867a13ee3c830ec).

- [`math\linear\glms_vec2_minadd`](../../docs/core_catalog/bindings/math.lm2#L12179)

  **Форма вызова [`glms_vec2_minadd`](../../docs/core_catalog/bindings/math.lm2#L12179):**

  ```lm2
  math\linear\cglm\glms_vec2_minadd(input_a input_b input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec2.h:437](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2.h#L437)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c09e6bb505ad1b81).

- [`math\linear\glms_vec2_minsub`](../../docs/core_catalog/bindings/math.lm2#L12186)

  **Форма вызова [`glms_vec2_minsub`](../../docs/core_catalog/bindings/math.lm2#L12186):**

  ```lm2
  math\linear\cglm\glms_vec2_minsub(input_a input_b input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec2.h:533](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2.h#L533)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_379835b20a6816f4).

- [`math\linear\glms_vec2_minv`](../../docs/core_catalog/bindings/math.lm2#L12260)

  **Форма вызова [`glms_vec2_minv`](../../docs/core_catalog/bindings/math.lm2#L12260):**

  ```lm2
  math\linear\cglm\glms_vec2_minv(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec2.h:644](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2.h#L644)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4c04734d61a2e5ab).

- [`math\linear\glms_vec2_mods`](../../docs/core_catalog/bindings/math.lm2#L23476)

  **Форма вызова [`glms_vec2_mods`](../../docs/core_catalog/bindings/math.lm2#L23476):**

  ```lm2
  math\linear\cglm\glms_vec2_mods(input_v input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec2-ext.h:244](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2-ext.h#L244)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d6085eb278378135).

- [`math\linear\glms_vec2_mul`](../../docs/core_catalog/bindings/math.lm2#L12266)

  **Форма вызова [`glms_vec2_mul`](../../docs/core_catalog/bindings/math.lm2#L12266):**

  ```lm2
  math\linear\cglm\glms_vec2_mul(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec2.h:280](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2.h#L280)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9b2e5e684a940b83).

- [`math\linear\glms_vec2_muladd`](../../docs/core_catalog/bindings/math.lm2#L12193)

  **Форма вызова [`glms_vec2_muladd`](../../docs/core_catalog/bindings/math.lm2#L12193):**

  ```lm2
  math\linear\cglm\glms_vec2_muladd(input_a input_b input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec2.h:389](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2.h#L389)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2a9e871aa1eb0468).

- [`math\linear\glms_vec2_muladds`](../../docs/core_catalog/bindings/math.lm2#L23502)

  **Форма вызова [`glms_vec2_muladds`](../../docs/core_catalog/bindings/math.lm2#L23502):**

  ```lm2
  math\linear\cglm\glms_vec2_muladds(input_a input_s input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec2.h:405](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2.h#L405)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a2cf06b9cdde0a3e).

- [`math\linear\glms_vec2_mulsub`](../../docs/core_catalog/bindings/math.lm2#L12200)

  **Форма вызова [`glms_vec2_mulsub`](../../docs/core_catalog/bindings/math.lm2#L12200):**

  ```lm2
  math\linear\cglm\glms_vec2_mulsub(input_a input_b input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec2.h:485](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2.h#L485)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0ebe9c94a3203416).

- [`math\linear\glms_vec2_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L23509)

  **Форма вызова [`glms_vec2_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L23509):**

  ```lm2
  math\linear\cglm\glms_vec2_mulsubs(input_a input_s input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec2.h:501](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2.h#L501)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_fb2718ce7d4af2bc).

- [`math\linear\glms_vec2_negate`](../../docs/core_catalog/bindings/math.lm2#L12364)

  **Форма вызова [`glms_vec2_negate`](../../docs/core_catalog/bindings/math.lm2#L12364):**

  ```lm2
  math\linear\cglm\glms_vec2_negate(input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec2.h:546](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2.h#L546)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7579391013c6b047).

- [`math\linear\glms_vec2_norm`](../../docs/core_catalog/bindings/math.lm2#L12442)

  **Форма вызова [`glms_vec2_norm`](../../docs/core_catalog/bindings/math.lm2#L12442):**

  ```lm2
  math\linear\cglm\glms_vec2_norm(input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec2.h:207](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2.h#L207)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_43d031813649a84e).

- [`math\linear\glms_vec2_norm2`](../../docs/core_catalog/bindings/math.lm2#L12447)

  **Форма вызова [`glms_vec2_norm2`](../../docs/core_catalog/bindings/math.lm2#L12447):**

  ```lm2
  math\linear\cglm\glms_vec2_norm2(input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec2.h:194](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2.h#L194)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5ddda5006cd3f2be).

- [`math\linear\glms_vec2_normalize`](../../docs/core_catalog/bindings/math.lm2#L12369)

  **Форма вызова [`glms_vec2_normalize`](../../docs/core_catalog/bindings/math.lm2#L12369):**

  ```lm2
  math\linear\cglm\glms_vec2_normalize(input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec2.h:559](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2.h#L559)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d0738e2cd1deaeed).

- [`math\linear\glms_vec2_one`](../../docs/core_catalog/bindings/math.lm2#L27765)

  **Форма вызова [`glms_vec2_one`](../../docs/core_catalog/bindings/math.lm2#L27765):**

  ```lm2
  math\linear\cglm\glms_vec2_one()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [vec2.h:145](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2.h#L145)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0b0143f4f2bbd4b6).

- [`math\linear\glms_vec2_pack`](../../docs/core_catalog/bindings/math.lm2#L18404)

  **Форма вызова [`glms_vec2_pack`](../../docs/core_catalog/bindings/math.lm2#L18404):**

  ```lm2
  math\linear\cglm\glms_vec2_pack(input_dst input_src input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec2.h:100](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2.h#L100)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_af6f4bf1c2fa4fd7).

- [`math\linear\glms_vec2_print`](../../docs/core_catalog/bindings/math.lm2#L23342)

  **Форма вызова [`glms_vec2_print`](../../docs/core_catalog/bindings/math.lm2#L23342):**

  ```lm2
  math\linear\cglm\glms_vec2_print(input_vec input_ostream)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [io.h:77](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/io.h#L77)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_bce2e49332aeb36b).

- [`math\linear\glms_vec2_reflect`](../../docs/core_catalog/bindings/math.lm2#L12458)

  **Форма вызова [`glms_vec2_reflect`](../../docs/core_catalog/bindings/math.lm2#L12458):**

  ```lm2
  math\linear\cglm\glms_vec2_reflect(input_v input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec2.h:721](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2.h#L721)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_150ee855018e3350).

- [`math\linear\glms_vec2_refract`](../../docs/core_catalog/bindings/math.lm2#L23402)

  **Форма вызова [`glms_vec2_refract`](../../docs/core_catalog/bindings/math.lm2#L23402):**

  ```lm2
  math\linear\cglm\glms_vec2_refract(input_v input_n input_eta input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec2.h:743](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2.h#L743)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6bc7bfbeff5edf80).

- [`math\linear\glms_vec2_rotate`](../../docs/core_catalog/bindings/math.lm2#L23448)

  **Форма вызова [`glms_vec2_rotate`](../../docs/core_catalog/bindings/math.lm2#L23448):**

  ```lm2
  math\linear\cglm\glms_vec2_rotate(input_v input_angle)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec2.h:573](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2.h#L573)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_52b82817fa5f76cc).

- [`math\linear\glms_vec2_scale`](../../docs/core_catalog/bindings/math.lm2#L23482)

  **Форма вызова [`glms_vec2_scale`](../../docs/core_catalog/bindings/math.lm2#L23482):**

  ```lm2
  math\linear\cglm\glms_vec2_scale(input_v input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec2.h:295](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2.h#L295)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_bc9ecc484b4667f8).

- [`math\linear\glms_vec2_scale_as`](../../docs/core_catalog/bindings/math.lm2#L23488)

  **Форма вызова [`glms_vec2_scale_as`](../../docs/core_catalog/bindings/math.lm2#L23488):**

  ```lm2
  math\linear\cglm\glms_vec2_scale_as(input_v input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec2.h:310](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2.h#L310)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c824c0b0a84a2f1e).

- [`math\linear\glms_vec2_sign`](../../docs/core_catalog/bindings/math.lm2#L12374)

  **Форма вызова [`glms_vec2_sign`](../../docs/core_catalog/bindings/math.lm2#L12374):**

  ```lm2
  math\linear\cglm\glms_vec2_sign(input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec2-ext.h:187](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2-ext.h#L187)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9aa3cd0b583f7371).

- [`math\linear\glms_vec2_sqrt`](../../docs/core_catalog/bindings/math.lm2#L12379)

  **Форма вызова [`glms_vec2_sqrt`](../../docs/core_catalog/bindings/math.lm2#L12379):**

  ```lm2
  math\linear\cglm\glms_vec2_sqrt(input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec2-ext.h:290](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2-ext.h#L290)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c307186d531311fc).

- [`math\linear\glms_vec2_step`](../../docs/core_catalog/bindings/math.lm2#L12329)

  **Форма вызова [`glms_vec2_step`](../../docs/core_catalog/bindings/math.lm2#L12329):**

  ```lm2
  math\linear\cglm\glms_vec2_step(input_edge input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec2.h:692](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2.h#L692)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_12317491c1846fe6).

- [`math\linear\glms_vec2_stepr`](../../docs/core_catalog/bindings/math.lm2#L23437)

  **Форма вызова [`glms_vec2_stepr`](../../docs/core_catalog/bindings/math.lm2#L23437):**

  ```lm2
  math\linear\cglm\glms_vec2_stepr(input_edge input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec2-ext.h:276](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2-ext.h#L276)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6a73e2f9c73a89bd).

- [`math\linear\glms_vec2_steps`](../../docs/core_catalog/bindings/math.lm2#L26854)

  **Форма вызова [`glms_vec2_steps`](../../docs/core_catalog/bindings/math.lm2#L26854):**

  ```lm2
  math\linear\cglm\glms_vec2_steps(input_edge input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec2-ext.h:260](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2-ext.h#L260)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_81c0d7cb70619b4f).

- [`math\linear\glms_vec2_sub`](../../docs/core_catalog/bindings/math.lm2#L12272)

  **Форма вызова [`glms_vec2_sub`](../../docs/core_catalog/bindings/math.lm2#L12272):**

  ```lm2
  math\linear\cglm\glms_vec2_sub(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec2.h:250](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2.h#L250)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_319fbc87d2f7c946).

- [`math\linear\glms_vec2_subadd`](../../docs/core_catalog/bindings/math.lm2#L12207)

  **Форма вызова [`glms_vec2_subadd`](../../docs/core_catalog/bindings/math.lm2#L12207):**

  ```lm2
  math\linear\cglm\glms_vec2_subadd(input_a input_b input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec2.h:373](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2.h#L373)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_19a4351380e847c0).

- [`math\linear\glms_vec2_subs`](../../docs/core_catalog/bindings/math.lm2#L23426)

  **Форма вызова [`glms_vec2_subs`](../../docs/core_catalog/bindings/math.lm2#L23426):**

  ```lm2
  math\linear\cglm\glms_vec2_subs(input_a input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec2.h:265](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2.h#L265)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2b5851bf44a68274).

- [`math\linear\glms_vec2_subsub`](../../docs/core_catalog/bindings/math.lm2#L12214)

  **Форма вызова [`glms_vec2_subsub`](../../docs/core_catalog/bindings/math.lm2#L12214):**

  ```lm2
  math\linear\cglm\glms_vec2_subsub(input_a input_b input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec2.h:453](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2.h#L453)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b845c40ba807418d).

- [`math\linear\glms_vec2_unpack`](../../docs/core_catalog/bindings/math.lm2#L18391)

  **Форма вызова [`glms_vec2_unpack`](../../docs/core_catalog/bindings/math.lm2#L18391):**

  ```lm2
  math\linear\cglm\glms_vec2_unpack(input_dst input_src input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec2.h:117](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2.h#L117)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_25b0be152f3f7409).

- [`math\linear\glms_vec2_zero`](../../docs/core_catalog/bindings/math.lm2#L27770)

  **Форма вызова [`glms_vec2_zero`](../../docs/core_catalog/bindings/math.lm2#L27770):**

  ```lm2
  math\linear\cglm\glms_vec2_zero()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [vec2.h:132](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/vec2.h#L132)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_16ea3c649ce85359).

[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)
