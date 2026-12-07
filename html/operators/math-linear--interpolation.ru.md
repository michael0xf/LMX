# Кривые и интерполяция

Кривые и интерполяция — библиотека cglm.

[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `math\linear`.

Интерполяция вычисляет значение между заданными точками или состояниями. Линейные варианты используют концы отрезка; кубические кривые дополнительно используют контрольные точки или касательные. Easing меняет ход параметра интерполяции.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| cglm | [Справка](../../docs/core_catalog/bindings/extras_cglm.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/math.lm2#L7752) | Векторы, матрицы, кватернионы и преобразования для графики. |

<a id="purpose-interpolation"></a>
## Кривые и интерполяция


<a id="family-bezier"></a>
### Кривые Bézier и Hermite

| Аргументы | Назначение и использование |
| --- | --- |
| `p0`, `p1` | Начальное и конечное значения кривой. |
| `c0`, `c1`, `t0`, `t1` | Контрольные значения Bézier либо касательные Hermite в концах кривой. |
| `s`, `prm` | Параметр вдоль кривой; значения 0 и 1 соответствуют её концам. |

- [`math\linear\bezier`](../../docs/core_catalog/bindings/math.lm2#L16243)

  кубическая интерполяция Безье

  **Результат:** Б(ы)

  **Форма вызова [`glm_bezier`](../../docs/core_catalog/bindings/math.lm2#L16243):**

  ```lm2
  math\linear\cglm\bezier(input_s input_p0 input_c0 input_c1 input_p1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [bezier.h:29](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/bezier.h#L29) · [bezier.h:50](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/bezier.h#L50)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_29307a865beabd73).

- [`math\linear\decasteljau`](../../docs/core_catalog/bindings/math.lm2#L16205)

  итерационный способ решения кубического уравнения

  **Результат:** parameter для использования в кубическом уравнении

  **Форма вызова [`glm_decasteljau`](../../docs/core_catalog/bindings/math.lm2#L16205):**

  ```lm2
  math\linear\cglm\decasteljau(input_prm input_p0 input_c0 input_c1 input_p1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [bezier.h:98](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/bezier.h#L98) · [bezier.h:111](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/bezier.h#L111)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3c8ec3f316a0e57c).

- [`math\linear\hermite`](../../docs/core_catalog/bindings/math.lm2#L16280)

  кубическая эрмитовая интерполяция

  **Результат:** Ч(а)

  **Форма вызова [`glm_hermite`](../../docs/core_catalog/bindings/math.lm2#L16280):**

  ```lm2
  math\linear\cglm\hermite(input_s input_p0 input_t0 input_t1 input_p1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [bezier.h:62](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/bezier.h#L62) · [bezier.h:84](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/bezier.h#L84)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7cb92558ae20ff7a).

- [`math\linear\glmc_bezier`](../../docs/core_catalog/bindings/math.lm2#L16252)

  **Форма вызова [`glmc_bezier`](../../docs/core_catalog/bindings/math.lm2#L16252):**

  ```lm2
  math\linear\cglm\glmc_bezier(input_s input_p0 input_c0 input_c1 input_p1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [bezier.h:18](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/bezier.h#L18) · [bezier.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/bezier.c#L13)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2593c52a3e5822fa).

- [`math\linear\glmc_decasteljau`](../../docs/core_catalog/bindings/math.lm2#L16214)

  **Форма вызова [`glmc_decasteljau`](../../docs/core_catalog/bindings/math.lm2#L16214):**

  ```lm2
  math\linear\cglm\glmc_decasteljau(input_prm input_p0 input_c0 input_c1 input_p1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [bezier.h:26](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/bezier.h#L26) · [bezier.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/bezier.c#L25)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c8f94be680f2e5cb).

- [`math\linear\glmc_hermite`](../../docs/core_catalog/bindings/math.lm2#L16269)

  **Форма вызова [`glmc_hermite`](../../docs/core_catalog/bindings/math.lm2#L16269):**

  ```lm2
  math\linear\cglm\glmc_hermite(input_s input_p0 input_t0 input_t1 input_p1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [bezier.h:22](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/bezier.h#L22) · [bezier.c:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/bezier.c#L19)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_fea9dcbbc8083d2e).

<a id="family-easing"></a>
### Изменение хода параметра

**Аргументы:** `t` — Нормированный ход интерполяции от 0 до 1; функция возвращает изменённый ход с выбранным ускорением и замедлением.

- [`math\linear\ease_back_in`](../../docs/core_catalog/bindings/math.lm2#L16332)

  **Форма вызова [`glm_ease_back_in`](../../docs/core_catalog/bindings/math.lm2#L16332):**

  ```lm2
  math\linear\cglm\ease_back_in(input_t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ease.h:210](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ease.h#L210)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9e2c41fc0087091b).

- [`math\linear\ease_back_inout`](../../docs/core_catalog/bindings/math.lm2#L16337)

  **Форма вызова [`glm_ease_back_inout`](../../docs/core_catalog/bindings/math.lm2#L16337):**

  ```lm2
  math\linear\cglm\ease_back_inout(input_t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ease.h:233](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ease.h#L233)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0ed9529cd1c77d82).

- [`math\linear\ease_back_out`](../../docs/core_catalog/bindings/math.lm2#L16342)

  **Форма вызова [`glm_ease_back_out`](../../docs/core_catalog/bindings/math.lm2#L16342):**

  ```lm2
  math\linear\cglm\ease_back_out(input_t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ease.h:221](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ease.h#L221)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_64d4da028fa691a7).

- [`math\linear\ease_bounce_in`](../../docs/core_catalog/bindings/math.lm2#L16347)

  **Форма вызова [`glm_ease_bounce_in`](../../docs/core_catalog/bindings/math.lm2#L16347):**

  ```lm2
  math\linear\cglm\ease_bounce_in(input_t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ease.h:304](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ease.h#L304)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7ab87f44eb84bfa3).

- [`math\linear\ease_bounce_inout`](../../docs/core_catalog/bindings/math.lm2#L16352)

  **Форма вызова [`glm_ease_bounce_inout`](../../docs/core_catalog/bindings/math.lm2#L16352):**

  ```lm2
  math\linear\cglm\ease_bounce_inout(input_t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ease.h:310](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ease.h#L310)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_87356b61adac1d88).

- [`math\linear\ease_bounce_out`](../../docs/core_catalog/bindings/math.lm2#L16357)

  **Форма вызова [`glm_ease_bounce_out`](../../docs/core_catalog/bindings/math.lm2#L16357):**

  ```lm2
  math\linear\cglm\ease_bounce_out(input_t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ease.h:283](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ease.h#L283)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5888f5fda82b6fc9).

- [`math\linear\ease_circ_in`](../../docs/core_catalog/bindings/math.lm2#L16362)

  **Форма вызова [`glm_ease_circ_in`](../../docs/core_catalog/bindings/math.lm2#L16362):**

  ```lm2
  math\linear\cglm\ease_circ_in(input_t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ease.h:189](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ease.h#L189)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_340abdb79e1ad28e).

- [`math\linear\ease_circ_inout`](../../docs/core_catalog/bindings/math.lm2#L16367)

  **Форма вызова [`glm_ease_circ_inout`](../../docs/core_catalog/bindings/math.lm2#L16367):**

  ```lm2
  math\linear\cglm\ease_circ_inout(input_t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ease.h:201](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ease.h#L201)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_079ccb46575d1b17).

- [`math\linear\ease_circ_out`](../../docs/core_catalog/bindings/math.lm2#L16372)

  **Форма вызова [`glm_ease_circ_out`](../../docs/core_catalog/bindings/math.lm2#L16372):**

  ```lm2
  math\linear\cglm\ease_circ_out(input_t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ease.h:195](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ease.h#L195)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5ec57a5dcf1bfbc5).

- [`math\linear\ease_cubic_in`](../../docs/core_catalog/bindings/math.lm2#L16377)

  **Форма вызова [`glm_ease_cubic_in`](../../docs/core_catalog/bindings/math.lm2#L16377):**

  ```lm2
  math\linear\cglm\ease_cubic_in(input_t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ease.h:63](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ease.h#L63)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2cafd5ed0cc06366).

- [`math\linear\ease_cubic_inout`](../../docs/core_catalog/bindings/math.lm2#L16382)

  **Форма вызова [`glm_ease_cubic_inout`](../../docs/core_catalog/bindings/math.lm2#L16382):**

  ```lm2
  math\linear\cglm\ease_cubic_inout(input_t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ease.h:77](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ease.h#L77)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_925b178434509890).

- [`math\linear\ease_cubic_out`](../../docs/core_catalog/bindings/math.lm2#L16387)

  **Форма вызова [`glm_ease_cubic_out`](../../docs/core_catalog/bindings/math.lm2#L16387):**

  ```lm2
  math\linear\cglm\ease_cubic_out(input_t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ease.h:69](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ease.h#L69)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_200ebe1df9e9bab2).

- [`math\linear\ease_elast_in`](../../docs/core_catalog/bindings/math.lm2#L16392)

  **Форма вызова [`glm_ease_elast_in`](../../docs/core_catalog/bindings/math.lm2#L16392):**

  ```lm2
  math\linear\cglm\ease_elast_in(input_t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ease.h:256](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ease.h#L256)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e70b55c5bdfecfd9).

- [`math\linear\ease_elast_inout`](../../docs/core_catalog/bindings/math.lm2#L16397)

  **Форма вызова [`glm_ease_elast_inout`](../../docs/core_catalog/bindings/math.lm2#L16397):**

  ```lm2
  math\linear\cglm\ease_elast_inout(input_t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ease.h:268](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ease.h#L268)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_306451c26a8c5b6e).

- [`math\linear\ease_elast_out`](../../docs/core_catalog/bindings/math.lm2#L16402)

  **Форма вызова [`glm_ease_elast_out`](../../docs/core_catalog/bindings/math.lm2#L16402):**

  ```lm2
  math\linear\cglm\ease_elast_out(input_t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ease.h:262](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ease.h#L262)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_54046c1deb313fdc).

- [`math\linear\ease_exp_in`](../../docs/core_catalog/bindings/math.lm2#L16407)

  **Форма вызова [`glm_ease_exp_in`](../../docs/core_catalog/bindings/math.lm2#L16407):**

  ```lm2
  math\linear\cglm\ease_exp_in(input_t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ease.h:159](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ease.h#L159)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4fd640ce85d3e725).

- [`math\linear\ease_exp_inout`](../../docs/core_catalog/bindings/math.lm2#L16412)

  **Форма вызова [`glm_ease_exp_inout`](../../docs/core_catalog/bindings/math.lm2#L16412):**

  ```lm2
  math\linear\cglm\ease_exp_inout(input_t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ease.h:177](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ease.h#L177)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_694fde8021ecf69d).

- [`math\linear\ease_exp_out`](../../docs/core_catalog/bindings/math.lm2#L16417)

  **Форма вызова [`glm_ease_exp_out`](../../docs/core_catalog/bindings/math.lm2#L16417):**

  ```lm2
  math\linear\cglm\ease_exp_out(input_t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ease.h:168](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ease.h#L168)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f6f678a6583d998e).

- [`math\linear\ease_linear`](../../docs/core_catalog/bindings/math.lm2#L16422)

  **Форма вызова [`glm_ease_linear`](../../docs/core_catalog/bindings/math.lm2#L16422):**

  ```lm2
  math\linear\cglm\ease_linear(input_t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ease.h:15](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ease.h#L15)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6219389120de322e).

- [`math\linear\ease_quad_in`](../../docs/core_catalog/bindings/math.lm2#L16427)

  **Форма вызова [`glm_ease_quad_in`](../../docs/core_catalog/bindings/math.lm2#L16427):**

  ```lm2
  math\linear\cglm\ease_quad_in(input_t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ease.h:39](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ease.h#L39)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9e8d68f8f14c671a).

- [`math\linear\ease_quad_inout`](../../docs/core_catalog/bindings/math.lm2#L16432)

  **Форма вызова [`glm_ease_quad_inout`](../../docs/core_catalog/bindings/math.lm2#L16432):**

  ```lm2
  math\linear\cglm\ease_quad_inout(input_t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ease.h:51](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ease.h#L51)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4c8a501157d1fb0f).

- [`math\linear\ease_quad_out`](../../docs/core_catalog/bindings/math.lm2#L16437)

  **Форма вызова [`glm_ease_quad_out`](../../docs/core_catalog/bindings/math.lm2#L16437):**

  ```lm2
  math\linear\cglm\ease_quad_out(input_t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ease.h:45](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ease.h#L45)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ed96e9c1011e8685).

- [`math\linear\ease_quart_in`](../../docs/core_catalog/bindings/math.lm2#L16442)

  **Форма вызова [`glm_ease_quart_in`](../../docs/core_catalog/bindings/math.lm2#L16442):**

  ```lm2
  math\linear\cglm\ease_quart_in(input_t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ease.h:90](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ease.h#L90)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7d65f62c22300ab5).

- [`math\linear\ease_quart_inout`](../../docs/core_catalog/bindings/math.lm2#L16447)

  **Форма вызова [`glm_ease_quart_inout`](../../docs/core_catalog/bindings/math.lm2#L16447):**

  ```lm2
  math\linear\cglm\ease_quart_inout(input_t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ease.h:108](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ease.h#L108)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e487cb0bde3c873b).

- [`math\linear\ease_quart_out`](../../docs/core_catalog/bindings/math.lm2#L16452)

  **Форма вызова [`glm_ease_quart_out`](../../docs/core_catalog/bindings/math.lm2#L16452):**

  ```lm2
  math\linear\cglm\ease_quart_out(input_t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ease.h:98](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ease.h#L98)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_91e7df476906ec14).

- [`math\linear\ease_quint_in`](../../docs/core_catalog/bindings/math.lm2#L16457)

  **Форма вызова [`glm_ease_quint_in`](../../docs/core_catalog/bindings/math.lm2#L16457):**

  ```lm2
  math\linear\cglm\ease_quint_in(input_t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ease.h:124](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ease.h#L124)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_af6f3f42da76bc15).

- [`math\linear\ease_quint_inout`](../../docs/core_catalog/bindings/math.lm2#L16462)

  **Форма вызова [`glm_ease_quint_inout`](../../docs/core_catalog/bindings/math.lm2#L16462):**

  ```lm2
  math\linear\cglm\ease_quint_inout(input_t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ease.h:143](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ease.h#L143)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e96bd090d2c444ea).

- [`math\linear\ease_quint_out`](../../docs/core_catalog/bindings/math.lm2#L16467)

  **Форма вызова [`glm_ease_quint_out`](../../docs/core_catalog/bindings/math.lm2#L16467):**

  ```lm2
  math\linear\cglm\ease_quint_out(input_t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ease.h:132](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ease.h#L132)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_81970078eac2c152).

- [`math\linear\ease_sine_in`](../../docs/core_catalog/bindings/math.lm2#L16472)

  **Форма вызова [`glm_ease_sine_in`](../../docs/core_catalog/bindings/math.lm2#L16472):**

  ```lm2
  math\linear\cglm\ease_sine_in(input_t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ease.h:21](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ease.h#L21)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d58102802de3b944).

- [`math\linear\ease_sine_inout`](../../docs/core_catalog/bindings/math.lm2#L16477)

  **Форма вызова [`glm_ease_sine_inout`](../../docs/core_catalog/bindings/math.lm2#L16477):**

  ```lm2
  math\linear\cglm\ease_sine_inout(input_t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ease.h:33](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ease.h#L33)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_dff78f579de98bf8).

- [`math\linear\ease_sine_out`](../../docs/core_catalog/bindings/math.lm2#L16482)

  **Форма вызова [`glm_ease_sine_out`](../../docs/core_catalog/bindings/math.lm2#L16482):**

  ```lm2
  math\linear\cglm\ease_sine_out(input_t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ease.h:27](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/ease.h#L27)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_994741cc757dff8e).

- [`math\linear\glmc_ease_back_in`](../../docs/core_catalog/bindings/math.lm2#L16487)

  **Форма вызова [`glmc_ease_back_in`](../../docs/core_catalog/bindings/math.lm2#L16487):**

  ```lm2
  math\linear\cglm\glmc_ease_back_in(input_t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ease.h:106](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ease.h#L106)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_cb1e642ad4fd998b).

- [`math\linear\glmc_ease_back_inout`](../../docs/core_catalog/bindings/math.lm2#L16492)

  **Форма вызова [`glmc_ease_back_inout`](../../docs/core_catalog/bindings/math.lm2#L16492):**

  ```lm2
  math\linear\cglm\glmc_ease_back_inout(input_t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ease.h:114](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ease.h#L114)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1a4a5b878c8802db).

- [`math\linear\glmc_ease_back_out`](../../docs/core_catalog/bindings/math.lm2#L16497)

  **Форма вызова [`glmc_ease_back_out`](../../docs/core_catalog/bindings/math.lm2#L16497):**

  ```lm2
  math\linear\cglm\glmc_ease_back_out(input_t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ease.h:110](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ease.h#L110)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_93a25bf54226322b).

- [`math\linear\glmc_ease_bounce_in`](../../docs/core_catalog/bindings/math.lm2#L16502)

  **Форма вызова [`glmc_ease_bounce_in`](../../docs/core_catalog/bindings/math.lm2#L16502):**

  ```lm2
  math\linear\cglm\glmc_ease_bounce_in(input_t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ease.h:134](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ease.h#L134)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0819e51dedbef0f5).

- [`math\linear\glmc_ease_bounce_inout`](../../docs/core_catalog/bindings/math.lm2#L16507)

  **Форма вызова [`glmc_ease_bounce_inout`](../../docs/core_catalog/bindings/math.lm2#L16507):**

  ```lm2
  math\linear\cglm\glmc_ease_bounce_inout(input_t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ease.h:138](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ease.h#L138)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f6c891f0f0bdbc4e).

- [`math\linear\glmc_ease_bounce_out`](../../docs/core_catalog/bindings/math.lm2#L16512)

  **Форма вызова [`glmc_ease_bounce_out`](../../docs/core_catalog/bindings/math.lm2#L16512):**

  ```lm2
  math\linear\cglm\glmc_ease_bounce_out(input_t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ease.h:130](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ease.h#L130)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5f71402d3b203029).

- [`math\linear\glmc_ease_circ_in`](../../docs/core_catalog/bindings/math.lm2#L16517)

  **Форма вызова [`glmc_ease_circ_in`](../../docs/core_catalog/bindings/math.lm2#L16517):**

  ```lm2
  math\linear\cglm\glmc_ease_circ_in(input_t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ease.h:94](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ease.h#L94)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_cf932f397cf10ec5).

- [`math\linear\glmc_ease_circ_inout`](../../docs/core_catalog/bindings/math.lm2#L16522)

  **Форма вызова [`glmc_ease_circ_inout`](../../docs/core_catalog/bindings/math.lm2#L16522):**

  ```lm2
  math\linear\cglm\glmc_ease_circ_inout(input_t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ease.h:102](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ease.h#L102)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_bd0db4061538426e).

- [`math\linear\glmc_ease_circ_out`](../../docs/core_catalog/bindings/math.lm2#L16527)

  **Форма вызова [`glmc_ease_circ_out`](../../docs/core_catalog/bindings/math.lm2#L16527):**

  ```lm2
  math\linear\cglm\glmc_ease_circ_out(input_t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ease.h:98](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ease.h#L98)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f037b60651976f33).

- [`math\linear\glmc_ease_cubic_in`](../../docs/core_catalog/bindings/math.lm2#L16532)

  **Форма вызова [`glmc_ease_cubic_in`](../../docs/core_catalog/bindings/math.lm2#L16532):**

  ```lm2
  math\linear\cglm\glmc_ease_cubic_in(input_t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ease.h:46](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ease.h#L46)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_bdc0cd6fbc1fe19e).

- [`math\linear\glmc_ease_cubic_inout`](../../docs/core_catalog/bindings/math.lm2#L16537)

  **Форма вызова [`glmc_ease_cubic_inout`](../../docs/core_catalog/bindings/math.lm2#L16537):**

  ```lm2
  math\linear\cglm\glmc_ease_cubic_inout(input_t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ease.h:54](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ease.h#L54)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_87b2da0faa39f9bb).

- [`math\linear\glmc_ease_cubic_out`](../../docs/core_catalog/bindings/math.lm2#L16542)

  **Форма вызова [`glmc_ease_cubic_out`](../../docs/core_catalog/bindings/math.lm2#L16542):**

  ```lm2
  math\linear\cglm\glmc_ease_cubic_out(input_t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ease.h:50](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ease.h#L50)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6f88584acbf00fe8).

- [`math\linear\glmc_ease_elast_in`](../../docs/core_catalog/bindings/math.lm2#L16547)

  **Форма вызова [`glmc_ease_elast_in`](../../docs/core_catalog/bindings/math.lm2#L16547):**

  ```lm2
  math\linear\cglm\glmc_ease_elast_in(input_t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ease.h:118](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ease.h#L118)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d7a8ee8a67255ec5).

- [`math\linear\glmc_ease_elast_inout`](../../docs/core_catalog/bindings/math.lm2#L16552)

  **Форма вызова [`glmc_ease_elast_inout`](../../docs/core_catalog/bindings/math.lm2#L16552):**

  ```lm2
  math\linear\cglm\glmc_ease_elast_inout(input_t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ease.h:126](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ease.h#L126)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_93dd516f62b23c29).

- [`math\linear\glmc_ease_elast_out`](../../docs/core_catalog/bindings/math.lm2#L16557)

  **Форма вызова [`glmc_ease_elast_out`](../../docs/core_catalog/bindings/math.lm2#L16557):**

  ```lm2
  math\linear\cglm\glmc_ease_elast_out(input_t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ease.h:122](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ease.h#L122)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_57e8c03f2c445542).

- [`math\linear\glmc_ease_exp_in`](../../docs/core_catalog/bindings/math.lm2#L16562)

  **Форма вызова [`glmc_ease_exp_in`](../../docs/core_catalog/bindings/math.lm2#L16562):**

  ```lm2
  math\linear\cglm\glmc_ease_exp_in(input_t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ease.h:82](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ease.h#L82)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_508323389f518d34).

- [`math\linear\glmc_ease_exp_inout`](../../docs/core_catalog/bindings/math.lm2#L16567)

  **Форма вызова [`glmc_ease_exp_inout`](../../docs/core_catalog/bindings/math.lm2#L16567):**

  ```lm2
  math\linear\cglm\glmc_ease_exp_inout(input_t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ease.h:90](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ease.h#L90)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6f438f8228377a74).

- [`math\linear\glmc_ease_exp_out`](../../docs/core_catalog/bindings/math.lm2#L16572)

  **Форма вызова [`glmc_ease_exp_out`](../../docs/core_catalog/bindings/math.lm2#L16572):**

  ```lm2
  math\linear\cglm\glmc_ease_exp_out(input_t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ease.h:86](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ease.h#L86)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1f46f6ec7607d258).

- [`math\linear\glmc_ease_linear`](../../docs/core_catalog/bindings/math.lm2#L16577)

  **Форма вызова [`glmc_ease_linear`](../../docs/core_catalog/bindings/math.lm2#L16577):**

  ```lm2
  math\linear\cglm\glmc_ease_linear(input_t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ease.h:18](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ease.h#L18)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_818f8db0d319d7c5).

- [`math\linear\glmc_ease_quad_in`](../../docs/core_catalog/bindings/math.lm2#L16582)

  **Пример LMX:**

  ```lm2
  math\linear\cglm\glmc_ease_quad_in(0.0)
  ```

  Пример из справки компонента, составленный по исходникам. Ожидаемый результат: 0.0. Пример не запускался (NOT_RUN).

  **Форма вызова [`glmc_ease_quad_in`](../../docs/core_catalog/bindings/math.lm2#L16582):**

  ```lm2
  math\linear\cglm\glmc_ease_quad_in(input_t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ease.h:34](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ease.h#L34)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_849d06d403a165fa).

- [`math\linear\glmc_ease_quad_inout`](../../docs/core_catalog/bindings/math.lm2#L16587)

  **Форма вызова [`glmc_ease_quad_inout`](../../docs/core_catalog/bindings/math.lm2#L16587):**

  ```lm2
  math\linear\cglm\glmc_ease_quad_inout(input_t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ease.h:42](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ease.h#L42)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_dfbf8b6a6aea0863).

- [`math\linear\glmc_ease_quad_out`](../../docs/core_catalog/bindings/math.lm2#L16592)

  **Форма вызова [`glmc_ease_quad_out`](../../docs/core_catalog/bindings/math.lm2#L16592):**

  ```lm2
  math\linear\cglm\glmc_ease_quad_out(input_t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ease.h:38](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ease.h#L38)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6e8d9bfc22649a08).

- [`math\linear\glmc_ease_quart_in`](../../docs/core_catalog/bindings/math.lm2#L16597)

  **Форма вызова [`glmc_ease_quart_in`](../../docs/core_catalog/bindings/math.lm2#L16597):**

  ```lm2
  math\linear\cglm\glmc_ease_quart_in(input_t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ease.h:58](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ease.h#L58)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c339ed8a1a866186).

- [`math\linear\glmc_ease_quart_inout`](../../docs/core_catalog/bindings/math.lm2#L16602)

  **Форма вызова [`glmc_ease_quart_inout`](../../docs/core_catalog/bindings/math.lm2#L16602):**

  ```lm2
  math\linear\cglm\glmc_ease_quart_inout(input_t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ease.h:66](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ease.h#L66)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_bde3b6a92c5d65ef).

- [`math\linear\glmc_ease_quart_out`](../../docs/core_catalog/bindings/math.lm2#L16607)

  **Форма вызова [`glmc_ease_quart_out`](../../docs/core_catalog/bindings/math.lm2#L16607):**

  ```lm2
  math\linear\cglm\glmc_ease_quart_out(input_t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ease.h:62](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ease.h#L62)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c1622f648633701c).

- [`math\linear\glmc_ease_quint_in`](../../docs/core_catalog/bindings/math.lm2#L16612)

  **Форма вызова [`glmc_ease_quint_in`](../../docs/core_catalog/bindings/math.lm2#L16612):**

  ```lm2
  math\linear\cglm\glmc_ease_quint_in(input_t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ease.h:70](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ease.h#L70)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f248b1495f6ba113).

- [`math\linear\glmc_ease_quint_inout`](../../docs/core_catalog/bindings/math.lm2#L16617)

  **Форма вызова [`glmc_ease_quint_inout`](../../docs/core_catalog/bindings/math.lm2#L16617):**

  ```lm2
  math\linear\cglm\glmc_ease_quint_inout(input_t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ease.h:78](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ease.h#L78)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d2c9a7d1df50ea02).

- [`math\linear\glmc_ease_quint_out`](../../docs/core_catalog/bindings/math.lm2#L16622)

  **Форма вызова [`glmc_ease_quint_out`](../../docs/core_catalog/bindings/math.lm2#L16622):**

  ```lm2
  math\linear\cglm\glmc_ease_quint_out(input_t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ease.h:74](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ease.h#L74)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_07bb368566699afc).

- [`math\linear\glmc_ease_sine_in`](../../docs/core_catalog/bindings/math.lm2#L16627)

  **Форма вызова [`glmc_ease_sine_in`](../../docs/core_catalog/bindings/math.lm2#L16627):**

  ```lm2
  math\linear\cglm\glmc_ease_sine_in(input_t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ease.h:22](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ease.h#L22)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_377144a400ee514f).

- [`math\linear\glmc_ease_sine_inout`](../../docs/core_catalog/bindings/math.lm2#L16632)

  **Форма вызова [`glmc_ease_sine_inout`](../../docs/core_catalog/bindings/math.lm2#L16632):**

  ```lm2
  math\linear\cglm\glmc_ease_sine_inout(input_t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ease.h:30](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ease.h#L30)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9cc4a623fe9f428a).

- [`math\linear\glmc_ease_sine_out`](../../docs/core_catalog/bindings/math.lm2#L16637)

  **Форма вызова [`glmc_ease_sine_out`](../../docs/core_catalog/bindings/math.lm2#L16637):**

  ```lm2
  math\linear\cglm\glmc_ease_sine_out(input_t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ease.h:26](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/ease.h#L26)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ba7cbc55a4980a4d).

<a id="example-capi_849d06d403a165fa"></a>
#### Пример: `math\linear\glmc_ease_quad_in`

Вычисление квадратичной функции ease-in в точках 0, 0.5 и 1.

```lm2
Examples:
    usage:
        float: t 0.5
        return: float
        run:
            return: math\linear\glmc_ease_quad_in(t)
```

С этими начальными значениями вызов в CODE:

```lm2
C99Help_extras_cglm\Examples\usage\run()
```

Нативные входы этого примера:

| Аргумент | Значение и смысл |
| --- | --- |
| `t` | `0.5` — Interpolation input. |

Проверка ожидает нативный результат: `0.25`.

[Пример LMX](../../docs/core_catalog/bindings/extras_cglm.help.lm2#L45) · [Проверка LMX](../../docs/core_catalog/bindings/extras_cglm.help.lm2#L57)

Статус исполнения проверок: `NOT_RUN`.

В исходниках проверок заданы следующие варианты:

| Аргументы | Результат |
| --- | --- |
| `0.0` | `0.0` |
| `0.5` | `0.25` |
| `1.0` | `1.0` |

<a id="family-interpolate"></a>
### Интерполяция

| Аргументы | Назначение и использование |
| --- | --- |
| `from`, `to`, `t` | Концы интерполяции и её параметр; 0 выбирает `from`, 1 — `to`. |
| `edge0`, `edge1`, `x` | Границы перехода и значение для `smoothstep`. |
| `s`, `m`, `c` | Параметр кубического полинома, матрица его базиса 4 × 4 и вектор из четырёх коэффициентов. |

- [`math\linear\lerp`](../../docs/core_catalog/bindings/math.lm2#L16033)

  линейная интерполяция между двумя числами

  **Форма вызова [`glm_lerp`](../../docs/core_catalog/bindings/math.lm2#L16033):**

  ```lm2
  math\linear\cglm\lerp(input_from input_to input_t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [util.h:206](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L206) · [util.h:217](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L217)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_744619505f372cd6).

- [`math\linear\lerpc`](../../docs/core_catalog/bindings/math.lm2#L16041)

  фиксированная линейная интерполяция между двумя числами

  **Форма вызова [`glm_lerpc`](../../docs/core_catalog/bindings/math.lm2#L16041):**

  ```lm2
  math\linear\cglm\lerpc(input_from input_to input_t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [util.h:221](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L221) · [util.h:232](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L232)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e4b83525dc3083b0).

- [`math\linear\smc`](../../docs/core_catalog/bindings/math.lm2#L26805)

  вспомогательная function для вычисления умножения S*M*C для кривых

  **Результат:** Б(ы)

  **Форма вызова [`glm_smc`](../../docs/core_catalog/bindings/math.lm2#L26805):**

  ```lm2
  math\linear\cglm\smc(input_s input_m input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [curve.h:15](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/curve.h#L15) · [curve.h:34](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/curve.h#L34)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_cad37128030a853b).

- [`math\linear\smooth`](../../docs/core_catalog/bindings/math.lm2#L16643)

  гладкая интерполяция Эрмита

  **Форма вызова [`glm_smooth`](../../docs/core_catalog/bindings/math.lm2#L16643):**

  ```lm2
  math\linear\cglm\smooth(input_t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [util.h:255](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L255) · [util.h:264](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L264)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3e51ea6d73151c72).

- [`math\linear\smoothinterp`](../../docs/core_catalog/bindings/math.lm2#L16049)

  плавная интерполяция между двумя числами

  **Форма вызова [`glm_smoothinterp`](../../docs/core_catalog/bindings/math.lm2#L16049):**

  ```lm2
  math\linear\cglm\smoothinterp(input_from input_to input_t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [util.h:285](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L285) · [util.h:296](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L296)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_fddfe96e24e427dc).

- [`math\linear\smoothinterpc`](../../docs/core_catalog/bindings/math.lm2#L16057)

  фиксированная интерполяция плавного шага между двумя числами

  **Форма вызова [`glm_smoothinterpc`](../../docs/core_catalog/bindings/math.lm2#L16057):**

  ```lm2
  math\linear\cglm\smoothinterpc(input_from input_to input_t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [util.h:300](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L300) · [util.h:311](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L311)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e8a3ef94627bef78).

- [`math\linear\smoothstep`](../../docs/core_catalog/bindings/math.lm2#L15927)

  пороговая function с плавным переходом (согласно спецификации OpenCL)

  **Форма вызова [`glm_smoothstep`](../../docs/core_catalog/bindings/math.lm2#L15927):**

  ```lm2
  math\linear\cglm\smoothstep(input_edge0 input_edge1 input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [util.h:268](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L268) · [util.h:279](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/util.h#L279)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_316578ab151b1047).

- [`math\linear\glmc_smc`](../../docs/core_catalog/bindings/math.lm2#L26796)

  **Форма вызова [`glmc_smc`](../../docs/core_catalog/bindings/math.lm2#L26796):**

  ```lm2
  math\linear\cglm\glmc_smc(input_s input_m input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [curve.h:18](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/curve.h#L18) · [curve.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/curve.c#L13)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_35b0e2bfa006d019).

- [`math\linear\glms_smc`](../../docs/core_catalog/bindings/math.lm2#L26821)

  вспомогательная function для вычисления умножения S*M*C для кривых

  **Результат:** Б(ы)

  **Форма вызова [`glms_smc`](../../docs/core_catalog/bindings/math.lm2#L26821):**

  ```lm2
  math\linear\cglm\glms_smc(input_s input_m input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [curve.h:17](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/curve.h#L17) · [curve.h:36](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/curve.h#L36)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_795f1066e669f2e5).

[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)
