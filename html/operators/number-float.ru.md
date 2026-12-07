# Числа с плавающей точкой

Числа с плавающей точкой — библиотеки Berkeley SoftFloat и FP16.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `number\float`.

Эти операции используют явно заданные двоичные форматы: binary16, binary32, binary64, расширенный 80-битный и binary128. Аргумент содержит код числа соответствующего формата. Преобразования `fp16_ieee` используют IEEE binary16, а `fp16_alt` — альтернативный 16-битный формат ARM.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| FP16 | [Справка](../../docs/core_catalog/bindings/numeric_extra_fp16.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/number.lm2#L11567) | Преобразования половинной точности IEEE и альтернативного формата ARM. |
| Berkeley SoftFloat | [Справка](../../docs/core_catalog/bindings/numeric_extra_softfloat.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/number.lm2#L11668) | Программные операции IEEE над структурами с явными битовыми представлениями чисел. |

## Содержание

- [Преобразование и форматирование](#purpose-conversion)
- [Сравнение и классификация чисел](#purpose-comparison)
- [Арифметика](#purpose-arithmetic)
- [Степени, корни и специальные функции](#purpose-transcendental)
- [Контексты, память и диагностика](#purpose-context)

<a id="purpose-conversion"></a>
## Преобразование и форматирование


<a id="family-f80"></a>
### Расширенный 80-битный формат

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1` | Исходное число; в формах с `M` передаётся адрес 80-/128-битного представления. |
| `arg2`, `arg3` | Для `to_i*`, `to_ui*` и `roundToInt`: `arg2` — режим округления, `arg3` — `exact` (отмечать потерю точности). У `_r_minMag` режим фиксирован, `exact` передаётся как `arg2`. |
| `arg2`, `arg4` | Для `to_extF80M`/`to_f128M` `arg2` — выходное представление; у `M_roundToInt` результат записывается через `arg4`. |

- [`number\float\extF80M_roundToInt`](../../docs/core_catalog/bindings/number.lm2#L13405)

  **Форма вызова [`extF80M_roundToInt`](../../docs/core_catalog/bindings/number.lm2#L13405):**

  ```lm2
  number\float\softfloat\extF80M_roundToInt(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L292)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_1002d6d4221d7474).

- [`number\float\extF80M_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L13566)

  **Форма вызова [`extF80M_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L13566):**

  ```lm2
  number\float\softfloat\extF80M_to_f128M(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L290)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_0f856cf795768cc3).

- [`number\float\extF80M_to_f16`](../../docs/core_catalog/bindings/number.lm2#L12525)

  **Форма вызова [`extF80M_to_f16`](../../docs/core_catalog/bindings/number.lm2#L12525):**

  ```lm2
  number\float\softfloat\extF80M_to_f16(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:287](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L287)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_fddd1b965fde99e8).

- [`number\float\extF80M_to_f32`](../../docs/core_catalog/bindings/number.lm2#L12534)

  **Форма вызова [`extF80M_to_f32`](../../docs/core_catalog/bindings/number.lm2#L12534):**

  ```lm2
  number\float\softfloat\extF80M_to_f32(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L288)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_f73e8cd9ef67150f).

- [`number\float\extF80M_to_f64`](../../docs/core_catalog/bindings/number.lm2#L12543)

  **Форма вызова [`extF80M_to_f64`](../../docs/core_catalog/bindings/number.lm2#L12543):**

  ```lm2
  number\float\softfloat\extF80M_to_f64(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:289](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L289)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_f3a52bcc6461a1d6).

- [`number\float\extF80M_to_i32`](../../docs/core_catalog/bindings/number.lm2#L13464)

  **Форма вызова [`extF80M_to_i32`](../../docs/core_catalog/bindings/number.lm2#L13464):**

  ```lm2
  number\float\softfloat\extF80M_to_i32(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:281](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L281)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_1f2b0b61dd1bb3d5).

- [`number\float\extF80M_to_i32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L13417)

  **Форма вызова [`extF80M_to_i32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L13417):**

  ```lm2
  number\float\softfloat\extF80M_to_i32_r_minMag(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L285)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_479160f805fe7565).

- [`number\float\extF80M_to_i64`](../../docs/core_catalog/bindings/number.lm2#L13477)

  **Форма вызова [`extF80M_to_i64`](../../docs/core_catalog/bindings/number.lm2#L13477):**

  ```lm2
  number\float\softfloat\extF80M_to_i64(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:282](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L282)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_3494e5a8f4002ac5).

- [`number\float\extF80M_to_i64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L13428)

  **Форма вызова [`extF80M_to_i64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L13428):**

  ```lm2
  number\float\softfloat\extF80M_to_i64_r_minMag(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L286)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_9fbbe1d1c470c333).

- [`number\float\extF80M_to_ui32`](../../docs/core_catalog/bindings/number.lm2#L13490)

  **Форма вызова [`extF80M_to_ui32`](../../docs/core_catalog/bindings/number.lm2#L13490):**

  ```lm2
  number\float\softfloat\extF80M_to_ui32(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L279)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_dc14c34e1eedc9d0).

- [`number\float\extF80M_to_ui32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L13439)

  **Форма вызова [`extF80M_to_ui32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L13439):**

  ```lm2
  number\float\softfloat\extF80M_to_ui32_r_minMag(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L283)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_f3bdf9cfce9935cb).

- [`number\float\extF80M_to_ui64`](../../docs/core_catalog/bindings/number.lm2#L13503)

  **Форма вызова [`extF80M_to_ui64`](../../docs/core_catalog/bindings/number.lm2#L13503):**

  ```lm2
  number\float\softfloat\extF80M_to_ui64(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:280](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L280)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_f610bb96bf8609d0).

- [`number\float\extF80M_to_ui64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L13450)

  **Форма вызова [`extF80M_to_ui64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L13450):**

  ```lm2
  number\float\softfloat\extF80M_to_ui64_r_minMag(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:284](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L284)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_951a27482d72f6be).

- [`number\float\extF80_roundToInt`](../../docs/core_catalog/bindings/number.lm2#L12784)

  **Форма вызова [`extF80_roundToInt`](../../docs/core_catalog/bindings/number.lm2#L12784):**

  ```lm2
  number\float\softfloat\extF80_roundToInt(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:264](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L264)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_9b12329295901522).

- [`number\float\extF80_to_f128`](../../docs/core_catalog/bindings/number.lm2#L11770)

  **Форма вызова [`extF80_to_f128`](../../docs/core_catalog/bindings/number.lm2#L11770):**

  ```lm2
  number\float\softfloat\extF80_to_f128(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:263](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L263)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_7e3c8db0562c27d1).

- [`number\float\extF80_to_f16`](../../docs/core_catalog/bindings/number.lm2#L11779)

  **Форма вызова [`extF80_to_f16`](../../docs/core_catalog/bindings/number.lm2#L11779):**

  ```lm2
  number\float\softfloat\extF80_to_f16(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L260)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_ee6225fb6690d562).

- [`number\float\extF80_to_f32`](../../docs/core_catalog/bindings/number.lm2#L11788)

  **Форма вызова [`extF80_to_f32`](../../docs/core_catalog/bindings/number.lm2#L11788):**

  ```lm2
  number\float\softfloat\extF80_to_f32(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:261](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L261)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_74c51d8a56a4db89).

- [`number\float\extF80_to_f64`](../../docs/core_catalog/bindings/number.lm2#L11797)

  **Форма вызова [`extF80_to_f64`](../../docs/core_catalog/bindings/number.lm2#L11797):**

  ```lm2
  number\float\softfloat\extF80_to_f64(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L262)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_b34b4a89521e94b1).

- [`number\float\extF80_to_i32`](../../docs/core_catalog/bindings/number.lm2#L12797)

  **Форма вызова [`extF80_to_i32`](../../docs/core_catalog/bindings/number.lm2#L12797):**

  ```lm2
  number\float\softfloat\extF80_to_i32(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:254](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L254)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_7e49cbd5044ea73e).

- [`number\float\extF80_to_i32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L12737)

  **Форма вызова [`extF80_to_i32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L12737):**

  ```lm2
  number\float\softfloat\extF80_to_i32_r_minMag(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:258](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L258)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_9f9363ccebc9918d).

- [`number\float\extF80_to_i64`](../../docs/core_catalog/bindings/number.lm2#L12810)

  **Форма вызова [`extF80_to_i64`](../../docs/core_catalog/bindings/number.lm2#L12810):**

  ```lm2
  number\float\softfloat\extF80_to_i64(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:255](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L255)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_4af99881e5570623).

- [`number\float\extF80_to_i64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L12748)

  **Форма вызова [`extF80_to_i64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L12748):**

  ```lm2
  number\float\softfloat\extF80_to_i64_r_minMag(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:259](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L259)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_55a2c4313a72ae71).

- [`number\float\extF80_to_ui32`](../../docs/core_catalog/bindings/number.lm2#L12823)

  **Форма вызова [`extF80_to_ui32`](../../docs/core_catalog/bindings/number.lm2#L12823):**

  ```lm2
  number\float\softfloat\extF80_to_ui32(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:252](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L252)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_7be9f46360556049).

- [`number\float\extF80_to_ui32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L12759)

  **Форма вызова [`extF80_to_ui32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L12759):**

  ```lm2
  number\float\softfloat\extF80_to_ui32_r_minMag(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:256](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L256)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_9dcfba27417bd69a).

- [`number\float\extF80_to_ui64`](../../docs/core_catalog/bindings/number.lm2#L12836)

  **Форма вызова [`extF80_to_ui64`](../../docs/core_catalog/bindings/number.lm2#L12836):**

  ```lm2
  number\float\softfloat\extF80_to_ui64(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:253](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L253)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_5c42ca9c97b4b34e).

- [`number\float\extF80_to_ui64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L12770)

  **Форма вызова [`extF80_to_ui64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L12770):**

  ```lm2
  number\float\softfloat\extF80_to_ui64_r_minMag(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:257](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L257)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_444b15c67f4f881e).

<a id="family-f128"></a>
### Формат binary128

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1` | Исходное число; в формах с `M` передаётся адрес 80-/128-битного представления. |
| `arg2`, `arg3` | Для `to_i*`, `to_ui*` и `roundToInt`: `arg2` — режим округления, `arg3` — `exact` (отмечать потерю точности). У `_r_minMag` режим фиксирован, `exact` передаётся как `arg2`. |
| `arg2`, `arg4` | Для `to_extF80M`/`to_f128M` `arg2` — выходное представление; у `M_roundToInt` результат записывается через `arg4`. |

- [`number\float\f128M_roundToInt`](../../docs/core_catalog/bindings/number.lm2#L13596)

  **Форма вызова [`f128M_roundToInt`](../../docs/core_catalog/bindings/number.lm2#L13596):**

  ```lm2
  number\float\softfloat\f128M_roundToInt(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L352)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_cf3c9892d0592494).

- [`number\float\f128M_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L13746)

  **Форма вызова [`f128M_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L13746):**

  ```lm2
  number\float\softfloat\f128M_to_extF80M(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:351](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L351)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_e4dce6287b99599c).

- [`number\float\f128M_to_f16`](../../docs/core_catalog/bindings/number.lm2#L12603)

  **Форма вызова [`f128M_to_f16`](../../docs/core_catalog/bindings/number.lm2#L12603):**

  ```lm2
  number\float\softfloat\f128M_to_f16(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:348](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L348)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_fe112ec86e2f1854).

- [`number\float\f128M_to_f32`](../../docs/core_catalog/bindings/number.lm2#L12612)

  **Форма вызова [`f128M_to_f32`](../../docs/core_catalog/bindings/number.lm2#L12612):**

  ```lm2
  number\float\softfloat\f128M_to_f32(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:349](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L349)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_63eb14305637199b).

- [`number\float\f128M_to_f64`](../../docs/core_catalog/bindings/number.lm2#L12621)

  **Форма вызова [`f128M_to_f64`](../../docs/core_catalog/bindings/number.lm2#L12621):**

  ```lm2
  number\float\softfloat\f128M_to_f64(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:350](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L350)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_615a7a184f1fcd3c).

- [`number\float\f128M_to_i32`](../../docs/core_catalog/bindings/number.lm2#L13696)

  **Форма вызова [`f128M_to_i32`](../../docs/core_catalog/bindings/number.lm2#L13696):**

  ```lm2
  number\float\softfloat\f128M_to_i32(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:342](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L342)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_b40a4221f0c1f748).

- [`number\float\f128M_to_i32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L13608)

  **Форма вызова [`f128M_to_i32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L13608):**

  ```lm2
  number\float\softfloat\f128M_to_i32_r_minMag(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:346](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L346)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_56869a0fb2313354).

- [`number\float\f128M_to_i64`](../../docs/core_catalog/bindings/number.lm2#L13709)

  **Форма вызова [`f128M_to_i64`](../../docs/core_catalog/bindings/number.lm2#L13709):**

  ```lm2
  number\float\softfloat\f128M_to_i64(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:343](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L343)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_ea172e43efc039f4).

- [`number\float\f128M_to_i64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L13619)

  **Форма вызова [`f128M_to_i64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L13619):**

  ```lm2
  number\float\softfloat\f128M_to_i64_r_minMag(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L347)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_eeadbaa9f5e38b21).

- [`number\float\f128M_to_ui32`](../../docs/core_catalog/bindings/number.lm2#L13722)

  **Форма вызова [`f128M_to_ui32`](../../docs/core_catalog/bindings/number.lm2#L13722):**

  ```lm2
  number\float\softfloat\f128M_to_ui32(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:340](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L340)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_114faffd429aa6bd).

- [`number\float\f128M_to_ui32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L13630)

  **Форма вызова [`f128M_to_ui32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L13630):**

  ```lm2
  number\float\softfloat\f128M_to_ui32_r_minMag(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:344](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L344)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_0de0a220ec2b84f8).

- [`number\float\f128M_to_ui64`](../../docs/core_catalog/bindings/number.lm2#L13735)

  **Форма вызова [`f128M_to_ui64`](../../docs/core_catalog/bindings/number.lm2#L13735):**

  ```lm2
  number\float\softfloat\f128M_to_ui64(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:341](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L341)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_9db65facb3c89e48).

- [`number\float\f128M_to_ui64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L13641)

  **Форма вызова [`f128M_to_ui64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L13641):**

  ```lm2
  number\float\softfloat\f128M_to_ui64_r_minMag(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:345](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L345)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_9fda389957813416).

- [`number\float\f128_roundToInt`](../../docs/core_catalog/bindings/number.lm2#L12895)

  **Форма вызова [`f128_roundToInt`](../../docs/core_catalog/bindings/number.lm2#L12895):**

  ```lm2
  number\float\softfloat\f128_roundToInt(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:324](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L324)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_c4b78dec8c708a76).

- [`number\float\f128_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L11914)

  **Форма вызова [`f128_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L11914):**

  ```lm2
  number\float\softfloat\f128_to_extF80(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:323](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L323)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_75099c018224a30c).

- [`number\float\f128_to_f16`](../../docs/core_catalog/bindings/number.lm2#L11923)

  **Форма вызова [`f128_to_f16`](../../docs/core_catalog/bindings/number.lm2#L11923):**

  ```lm2
  number\float\softfloat\f128_to_f16(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:320](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L320)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_1cba2a4a0bb6c817).

- [`number\float\f128_to_f32`](../../docs/core_catalog/bindings/number.lm2#L11932)

  **Форма вызова [`f128_to_f32`](../../docs/core_catalog/bindings/number.lm2#L11932):**

  ```lm2
  number\float\softfloat\f128_to_f32(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L321)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_538a348f4e11022f).

- [`number\float\f128_to_f64`](../../docs/core_catalog/bindings/number.lm2#L11941)

  **Форма вызова [`f128_to_f64`](../../docs/core_catalog/bindings/number.lm2#L11941):**

  ```lm2
  number\float\softfloat\f128_to_f64(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:322](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L322)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_1bca971257a2f4c7).

- [`number\float\f128_to_i32`](../../docs/core_catalog/bindings/number.lm2#L12908)

  **Форма вызова [`f128_to_i32`](../../docs/core_catalog/bindings/number.lm2#L12908):**

  ```lm2
  number\float\softfloat\f128_to_i32(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:314](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L314)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_c26d786613038bba).

- [`number\float\f128_to_i32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L12848)

  **Форма вызова [`f128_to_i32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L12848):**

  ```lm2
  number\float\softfloat\f128_to_i32_r_minMag(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:318](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L318)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_82c6dfae1e837a3b).

- [`number\float\f128_to_i64`](../../docs/core_catalog/bindings/number.lm2#L12921)

  **Форма вызова [`f128_to_i64`](../../docs/core_catalog/bindings/number.lm2#L12921):**

  ```lm2
  number\float\softfloat\f128_to_i64(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:315](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L315)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_c51bbf6ac76cfb0d).

- [`number\float\f128_to_i64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L12859)

  **Форма вызова [`f128_to_i64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L12859):**

  ```lm2
  number\float\softfloat\f128_to_i64_r_minMag(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:319](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L319)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_03015f5808cacba7).

- [`number\float\f128_to_ui32`](../../docs/core_catalog/bindings/number.lm2#L12934)

  **Форма вызова [`f128_to_ui32`](../../docs/core_catalog/bindings/number.lm2#L12934):**

  ```lm2
  number\float\softfloat\f128_to_ui32(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:312](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L312)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_be678feda884549a).

- [`number\float\f128_to_ui32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L12870)

  **Форма вызова [`f128_to_ui32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L12870):**

  ```lm2
  number\float\softfloat\f128_to_ui32_r_minMag(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:316](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L316)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_ff7fd6ecdfdfdff5).

- [`number\float\f128_to_ui64`](../../docs/core_catalog/bindings/number.lm2#L12947)

  **Форма вызова [`f128_to_ui64`](../../docs/core_catalog/bindings/number.lm2#L12947):**

  ```lm2
  number\float\softfloat\f128_to_ui64(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:313](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L313)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_eeeabac9cea86602).

- [`number\float\f128_to_ui64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L12881)

  **Форма вызова [`f128_to_ui64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L12881):**

  ```lm2
  number\float\softfloat\f128_to_ui64_r_minMag(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L317)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_166b74eb3ea18aa4).

<a id="family-f16"></a>
### 16-битные представления

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1` | Исходное число; в формах с `M` передаётся адрес 80-/128-битного представления. |
| `arg2`, `arg3` | Для `to_i*`, `to_ui*` и `roundToInt`: `arg2` — режим округления, `arg3` — `exact` (отмечать потерю точности). У `_r_minMag` режим фиксирован, `exact` передаётся как `arg2`. |
| `arg2` | Для `to_extF80M`/`to_f128M` `arg2` — выходное представление; у `M_roundToInt` результат записывается через `arg4`. |
| `h`, `f`, `encoded`, `value` | У fp16 вход — 16-битный код либо значение float32. Семейства `ieee` и `alt` используют свои 16-битные форматы. |

- [`number\float\f16_roundToInt`](../../docs/core_catalog/bindings/number.lm2#L13006)

  **Форма вызова [`f16_roundToInt`](../../docs/core_catalog/bindings/number.lm2#L13006):**

  ```lm2
  number\float\softfloat\f16_roundToInt(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L156)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_febe3b1bfaf41f4f).

- [`number\float\f16_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L12058)

  **Форма вызова [`f16_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L12058):**

  ```lm2
  number\float\softfloat\f16_to_extF80(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L151)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_dfc4ff11c45061d1).

- [`number\float\f16_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L13069)

  **Форма вызова [`f16_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L13069):**

  ```lm2
  number\float\softfloat\f16_to_extF80M(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L154)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_6f7e94b216025de0).

- [`number\float\f16_to_f128`](../../docs/core_catalog/bindings/number.lm2#L12067)

  **Форма вызова [`f16_to_f128`](../../docs/core_catalog/bindings/number.lm2#L12067):**

  ```lm2
  number\float\softfloat\f16_to_f128(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L152)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_3aed9e2361e75396).

- [`number\float\f16_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L13080)

  **Форма вызова [`f16_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L13080):**

  ```lm2
  number\float\softfloat\f16_to_f128M(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:155](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L155)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_addf765250d37a86).

- [`number\float\f16_to_f32`](../../docs/core_catalog/bindings/number.lm2#L12076)

  **Форма вызова [`f16_to_f32`](../../docs/core_catalog/bindings/number.lm2#L12076):**

  ```lm2
  number\float\softfloat\f16_to_f32(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L148)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_37a8588cd062157d).

- [`number\float\f16_to_f64`](../../docs/core_catalog/bindings/number.lm2#L12085)

  **Форма вызова [`f16_to_f64`](../../docs/core_catalog/bindings/number.lm2#L12085):**

  ```lm2
  number\float\softfloat\f16_to_f64(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L149)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_5cf6d280930e7ffd).

- [`number\float\f16_to_i32`](../../docs/core_catalog/bindings/number.lm2#L13019)

  **Форма вызова [`f16_to_i32`](../../docs/core_catalog/bindings/number.lm2#L13019):**

  ```lm2
  number\float\softfloat\f16_to_i32(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L142)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_e47e41f55af57379).

- [`number\float\f16_to_i32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L12959)

  **Форма вызова [`f16_to_i32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L12959):**

  ```lm2
  number\float\softfloat\f16_to_i32_r_minMag(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L146)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_aafbfef62f72b831).

- [`number\float\f16_to_i64`](../../docs/core_catalog/bindings/number.lm2#L13032)

  **Форма вызова [`f16_to_i64`](../../docs/core_catalog/bindings/number.lm2#L13032):**

  ```lm2
  number\float\softfloat\f16_to_i64(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L143)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_652e1bb744d6692f).

- [`number\float\f16_to_i64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L12970)

  **Форма вызова [`f16_to_i64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L12970):**

  ```lm2
  number\float\softfloat\f16_to_i64_r_minMag(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L147)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_eec5038a3ae861d2).

- [`number\float\f16_to_ui32`](../../docs/core_catalog/bindings/number.lm2#L13045)

  **Форма вызова [`f16_to_ui32`](../../docs/core_catalog/bindings/number.lm2#L13045):**

  ```lm2
  number\float\softfloat\f16_to_ui32(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L140)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_1a798365d89d4c60).

- [`number\float\f16_to_ui32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L12981)

  **Форма вызова [`f16_to_ui32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L12981):**

  ```lm2
  number\float\softfloat\f16_to_ui32_r_minMag(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L144)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_18fc02fb3415981c).

- [`number\float\f16_to_ui64`](../../docs/core_catalog/bindings/number.lm2#L13058)

  **Форма вызова [`f16_to_ui64`](../../docs/core_catalog/bindings/number.lm2#L13058):**

  ```lm2
  number\float\softfloat\f16_to_ui64(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L141)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_056677fc1f126126).

- [`number\float\f16_to_ui64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L12992)

  **Форма вызова [`f16_to_ui64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L12992):**

  ```lm2
  number\float\softfloat\f16_to_ui64_r_minMag(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L145)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_7a84325ff4a13c28).

- [`number\float\fp16_alt_from_fp32_value`](../../docs/core_catalog/bindings/number.lm2#L11629)

  Преобразуйте битовое число с плавающей запятой 32 в format single precision IEEE в битовое число с плавающей запятой 16 в альтернативном format половинной точности ARM в битовом представлении.

  **Форма вызова [`fp16_alt_from_fp32_value`](../../docs/core_catalog/bindings/number.lm2#L11629):**

  ```lm2
  number\float\fp16\fp16_alt_from_fp32_value(input_f)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [fp16.h:487](https://github.com/Maratyszcza/FP16/blob/782eea126dc5c755827be751a099eb01826175cf/include/fp16/fp16.h#L487) · [fp16.h:494](https://github.com/Maratyszcza/FP16/blob/782eea126dc5c755827be751a099eb01826175cf/include/fp16/fp16.h#L494)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_fp16.ru.md#method-capi_787b339a01eaeb12).

- [`number\float\fp16_alt_to_fp32_bits`](../../docs/core_catalog/bindings/number.lm2#L11592)

  Преобразование битового числа с плавающей запятой 16 в альтернативном format половинной точности ARM в битовом представлении в битное число с плавающей запятой 32 в format single precision IEEE в битовом представлении.

  **Форма вызова [`fp16_alt_to_fp32_bits`](../../docs/core_catalog/bindings/number.lm2#L11592):**

  ```lm2
  number\float\fp16\fp16_alt_to_fp32_bits(input_h)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [fp16.h:313](https://github.com/Maratyszcza/FP16/blob/782eea126dc5c755827be751a099eb01826175cf/include/fp16/fp16.h#L313) · [fp16.h:319](https://github.com/Maratyszcza/FP16/blob/782eea126dc5c755827be751a099eb01826175cf/include/fp16/fp16.h#L319)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_fp16.ru.md#method-capi_e9c66d559c0d3541).

- [`number\float\fp16_alt_to_fp32_value`](../../docs/core_catalog/bindings/number.lm2#L11610)

  Преобразуйте битовое число с плавающей запятой 16 в альтернативном format половинной точности ARM в битовом представлении в битовое число с плавающей запятой 32 в format single precision IEEE.

  **Форма вызова [`fp16_alt_to_fp32_value`](../../docs/core_catalog/bindings/number.lm2#L11610):**

  ```lm2
  number\float\fp16\fp16_alt_to_fp32_value(input_h)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [fp16.h:385](https://github.com/Maratyszcza/FP16/blob/782eea126dc5c755827be751a099eb01826175cf/include/fp16/fp16.h#L385) · [fp16.h:392](https://github.com/Maratyszcza/FP16/blob/782eea126dc5c755827be751a099eb01826175cf/include/fp16/fp16.h#L392)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_fp16.ru.md#method-capi_d4fe9dfd00889900).

- [`number\float\fp16_ieee_from_fp32_value`](../../docs/core_catalog/bindings/number.lm2#L11636)

  Преобразование битового числа с плавающей запятой 32 в format single precision IEEE в битовое число с плавающей запятой 16 в format половинной точности IEEE в битовом представлении.

  **Форма вызова [`fp16_ieee_from_fp32_value`](../../docs/core_catalog/bindings/number.lm2#L11636):**

  ```lm2
  number\float\fp16\fp16_ieee_from_fp32_value(input_f)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [fp16.h:249](https://github.com/Maratyszcza/FP16/blob/782eea126dc5c755827be751a099eb01826175cf/include/fp16/fp16.h#L249) · [fp16.h:256](https://github.com/Maratyszcza/FP16/blob/782eea126dc5c755827be751a099eb01826175cf/include/fp16/fp16.h#L256)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_fp16.ru.md#method-capi_e913ebfed223b8ee).

- [`number\float\fp16_ieee_to_fp32_bits`](../../docs/core_catalog/bindings/number.lm2#L11599)

  Преобразуйте битовое число с плавающей запятой 16 в format половинной точности IEEE в битовом представлении в битовое число с плавающей запятой 32 в format single precision IEEE в битовом представлении.

  **Форма вызова [`fp16_ieee_to_fp32_bits`](../../docs/core_catalog/bindings/number.lm2#L11599):**

  ```lm2
  number\float\fp16\fp16_ieee_to_fp32_bits(input_h)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [fp16.h:27](https://github.com/Maratyszcza/FP16/blob/782eea126dc5c755827be751a099eb01826175cf/include/fp16/fp16.h#L27) · [fp16.h:33](https://github.com/Maratyszcza/FP16/blob/782eea126dc5c755827be751a099eb01826175cf/include/fp16/fp16.h#L33)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_fp16.ru.md#method-capi_28c5f578890d1dbf).

- [`number\float\fp16_ieee_to_fp32_value`](../../docs/core_catalog/bindings/number.lm2#L11617)

  Преобразуйте битовое число с плавающей запятой 16 в format половинной точности IEEE в битовом представлении в число с плавающей запятой 32 в format single precision IEEE.

  **Форма вызова [`fp16_ieee_to_fp32_value`](../../docs/core_catalog/bindings/number.lm2#L11617):**

  ```lm2
  number\float\fp16\fp16_ieee_to_fp32_value(input_h)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [fp16.h:108](https://github.com/Maratyszcza/FP16/blob/782eea126dc5c755827be751a099eb01826175cf/include/fp16/fp16.h#L108) · [fp16.h:115](https://github.com/Maratyszcza/FP16/blob/782eea126dc5c755827be751a099eb01826175cf/include/fp16/fp16.h#L115)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_fp16.ru.md#method-capi_489e42148ed8b5b6).

- [`number\float\lmx_fp16_alt_from_float`](../../docs/core_catalog/bindings/number.lm2#L11645)

  **Форма вызова [`lmx_fp16_alt_from_float`](../../docs/core_catalog/bindings/number.lm2#L11645):**

  ```lm2
  number\float\fp16\lmx_fp16_alt_from_float(input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_fp16.h:8](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/numeric_extra/include/lmx_fp16.h#L8)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_fp16.ru.md#method-capi_116ba00baa7b24a7).

- [`number\float\lmx_fp16_alt_to_float`](../../docs/core_catalog/bindings/number.lm2#L11575)

  **Форма вызова [`lmx_fp16_alt_to_float`](../../docs/core_catalog/bindings/number.lm2#L11575):**

  ```lm2
  number\float\fp16\lmx_fp16_alt_to_float(input_encoded)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_fp16.h:7](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/numeric_extra/include/lmx_fp16.h#L7)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_fp16.ru.md#method-capi_21e753e6992e30af).

- [`number\float\lmx_fp16_ieee_from_float`](../../docs/core_catalog/bindings/number.lm2#L11650)

  **Форма вызова [`lmx_fp16_ieee_from_float`](../../docs/core_catalog/bindings/number.lm2#L11650):**

  ```lm2
  number\float\fp16\lmx_fp16_ieee_from_float(input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_fp16.h:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/numeric_extra/include/lmx_fp16.h#L6)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_fp16.ru.md#method-capi_13a34a69631f0371).

- [`number\float\lmx_fp16_ieee_to_float`](../../docs/core_catalog/bindings/number.lm2#L11581)

  Явные скалярные записи C только для заголовка FP16; родная половина ABI не нужна.

  **Форма вызова [`lmx_fp16_ieee_to_float`](../../docs/core_catalog/bindings/number.lm2#L11581):**

  ```lm2
  number\float\fp16\lmx_fp16_ieee_to_float(input_encoded)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_fp16.h:4](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/numeric_extra/include/lmx_fp16.h#L4) · [lmx_fp16.h:5](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/numeric_extra/include/lmx_fp16.h#L5)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_fp16.ru.md#method-capi_e39a35e284e54833).

<a id="example-capi_e39a35e284e54833"></a>
#### Шаблон вызова: `number\float\lmx_fp16_ieee_to_float`

Декодирование битов IEEE binary16 0x3e00 в точно представимое float 1.5.

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        c.uint16_t: encoded
        return: float
        run:
            return: number\float\lmx_fp16_ieee_to_float(encoded)
```

Нативные входы этого примера:

| Аргумент | Значение и смысл |
| --- | --- |
| `encoded` | `15872` — The uint16_t IEEE binary16 encoding 0x3e00. |

Проверка ожидает нативный результат: `1.5`.

[Пример LMX](../../docs/core_catalog/bindings/numeric_extra_fp16.help.lm2#L46) · [Проверка LMX](../../docs/core_catalog/bindings/numeric_extra_fp16.help.lm2#L59)

Статус исполнения проверок: `NOT_RUN`.

<a id="family-f32"></a>
### Формат binary32

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1` | Исходное число; в формах с `M` передаётся адрес 80-/128-битного представления. |
| `arg2`, `arg3` | Для `to_i*`, `to_ui*` и `roundToInt`: `arg2` — режим округления, `arg3` — `exact` (отмечать потерю точности). У `_r_minMag` режим фиксирован, `exact` передаётся как `arg2`. |
| `arg2` | Для `to_extF80M`/`to_f128M` `arg2` — выходное представление; у `M_roundToInt` результат записывается через `arg4`. |

- [`number\float\f32_roundToInt`](../../docs/core_catalog/bindings/number.lm2#L13139)

  **Форма вызова [`f32_roundToInt`](../../docs/core_catalog/bindings/number.lm2#L13139):**

  ```lm2
  number\float\softfloat\f32_roundToInt(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:191](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L191)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_4994121b4e3246b2).

- [`number\float\f32_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L12202)

  **Форма вызова [`f32_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L12202):**

  ```lm2
  number\float\softfloat\f32_to_extF80(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L186)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_849c49e7bb0fc719).

- [`number\float\f32_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L13202)

  **Форма вызова [`f32_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L13202):**

  ```lm2
  number\float\softfloat\f32_to_extF80M(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:189](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L189)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_66e23123cc04b97a).

- [`number\float\f32_to_f128`](../../docs/core_catalog/bindings/number.lm2#L12211)

  **Форма вызова [`f32_to_f128`](../../docs/core_catalog/bindings/number.lm2#L12211):**

  ```lm2
  number\float\softfloat\f32_to_f128(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L187)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_3e1627ba868a04fc).

- [`number\float\f32_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L13213)

  **Форма вызова [`f32_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L13213):**

  ```lm2
  number\float\softfloat\f32_to_f128M(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:190](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L190)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_89df8c77abc0ff83).

- [`number\float\f32_to_f16`](../../docs/core_catalog/bindings/number.lm2#L12220)

  **Форма вызова [`f32_to_f16`](../../docs/core_catalog/bindings/number.lm2#L12220):**

  ```lm2
  number\float\softfloat\f32_to_f16(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L183)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_28aad585384401b0).

- [`number\float\f32_to_f64`](../../docs/core_catalog/bindings/number.lm2#L12229)

  **Форма вызова [`f32_to_f64`](../../docs/core_catalog/bindings/number.lm2#L12229):**

  ```lm2
  number\float\softfloat\f32_to_f64(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L184)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_7db3420859b1d046).

- [`number\float\f32_to_i32`](../../docs/core_catalog/bindings/number.lm2#L13152)

  **Форма вызова [`f32_to_i32`](../../docs/core_catalog/bindings/number.lm2#L13152):**

  ```lm2
  number\float\softfloat\f32_to_i32(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L177)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_0b828faba2b87286).

- [`number\float\f32_to_i32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L13092)

  **Форма вызова [`f32_to_i32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L13092):**

  ```lm2
  number\float\softfloat\f32_to_i32_r_minMag(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L181)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_63eb69b936060ee4).

- [`number\float\f32_to_i64`](../../docs/core_catalog/bindings/number.lm2#L13165)

  **Форма вызова [`f32_to_i64`](../../docs/core_catalog/bindings/number.lm2#L13165):**

  ```lm2
  number\float\softfloat\f32_to_i64(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L178)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_ddb89d6aa8b44a28).

- [`number\float\f32_to_i64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L13103)

  **Форма вызова [`f32_to_i64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L13103):**

  ```lm2
  number\float\softfloat\f32_to_i64_r_minMag(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:182](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L182)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_3f52f440eb3a21f2).

- [`number\float\f32_to_ui32`](../../docs/core_catalog/bindings/number.lm2#L13178)

  **Форма вызова [`f32_to_ui32`](../../docs/core_catalog/bindings/number.lm2#L13178):**

  ```lm2
  number\float\softfloat\f32_to_ui32(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L175)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_2028477b5d6154df).

- [`number\float\f32_to_ui32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L13114)

  **Форма вызова [`f32_to_ui32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L13114):**

  ```lm2
  number\float\softfloat\f32_to_ui32_r_minMag(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:179](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L179)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_98a289244468c645).

- [`number\float\f32_to_ui64`](../../docs/core_catalog/bindings/number.lm2#L13191)

  **Форма вызова [`f32_to_ui64`](../../docs/core_catalog/bindings/number.lm2#L13191):**

  ```lm2
  number\float\softfloat\f32_to_ui64(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L176)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_d8aa5f118dccb1ad).

- [`number\float\f32_to_ui64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L13125)

  **Форма вызова [`f32_to_ui64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L13125):**

  ```lm2
  number\float\softfloat\f32_to_ui64_r_minMag(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:180](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L180)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_236609e67e664ff8).

<a id="family-f64"></a>
### Формат binary64

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1` | Исходное число; в формах с `M` передаётся адрес 80-/128-битного представления. |
| `arg2`, `arg3` | Для `to_i*`, `to_ui*` и `roundToInt`: `arg2` — режим округления, `arg3` — `exact` (отмечать потерю точности). У `_r_minMag` режим фиксирован, `exact` передаётся как `arg2`. |
| `arg2` | Для `to_extF80M`/`to_f128M` `arg2` — выходное представление; у `M_roundToInt` результат записывается через `arg4`. |

- [`number\float\f64_roundToInt`](../../docs/core_catalog/bindings/number.lm2#L13272)

  **Форма вызова [`f64_roundToInt`](../../docs/core_catalog/bindings/number.lm2#L13272):**

  ```lm2
  number\float\softfloat\f64_roundToInt(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:226](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L226)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_4819eb8bf0337227).

- [`number\float\f64_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L12346)

  **Форма вызова [`f64_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L12346):**

  ```lm2
  number\float\softfloat\f64_to_extF80(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:221](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L221)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_38eafd6b6a8d08af).

- [`number\float\f64_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L13335)

  **Форма вызова [`f64_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L13335):**

  ```lm2
  number\float\softfloat\f64_to_extF80M(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:224](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L224)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_aca2746ce08ddcac).

- [`number\float\f64_to_f128`](../../docs/core_catalog/bindings/number.lm2#L12355)

  **Форма вызова [`f64_to_f128`](../../docs/core_catalog/bindings/number.lm2#L12355):**

  ```lm2
  number\float\softfloat\f64_to_f128(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:222](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L222)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_ea491535809c2176).

- [`number\float\f64_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L13346)

  **Форма вызова [`f64_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L13346):**

  ```lm2
  number\float\softfloat\f64_to_f128M(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L225)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_3350cba54d40e24a).

- [`number\float\f64_to_f16`](../../docs/core_catalog/bindings/number.lm2#L12364)

  **Форма вызова [`f64_to_f16`](../../docs/core_catalog/bindings/number.lm2#L12364):**

  ```lm2
  number\float\softfloat\f64_to_f16(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:218](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L218)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_daba76c8b437021a).

- [`number\float\f64_to_f32`](../../docs/core_catalog/bindings/number.lm2#L12373)

  **Форма вызова [`f64_to_f32`](../../docs/core_catalog/bindings/number.lm2#L12373):**

  ```lm2
  number\float\softfloat\f64_to_f32(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:219](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L219)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_2469eaac1af29340).

- [`number\float\f64_to_i32`](../../docs/core_catalog/bindings/number.lm2#L13285)

  **Форма вызова [`f64_to_i32`](../../docs/core_catalog/bindings/number.lm2#L13285):**

  ```lm2
  number\float\softfloat\f64_to_i32(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:212](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L212)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_b39fc24050b99e8f).

- [`number\float\f64_to_i32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L13225)

  **Форма вызова [`f64_to_i32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L13225):**

  ```lm2
  number\float\softfloat\f64_to_i32_r_minMag(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:216](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L216)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_4c7ece6c702a4992).

- [`number\float\f64_to_i64`](../../docs/core_catalog/bindings/number.lm2#L13298)

  **Форма вызова [`f64_to_i64`](../../docs/core_catalog/bindings/number.lm2#L13298):**

  ```lm2
  number\float\softfloat\f64_to_i64(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L213)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_54311251a136ed87).

- [`number\float\f64_to_i64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L13236)

  **Форма вызова [`f64_to_i64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L13236):**

  ```lm2
  number\float\softfloat\f64_to_i64_r_minMag(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L217)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_0970eaa65dfa1645).

- [`number\float\f64_to_ui32`](../../docs/core_catalog/bindings/number.lm2#L13311)

  **Форма вызова [`f64_to_ui32`](../../docs/core_catalog/bindings/number.lm2#L13311):**

  ```lm2
  number\float\softfloat\f64_to_ui32(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:210](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L210)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_47df121659794e20).

- [`number\float\f64_to_ui32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L13247)

  **Форма вызова [`f64_to_ui32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L13247):**

  ```lm2
  number\float\softfloat\f64_to_ui32_r_minMag(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:214](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L214)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_bb35110b97238306).

- [`number\float\f64_to_ui64`](../../docs/core_catalog/bindings/number.lm2#L13324)

  **Форма вызова [`f64_to_ui64`](../../docs/core_catalog/bindings/number.lm2#L13324):**

  ```lm2
  number\float\softfloat\f64_to_ui64(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L211)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_3dff10b9188e7a36).

- [`number\float\f64_to_ui64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L13258)

  **Форма вызова [`f64_to_ui64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L13258):**

  ```lm2
  number\float\softfloat\f64_to_ui64_r_minMag(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:215](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L215)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_7a3ff5f38ab3dadf).

<a id="family-integers"></a>
### Целые числа

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1` | Целое входное значение соответствующей знаковости и разрядности. |
| `arg2` | В `to_extF80M`/`to_f128M` — место для выходного представления; прочие формы возвращают число значением. |

- [`number\float\i32_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L12383)

  **Форма вызова [`i32_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L12383):**

  ```lm2
  number\float\softfloat\i32_to_extF80(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L122)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_10b19992bd17699f).

- [`number\float\i32_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L13357)

  **Форма вызова [`i32_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L13357):**

  ```lm2
  number\float\softfloat\i32_to_extF80M(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L125)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_fcb4719d2ce6005d).

- [`number\float\i32_to_f128`](../../docs/core_catalog/bindings/number.lm2#L12392)

  **Форма вызова [`i32_to_f128`](../../docs/core_catalog/bindings/number.lm2#L12392):**

  ```lm2
  number\float\softfloat\i32_to_f128(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L123)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_5af0a93eec380674).

- [`number\float\i32_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L13368)

  **Форма вызова [`i32_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L13368):**

  ```lm2
  number\float\softfloat\i32_to_f128M(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L126)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_df25cf787b40def7).

- [`number\float\i32_to_f16`](../../docs/core_catalog/bindings/number.lm2#L12401)

  **Форма вызова [`i32_to_f16`](../../docs/core_catalog/bindings/number.lm2#L12401):**

  ```lm2
  number\float\softfloat\i32_to_f16(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L118)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_22bda176c9691dbc).

- [`number\float\i32_to_f32`](../../docs/core_catalog/bindings/number.lm2#L12410)

  **Форма вызова [`i32_to_f32`](../../docs/core_catalog/bindings/number.lm2#L12410):**

  ```lm2
  number\float\softfloat\i32_to_f32(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L119)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_5ed3a4857704fb89).

- [`number\float\i32_to_f64`](../../docs/core_catalog/bindings/number.lm2#L12419)

  **Форма вызова [`i32_to_f64`](../../docs/core_catalog/bindings/number.lm2#L12419):**

  ```lm2
  number\float\softfloat\i32_to_f64(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L120)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_1a08f820bca338b0).

- [`number\float\i64_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L12429)

  **Форма вызова [`i64_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L12429):**

  ```lm2
  number\float\softfloat\i64_to_extF80(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L131)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_f78e2183c87fc9ea).

- [`number\float\i64_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L13379)

  **Форма вызова [`i64_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L13379):**

  ```lm2
  number\float\softfloat\i64_to_extF80M(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L134)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_5863428645b2266f).

- [`number\float\i64_to_f128`](../../docs/core_catalog/bindings/number.lm2#L12438)

  **Форма вызова [`i64_to_f128`](../../docs/core_catalog/bindings/number.lm2#L12438):**

  ```lm2
  number\float\softfloat\i64_to_f128(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L132)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_7c4d4013721787be).

- [`number\float\i64_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L13390)

  **Форма вызова [`i64_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L13390):**

  ```lm2
  number\float\softfloat\i64_to_f128M(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L135)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_42151f4d9d1e3575).

- [`number\float\i64_to_f16`](../../docs/core_catalog/bindings/number.lm2#L12447)

  **Форма вызова [`i64_to_f16`](../../docs/core_catalog/bindings/number.lm2#L12447):**

  ```lm2
  number\float\softfloat\i64_to_f16(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_032dcfbe10dfe46c).

- [`number\float\i64_to_f32`](../../docs/core_catalog/bindings/number.lm2#L12456)

  **Форма вызова [`i64_to_f32`](../../docs/core_catalog/bindings/number.lm2#L12456):**

  ```lm2
  number\float\softfloat\i64_to_f32(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L128)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_081060c4cf847de7).

- [`number\float\i64_to_f64`](../../docs/core_catalog/bindings/number.lm2#L12465)

  **Форма вызова [`i64_to_f64`](../../docs/core_catalog/bindings/number.lm2#L12465):**

  ```lm2
  number\float\softfloat\i64_to_f64(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L129)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_1a54e23e7563eaa6).

- [`number\float\ui32_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L12631)

  **Форма вызова [`ui32_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L12631):**

  ```lm2
  number\float\softfloat\ui32_to_extF80(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L104)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_722ab3432edc31dc).

- [`number\float\ui32_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L13768)

  **Форма вызова [`ui32_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L13768):**

  ```lm2
  number\float\softfloat\ui32_to_extF80M(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L107)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_282ff5ae017532f1).

- [`number\float\ui32_to_f128`](../../docs/core_catalog/bindings/number.lm2#L12640)

  **Форма вызова [`ui32_to_f128`](../../docs/core_catalog/bindings/number.lm2#L12640):**

  ```lm2
  number\float\softfloat\ui32_to_f128(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L105)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_b2a4324e0d66d0a3).

- [`number\float\ui32_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L13779)

  **Форма вызова [`ui32_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L13779):**

  ```lm2
  number\float\softfloat\ui32_to_f128M(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L108)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_ee11b7af19d433fd).

- [`number\float\ui32_to_f16`](../../docs/core_catalog/bindings/number.lm2#L12649)

  **Форма вызова [`ui32_to_f16`](../../docs/core_catalog/bindings/number.lm2#L12649):**

  ```lm2
  number\float\softfloat\ui32_to_f16(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L100)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_8bfbdb6e8f845964).

- [`number\float\ui32_to_f32`](../../docs/core_catalog/bindings/number.lm2#L12658)

  **Форма вызова [`ui32_to_f32`](../../docs/core_catalog/bindings/number.lm2#L12658):**

  ```lm2
  number\float\softfloat\ui32_to_f32(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L101)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_99742a7a9cfc8820).

- [`number\float\ui32_to_f64`](../../docs/core_catalog/bindings/number.lm2#L12667)

  **Форма вызова [`ui32_to_f64`](../../docs/core_catalog/bindings/number.lm2#L12667):**

  ```lm2
  number\float\softfloat\ui32_to_f64(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L102)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_52f05f046b9e3296).

- [`number\float\ui64_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L12677)

  **Форма вызова [`ui64_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L12677):**

  ```lm2
  number\float\softfloat\ui64_to_extF80(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L113)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_e8bdc436e2c60340).

- [`number\float\ui64_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L13790)

  **Форма вызова [`ui64_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L13790):**

  ```lm2
  number\float\softfloat\ui64_to_extF80M(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L116)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_2f3df2b04b59a405).

- [`number\float\ui64_to_f128`](../../docs/core_catalog/bindings/number.lm2#L12686)

  **Форма вызова [`ui64_to_f128`](../../docs/core_catalog/bindings/number.lm2#L12686):**

  ```lm2
  number\float\softfloat\ui64_to_f128(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L114)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_e31075d1ac295b39).

- [`number\float\ui64_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L13801)

  **Форма вызова [`ui64_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L13801):**

  ```lm2
  number\float\softfloat\ui64_to_f128M(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L117)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_b5e816686d88197b).

- [`number\float\ui64_to_f16`](../../docs/core_catalog/bindings/number.lm2#L12695)

  **Форма вызова [`ui64_to_f16`](../../docs/core_catalog/bindings/number.lm2#L12695):**

  ```lm2
  number\float\softfloat\ui64_to_f16(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L109)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_2eae39082113d72b).

- [`number\float\ui64_to_f32`](../../docs/core_catalog/bindings/number.lm2#L12704)

  **Форма вызова [`ui64_to_f32`](../../docs/core_catalog/bindings/number.lm2#L12704):**

  ```lm2
  number\float\softfloat\ui64_to_f32(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L110)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_06912acde5b8bfcf).

- [`number\float\ui64_to_f64`](../../docs/core_catalog/bindings/number.lm2#L12713)

  **Форма вызова [`ui64_to_f64`](../../docs/core_catalog/bindings/number.lm2#L12713):**

  ```lm2
  number\float\softfloat\ui64_to_f64(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L111)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_3257adc27c9c1541).

<a id="purpose-comparison"></a>
## Сравнение и классификация чисел


<a id="family-f80-2"></a>
### Расширенный 80-битный формат

**Аргументы:** `arg1`, `arg2` — Сравниваемые числа; `isSignalingNaN` получает только `arg1`. В `M`-формах оба операнда передаются адресами.

- [`number\float\extF80M_eq`](../../docs/core_catalog/bindings/number.lm2#L12477)

  **Форма вызова [`extF80M_eq`](../../docs/core_catalog/bindings/number.lm2#L12477):**

  ```lm2
  number\float\softfloat\extF80M_eq(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L300)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_9c10f0333a91d9a1).

- [`number\float\extF80M_eq_signaling`](../../docs/core_catalog/bindings/number.lm2#L12483)

  **Форма вызова [`extF80M_eq_signaling`](../../docs/core_catalog/bindings/number.lm2#L12483):**

  ```lm2
  number\float\softfloat\extF80M_eq_signaling(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:303](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L303)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_e22a675c48404dea).

- [`number\float\extF80M_isSignalingNaN`](../../docs/core_catalog/bindings/number.lm2#L12516)

  **Форма вызова [`extF80M_isSignalingNaN`](../../docs/core_catalog/bindings/number.lm2#L12516):**

  ```lm2
  number\float\softfloat\extF80M_isSignalingNaN(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:306](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L306)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_53f0887eb8142be3).

- [`number\float\extF80M_le`](../../docs/core_catalog/bindings/number.lm2#L12489)

  **Форма вызова [`extF80M_le`](../../docs/core_catalog/bindings/number.lm2#L12489):**

  ```lm2
  number\float\softfloat\extF80M_le(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:301](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L301)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_4cb8d3c3b0a5f3cd).

- [`number\float\extF80M_le_quiet`](../../docs/core_catalog/bindings/number.lm2#L12495)

  **Форма вызова [`extF80M_le_quiet`](../../docs/core_catalog/bindings/number.lm2#L12495):**

  ```lm2
  number\float\softfloat\extF80M_le_quiet(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:304](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L304)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_ca16ee433bf305b2).

- [`number\float\extF80M_lt`](../../docs/core_catalog/bindings/number.lm2#L12501)

  **Форма вызова [`extF80M_lt`](../../docs/core_catalog/bindings/number.lm2#L12501):**

  ```lm2
  number\float\softfloat\extF80M_lt(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:302](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L302)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_a69c627293310b0b).

- [`number\float\extF80M_lt_quiet`](../../docs/core_catalog/bindings/number.lm2#L12507)

  **Форма вызова [`extF80M_lt_quiet`](../../docs/core_catalog/bindings/number.lm2#L12507):**

  ```lm2
  number\float\softfloat\extF80M_lt_quiet(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:305](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L305)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_1e24a37a703d0176).

- [`number\float\extF80_eq`](../../docs/core_catalog/bindings/number.lm2#L11722)

  **Форма вызова [`extF80_eq`](../../docs/core_catalog/bindings/number.lm2#L11722):**

  ```lm2
  number\float\softfloat\extF80_eq(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:271](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L271)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_4927f978f652b68d).

- [`number\float\extF80_eq_signaling`](../../docs/core_catalog/bindings/number.lm2#L11728)

  **Форма вызова [`extF80_eq_signaling`](../../docs/core_catalog/bindings/number.lm2#L11728):**

  ```lm2
  number\float\softfloat\extF80_eq_signaling(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:274](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L274)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_f2c93a4c8c3dc3b9).

- [`number\float\extF80_isSignalingNaN`](../../docs/core_catalog/bindings/number.lm2#L11761)

  **Форма вызова [`extF80_isSignalingNaN`](../../docs/core_catalog/bindings/number.lm2#L11761):**

  ```lm2
  number\float\softfloat\extF80_isSignalingNaN(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L277)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_e7f3d13c0dab62a7).

- [`number\float\extF80_le`](../../docs/core_catalog/bindings/number.lm2#L11734)

  **Форма вызова [`extF80_le`](../../docs/core_catalog/bindings/number.lm2#L11734):**

  ```lm2
  number\float\softfloat\extF80_le(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:272](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L272)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_2fb942029a90981d).

- [`number\float\extF80_le_quiet`](../../docs/core_catalog/bindings/number.lm2#L11740)

  **Форма вызова [`extF80_le_quiet`](../../docs/core_catalog/bindings/number.lm2#L11740):**

  ```lm2
  number\float\softfloat\extF80_le_quiet(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:275](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L275)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_1bf2f94eeb71d1c3).

- [`number\float\extF80_lt`](../../docs/core_catalog/bindings/number.lm2#L11746)

  **Форма вызова [`extF80_lt`](../../docs/core_catalog/bindings/number.lm2#L11746):**

  ```lm2
  number\float\softfloat\extF80_lt(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:273](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L273)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_d67e2002221dfbe5).

- [`number\float\extF80_lt_quiet`](../../docs/core_catalog/bindings/number.lm2#L11752)

  **Форма вызова [`extF80_lt_quiet`](../../docs/core_catalog/bindings/number.lm2#L11752):**

  ```lm2
  number\float\softfloat\extF80_lt_quiet(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L276)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_938ef553ab52c13d).

<a id="family-f128-2"></a>
### Формат binary128

**Аргументы:** `arg1`, `arg2` — Сравниваемые числа; `isSignalingNaN` получает только `arg1`. В `M`-формах оба операнда передаются адресами.

- [`number\float\f128M_eq`](../../docs/core_catalog/bindings/number.lm2#L12555)

  **Форма вызова [`f128M_eq`](../../docs/core_catalog/bindings/number.lm2#L12555):**

  ```lm2
  number\float\softfloat\f128M_eq(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L363)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_367e49654803618c).

- [`number\float\f128M_eq_signaling`](../../docs/core_catalog/bindings/number.lm2#L12561)

  **Форма вызова [`f128M_eq_signaling`](../../docs/core_catalog/bindings/number.lm2#L12561):**

  ```lm2
  number\float\softfloat\f128M_eq_signaling(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:366](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L366)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_9ffe5a187fec92f8).

- [`number\float\f128M_isSignalingNaN`](../../docs/core_catalog/bindings/number.lm2#L12594)

  **Форма вызова [`f128M_isSignalingNaN`](../../docs/core_catalog/bindings/number.lm2#L12594):**

  ```lm2
  number\float\softfloat\f128M_isSignalingNaN(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:369](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L369)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_5e30659d2e11738f).

- [`number\float\f128M_le`](../../docs/core_catalog/bindings/number.lm2#L12567)

  **Форма вызова [`f128M_le`](../../docs/core_catalog/bindings/number.lm2#L12567):**

  ```lm2
  number\float\softfloat\f128M_le(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:364](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L364)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_16e05efc015b3bbf).

- [`number\float\f128M_le_quiet`](../../docs/core_catalog/bindings/number.lm2#L12573)

  **Форма вызова [`f128M_le_quiet`](../../docs/core_catalog/bindings/number.lm2#L12573):**

  ```lm2
  number\float\softfloat\f128M_le_quiet(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:367](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L367)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_78b28f0b8494876f).

- [`number\float\f128M_lt`](../../docs/core_catalog/bindings/number.lm2#L12579)

  **Форма вызова [`f128M_lt`](../../docs/core_catalog/bindings/number.lm2#L12579):**

  ```lm2
  number\float\softfloat\f128M_lt(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:365](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L365)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_75a53630764a7267).

- [`number\float\f128M_lt_quiet`](../../docs/core_catalog/bindings/number.lm2#L12585)

  **Форма вызова [`f128M_lt_quiet`](../../docs/core_catalog/bindings/number.lm2#L12585):**

  ```lm2
  number\float\softfloat\f128M_lt_quiet(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:368](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L368)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_1165404494c28f93).

- [`number\float\f128_eq`](../../docs/core_catalog/bindings/number.lm2#L11866)

  **Форма вызова [`f128_eq`](../../docs/core_catalog/bindings/number.lm2#L11866):**

  ```lm2
  number\float\softfloat\f128_eq(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:332](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L332)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_21bab0c7a628db79).

- [`number\float\f128_eq_signaling`](../../docs/core_catalog/bindings/number.lm2#L11872)

  **Форма вызова [`f128_eq_signaling`](../../docs/core_catalog/bindings/number.lm2#L11872):**

  ```lm2
  number\float\softfloat\f128_eq_signaling(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L335)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_a4eae39389ab0bdc).

- [`number\float\f128_isSignalingNaN`](../../docs/core_catalog/bindings/number.lm2#L11905)

  **Форма вызова [`f128_isSignalingNaN`](../../docs/core_catalog/bindings/number.lm2#L11905):**

  ```lm2
  number\float\softfloat\f128_isSignalingNaN(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L338)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_28cd63699e3b2710).

- [`number\float\f128_le`](../../docs/core_catalog/bindings/number.lm2#L11878)

  **Форма вызова [`f128_le`](../../docs/core_catalog/bindings/number.lm2#L11878):**

  ```lm2
  number\float\softfloat\f128_le(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L333)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_e03647c6046b8b6b).

- [`number\float\f128_le_quiet`](../../docs/core_catalog/bindings/number.lm2#L11884)

  **Форма вызова [`f128_le_quiet`](../../docs/core_catalog/bindings/number.lm2#L11884):**

  ```lm2
  number\float\softfloat\f128_le_quiet(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:336](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L336)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_c034cf49c61de0ba).

- [`number\float\f128_lt`](../../docs/core_catalog/bindings/number.lm2#L11890)

  **Форма вызова [`f128_lt`](../../docs/core_catalog/bindings/number.lm2#L11890):**

  ```lm2
  number\float\softfloat\f128_lt(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:334](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L334)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_f4a88891c2ff3da4).

- [`number\float\f128_lt_quiet`](../../docs/core_catalog/bindings/number.lm2#L11896)

  **Форма вызова [`f128_lt_quiet`](../../docs/core_catalog/bindings/number.lm2#L11896):**

  ```lm2
  number\float\softfloat\f128_lt_quiet(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:337](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L337)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_1f57d8d5e6c976a2).

<a id="family-f16-2"></a>
### 16-битные представления

**Аргументы:** `arg1`, `arg2` — Сравниваемые числа; `isSignalingNaN` получает только `arg1`. В `M`-формах оба операнда передаются адресами.

- [`number\float\f16_eq`](../../docs/core_catalog/bindings/number.lm2#L12010)

  **Форма вызова [`f16_eq`](../../docs/core_catalog/bindings/number.lm2#L12010):**

  ```lm2
  number\float\softfloat\f16_eq(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:164](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L164)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_1e5ece3dd9a6085b).

- [`number\float\f16_eq_signaling`](../../docs/core_catalog/bindings/number.lm2#L12016)

  **Форма вызова [`f16_eq_signaling`](../../docs/core_catalog/bindings/number.lm2#L12016):**

  ```lm2
  number\float\softfloat\f16_eq_signaling(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L167)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_2cedf6ac2fef4200).

- [`number\float\f16_isSignalingNaN`](../../docs/core_catalog/bindings/number.lm2#L12049)

  **Форма вызова [`f16_isSignalingNaN`](../../docs/core_catalog/bindings/number.lm2#L12049):**

  ```lm2
  number\float\softfloat\f16_isSignalingNaN(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L170)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_eeb4e8e65c25d83e).

- [`number\float\f16_le`](../../docs/core_catalog/bindings/number.lm2#L12022)

  **Форма вызова [`f16_le`](../../docs/core_catalog/bindings/number.lm2#L12022):**

  ```lm2
  number\float\softfloat\f16_le(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L165)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_53f4e66b4d14c5ec).

- [`number\float\f16_le_quiet`](../../docs/core_catalog/bindings/number.lm2#L12028)

  **Форма вызова [`f16_le_quiet`](../../docs/core_catalog/bindings/number.lm2#L12028):**

  ```lm2
  number\float\softfloat\f16_le_quiet(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L168)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_c38367ae37aafbb7).

- [`number\float\f16_lt`](../../docs/core_catalog/bindings/number.lm2#L12034)

  **Форма вызова [`f16_lt`](../../docs/core_catalog/bindings/number.lm2#L12034):**

  ```lm2
  number\float\softfloat\f16_lt(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:166](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L166)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_b33be2445b6e9bdc).

- [`number\float\f16_lt_quiet`](../../docs/core_catalog/bindings/number.lm2#L12040)

  **Форма вызова [`f16_lt_quiet`](../../docs/core_catalog/bindings/number.lm2#L12040):**

  ```lm2
  number\float\softfloat\f16_lt_quiet(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L169)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_9a47e8520825d2af).

<a id="family-f32-2"></a>
### Формат binary32

**Аргументы:** `arg1`, `arg2` — Сравниваемые числа; `isSignalingNaN` получает только `arg1`. В `M`-формах оба операнда передаются адресами.

- [`number\float\f32_eq`](../../docs/core_catalog/bindings/number.lm2#L12154)

  **Форма вызова [`f32_eq`](../../docs/core_catalog/bindings/number.lm2#L12154):**

  ```lm2
  number\float\softfloat\f32_eq(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L199)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_fd52152f1afd7d6e).

- [`number\float\f32_eq_signaling`](../../docs/core_catalog/bindings/number.lm2#L12160)

  **Форма вызова [`f32_eq_signaling`](../../docs/core_catalog/bindings/number.lm2#L12160):**

  ```lm2
  number\float\softfloat\f32_eq_signaling(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:202](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L202)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_0de97c8e36c23621).

- [`number\float\f32_isSignalingNaN`](../../docs/core_catalog/bindings/number.lm2#L12193)

  **Форма вызова [`f32_isSignalingNaN`](../../docs/core_catalog/bindings/number.lm2#L12193):**

  ```lm2
  number\float\softfloat\f32_isSignalingNaN(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:205](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L205)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_85f75ff6579b686d).

- [`number\float\f32_le`](../../docs/core_catalog/bindings/number.lm2#L12166)

  **Форма вызова [`f32_le`](../../docs/core_catalog/bindings/number.lm2#L12166):**

  ```lm2
  number\float\softfloat\f32_le(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:200](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L200)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_7f0c90ad9c95c5e7).

- [`number\float\f32_le_quiet`](../../docs/core_catalog/bindings/number.lm2#L12172)

  **Форма вызова [`f32_le_quiet`](../../docs/core_catalog/bindings/number.lm2#L12172):**

  ```lm2
  number\float\softfloat\f32_le_quiet(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L203)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_b381e09c412785d5).

- [`number\float\f32_lt`](../../docs/core_catalog/bindings/number.lm2#L12178)

  **Форма вызова [`f32_lt`](../../docs/core_catalog/bindings/number.lm2#L12178):**

  ```lm2
  number\float\softfloat\f32_lt(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:201](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L201)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_514e1c00bc14146b).

- [`number\float\f32_lt_quiet`](../../docs/core_catalog/bindings/number.lm2#L12184)

  **Форма вызова [`f32_lt_quiet`](../../docs/core_catalog/bindings/number.lm2#L12184):**

  ```lm2
  number\float\softfloat\f32_lt_quiet(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:204](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L204)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_afcb79a64d31dccf).

<a id="example-capi_fd52152f1afd7d6e"></a>
#### Шаблон вызова: `number\float\f32_eq`

Сравнение binary32 +0 и -0: по IEEE эти нули равны.

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        c.float32_t: arg1
        c.float32_t: arg2
        return: c.bool
        run:
            return: number\float\f32_eq(arg1 arg2)
```

Нативные входы этого примера:

| Аргумент | Значение и смысл |
| --- | --- |
| `arg1` | An admitted float32_t with member v=0x00000000. |
| `arg2` | An admitted float32_t with member v=0x80000000. |

Условия этого примера:

- Resolve the exact float32_t aggregate layout; do not substitute host float arguments. The Boolean result uses the pinned _Bool ABI.

Проверка ожидает нативный результат: `1`.

[Пример LMX](../../docs/core_catalog/bindings/numeric_extra_softfloat.help.lm2#L50) · [Проверка LMX](../../docs/core_catalog/bindings/numeric_extra_softfloat.help.lm2#L64)

Статус исполнения проверок: `NOT_RUN`.

<a id="family-f64-2"></a>
### Формат binary64

**Аргументы:** `arg1`, `arg2` — Сравниваемые числа; `isSignalingNaN` получает только `arg1`. В `M`-формах оба операнда передаются адресами.

- [`number\float\f64_eq`](../../docs/core_catalog/bindings/number.lm2#L12298)

  **Форма вызова [`f64_eq`](../../docs/core_catalog/bindings/number.lm2#L12298):**

  ```lm2
  number\float\softfloat\f64_eq(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L234)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_313bcb4f4ad97903).

- [`number\float\f64_eq_signaling`](../../docs/core_catalog/bindings/number.lm2#L12304)

  **Форма вызова [`f64_eq_signaling`](../../docs/core_catalog/bindings/number.lm2#L12304):**

  ```lm2
  number\float\softfloat\f64_eq_signaling(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:237](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L237)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_74b0c44f609a993c).

- [`number\float\f64_isSignalingNaN`](../../docs/core_catalog/bindings/number.lm2#L12337)

  **Форма вызова [`f64_isSignalingNaN`](../../docs/core_catalog/bindings/number.lm2#L12337):**

  ```lm2
  number\float\softfloat\f64_isSignalingNaN(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L240)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_4e35b65da2f7a2ec).

- [`number\float\f64_le`](../../docs/core_catalog/bindings/number.lm2#L12310)

  **Форма вызова [`f64_le`](../../docs/core_catalog/bindings/number.lm2#L12310):**

  ```lm2
  number\float\softfloat\f64_le(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:235](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L235)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_f724c59f96d68642).

- [`number\float\f64_le_quiet`](../../docs/core_catalog/bindings/number.lm2#L12316)

  **Форма вызова [`f64_le_quiet`](../../docs/core_catalog/bindings/number.lm2#L12316):**

  ```lm2
  number\float\softfloat\f64_le_quiet(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:238](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L238)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_7989ee3a62904c78).

- [`number\float\f64_lt`](../../docs/core_catalog/bindings/number.lm2#L12322)

  **Форма вызова [`f64_lt`](../../docs/core_catalog/bindings/number.lm2#L12322):**

  ```lm2
  number\float\softfloat\f64_lt(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:236](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L236)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_3fa1483a4dbf58de).

- [`number\float\f64_lt_quiet`](../../docs/core_catalog/bindings/number.lm2#L12328)

  **Форма вызова [`f64_lt_quiet`](../../docs/core_catalog/bindings/number.lm2#L12328):**

  ```lm2
  number\float\softfloat\f64_lt_quiet(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:239](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L239)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_8e42d57607521465).

<a id="purpose-arithmetic"></a>
## Арифметика

Режим округления и флаги исключений SoftFloat относятся к программной арифметике. После вычисления флаги показывают, например, неточный результат, переполнение или деление на ноль.


<a id="family-f80-3"></a>
### Расширенный 80-битный формат

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1`, `arg2` | Первый и второй операнды. В `M`-формах передаются адреса их представлений. |
| `arg3` | В обычном `mulAdd` `arg3` — третье слагаемое. В `M_add/sub/mul/div/rem` `arg3` — результат; в `M_mulAdd` третье значение — `arg3`, результат — `arg4`. |

- [`number\float\extF80M_add`](../../docs/core_catalog/bindings/number.lm2#L13516)

  **Форма вызова [`extF80M_add`](../../docs/core_catalog/bindings/number.lm2#L13516):**

  ```lm2
  number\float\softfloat\extF80M_add(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L294)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_94277bf8aba65950).

- [`number\float\extF80M_div`](../../docs/core_catalog/bindings/number.lm2#L13523)

  **Форма вызова [`extF80M_div`](../../docs/core_catalog/bindings/number.lm2#L13523):**

  ```lm2
  number\float\softfloat\extF80M_div(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:297](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L297)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_db92bdb30b64849a).

- [`number\float\extF80M_mul`](../../docs/core_catalog/bindings/number.lm2#L13530)

  **Форма вызова [`extF80M_mul`](../../docs/core_catalog/bindings/number.lm2#L13530):**

  ```lm2
  number\float\softfloat\extF80M_mul(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:296](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L296)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_56152a505740c0f5).

- [`number\float\extF80M_rem`](../../docs/core_catalog/bindings/number.lm2#L13537)

  **Форма вызова [`extF80M_rem`](../../docs/core_catalog/bindings/number.lm2#L13537):**

  ```lm2
  number\float\softfloat\extF80M_rem(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L298)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_60d73e88105d0653).

- [`number\float\extF80M_sub`](../../docs/core_catalog/bindings/number.lm2#L13544)

  **Форма вызова [`extF80M_sub`](../../docs/core_catalog/bindings/number.lm2#L13544):**

  ```lm2
  number\float\softfloat\extF80M_sub(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:295](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L295)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_f4e8658ddc100e61).

- [`number\float\extF80_add`](../../docs/core_catalog/bindings/number.lm2#L11687)

  **Форма вызова [`extF80_add`](../../docs/core_catalog/bindings/number.lm2#L11687):**

  ```lm2
  number\float\softfloat\extF80_add(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:265](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L265)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_2c57de8a60a96b38).

- [`number\float\extF80_div`](../../docs/core_catalog/bindings/number.lm2#L11693)

  **Форма вызова [`extF80_div`](../../docs/core_catalog/bindings/number.lm2#L11693):**

  ```lm2
  number\float\softfloat\extF80_div(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:268](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L268)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_02c7fee9df80acbe).

- [`number\float\extF80_mul`](../../docs/core_catalog/bindings/number.lm2#L11699)

  **Форма вызова [`extF80_mul`](../../docs/core_catalog/bindings/number.lm2#L11699):**

  ```lm2
  number\float\softfloat\extF80_mul(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L267)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_bbdda61bdb64d6aa).

- [`number\float\extF80_rem`](../../docs/core_catalog/bindings/number.lm2#L11705)

  **Форма вызова [`extF80_rem`](../../docs/core_catalog/bindings/number.lm2#L11705):**

  ```lm2
  number\float\softfloat\extF80_rem(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:269](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L269)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_32b5b9b54c923e1c).

- [`number\float\extF80_sub`](../../docs/core_catalog/bindings/number.lm2#L11711)

  **Форма вызова [`extF80_sub`](../../docs/core_catalog/bindings/number.lm2#L11711):**

  ```lm2
  number\float\softfloat\extF80_sub(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:266](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L266)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_e45a72ced8c7af0f).

<a id="family-f128-3"></a>
### Формат binary128

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1`, `arg2` | Первый и второй операнды. В `M`-формах передаются адреса их представлений. |
| `arg3`, `arg4` | В обычном `mulAdd` `arg3` — третье слагаемое. В `M_add/sub/mul/div/rem` `arg3` — результат; в `M_mulAdd` третье значение — `arg3`, результат — `arg4`. |

- [`number\float\f128M_add`](../../docs/core_catalog/bindings/number.lm2#L13654)

  **Форма вызова [`f128M_add`](../../docs/core_catalog/bindings/number.lm2#L13654):**

  ```lm2
  number\float\softfloat\f128M_add(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:353](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L353)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_4a5d22ceae5fac7e).

- [`number\float\f128M_div`](../../docs/core_catalog/bindings/number.lm2#L13661)

  **Форма вызова [`f128M_div`](../../docs/core_catalog/bindings/number.lm2#L13661):**

  ```lm2
  number\float\softfloat\f128M_div(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:360](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L360)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_27187426189e1c3d).

- [`number\float\f128M_mul`](../../docs/core_catalog/bindings/number.lm2#L13668)

  **Форма вызова [`f128M_mul`](../../docs/core_catalog/bindings/number.lm2#L13668):**

  ```lm2
  number\float\softfloat\f128M_mul(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:355](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L355)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_388180e5480360b7).

- [`number\float\f128M_mulAdd`](../../docs/core_catalog/bindings/number.lm2#L13581)

  **Форма вызова [`f128M_mulAdd`](../../docs/core_catalog/bindings/number.lm2#L13581):**

  ```lm2
  number\float\softfloat\f128M_mulAdd(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:357](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L357)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_64d66187fe2ef2b8).

- [`number\float\f128M_rem`](../../docs/core_catalog/bindings/number.lm2#L13675)

  **Форма вызова [`f128M_rem`](../../docs/core_catalog/bindings/number.lm2#L13675):**

  ```lm2
  number\float\softfloat\f128M_rem(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:361](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L361)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_cd5109b49ce58b90).

- [`number\float\f128M_sub`](../../docs/core_catalog/bindings/number.lm2#L13682)

  **Форма вызова [`f128M_sub`](../../docs/core_catalog/bindings/number.lm2#L13682):**

  ```lm2
  number\float\softfloat\f128M_sub(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:354](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L354)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_2e028c130dffa245).

- [`number\float\f128_add`](../../docs/core_catalog/bindings/number.lm2#L11818)

  **Форма вызова [`f128_add`](../../docs/core_catalog/bindings/number.lm2#L11818):**

  ```lm2
  number\float\softfloat\f128_add(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:325](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L325)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_e70e656bfc1fd2cc).

- [`number\float\f128_div`](../../docs/core_catalog/bindings/number.lm2#L11824)

  **Форма вызова [`f128_div`](../../docs/core_catalog/bindings/number.lm2#L11824):**

  ```lm2
  number\float\softfloat\f128_div(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:329](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L329)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_1157ef3729ce03f4).

- [`number\float\f128_mul`](../../docs/core_catalog/bindings/number.lm2#L11830)

  **Форма вызова [`f128_mul`](../../docs/core_catalog/bindings/number.lm2#L11830):**

  ```lm2
  number\float\softfloat\f128_mul(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:327](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L327)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_bf405d39bea7a8d2).

- [`number\float\f128_mulAdd`](../../docs/core_catalog/bindings/number.lm2#L11855)

  **Форма вызова [`f128_mulAdd`](../../docs/core_catalog/bindings/number.lm2#L11855):**

  ```lm2
  number\float\softfloat\f128_mulAdd(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:328](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L328)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_73c59907436a802e).

- [`number\float\f128_rem`](../../docs/core_catalog/bindings/number.lm2#L11836)

  **Форма вызова [`f128_rem`](../../docs/core_catalog/bindings/number.lm2#L11836):**

  ```lm2
  number\float\softfloat\f128_rem(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L330)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_38b5224be755b261).

- [`number\float\f128_sub`](../../docs/core_catalog/bindings/number.lm2#L11842)

  **Форма вызова [`f128_sub`](../../docs/core_catalog/bindings/number.lm2#L11842):**

  ```lm2
  number\float\softfloat\f128_sub(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:326](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L326)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_49b20d79936d47eb).

<a id="family-f16-3"></a>
### 16-битные представления

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1`, `arg2` | Первый и второй операнды. В `M`-формах передаются адреса их представлений. |
| `arg3` | В обычном `mulAdd` `arg3` — третье слагаемое. В `M_add/sub/mul/div/rem` `arg3` — результат; в `M_mulAdd` третье значение — `arg3`, результат — `arg4`. |

- [`number\float\f16_add`](../../docs/core_catalog/bindings/number.lm2#L11962)

  **Форма вызова [`f16_add`](../../docs/core_catalog/bindings/number.lm2#L11962):**

  ```lm2
  number\float\softfloat\f16_add(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L157)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_5480714c999883ca).

- [`number\float\f16_div`](../../docs/core_catalog/bindings/number.lm2#L11968)

  **Форма вызова [`f16_div`](../../docs/core_catalog/bindings/number.lm2#L11968):**

  ```lm2
  number\float\softfloat\f16_div(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L161)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_5d3c905956ae4dcc).

- [`number\float\f16_mul`](../../docs/core_catalog/bindings/number.lm2#L11974)

  **Форма вызова [`f16_mul`](../../docs/core_catalog/bindings/number.lm2#L11974):**

  ```lm2
  number\float\softfloat\f16_mul(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L159)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_840d3e110aae4c0b).

- [`number\float\f16_mulAdd`](../../docs/core_catalog/bindings/number.lm2#L11999)

  **Форма вызова [`f16_mulAdd`](../../docs/core_catalog/bindings/number.lm2#L11999):**

  ```lm2
  number\float\softfloat\f16_mulAdd(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L160)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_644e0c15c30540a4).

- [`number\float\f16_rem`](../../docs/core_catalog/bindings/number.lm2#L11980)

  **Форма вызова [`f16_rem`](../../docs/core_catalog/bindings/number.lm2#L11980):**

  ```lm2
  number\float\softfloat\f16_rem(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:162](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L162)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_432477f7a1b7ed24).

- [`number\float\f16_sub`](../../docs/core_catalog/bindings/number.lm2#L11986)

  **Форма вызова [`f16_sub`](../../docs/core_catalog/bindings/number.lm2#L11986):**

  ```lm2
  number\float\softfloat\f16_sub(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:158](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L158)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_eedc30f6086699d9).

<a id="family-f32-3"></a>
### Формат binary32

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1`, `arg2` | Первый и второй операнды. В `M`-формах передаются адреса их представлений. |
| `arg3` | В обычном `mulAdd` `arg3` — третье слагаемое. В `M_add/sub/mul/div/rem` `arg3` — результат; в `M_mulAdd` третье значение — `arg3`, результат — `arg4`. |

- [`number\float\f32_add`](../../docs/core_catalog/bindings/number.lm2#L12106)

  **Форма вызова [`f32_add`](../../docs/core_catalog/bindings/number.lm2#L12106):**

  ```lm2
  number\float\softfloat\f32_add(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L192)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_1c243ee297004c7e).

- [`number\float\f32_div`](../../docs/core_catalog/bindings/number.lm2#L12112)

  **Форма вызова [`f32_div`](../../docs/core_catalog/bindings/number.lm2#L12112):**

  ```lm2
  number\float\softfloat\f32_div(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L196)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_906bc918952e7d7c).

- [`number\float\f32_mul`](../../docs/core_catalog/bindings/number.lm2#L12118)

  **Форма вызова [`f32_mul`](../../docs/core_catalog/bindings/number.lm2#L12118):**

  ```lm2
  number\float\softfloat\f32_mul(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:194](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L194)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_6610eaaa4e6c7374).

- [`number\float\f32_mulAdd`](../../docs/core_catalog/bindings/number.lm2#L12143)

  **Форма вызова [`f32_mulAdd`](../../docs/core_catalog/bindings/number.lm2#L12143):**

  ```lm2
  number\float\softfloat\f32_mulAdd(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L195)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_134c0c119f596a27).

- [`number\float\f32_rem`](../../docs/core_catalog/bindings/number.lm2#L12124)

  **Форма вызова [`f32_rem`](../../docs/core_catalog/bindings/number.lm2#L12124):**

  ```lm2
  number\float\softfloat\f32_rem(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:197](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L197)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_38a8e6fe8acdfb48).

- [`number\float\f32_sub`](../../docs/core_catalog/bindings/number.lm2#L12130)

  **Форма вызова [`f32_sub`](../../docs/core_catalog/bindings/number.lm2#L12130):**

  ```lm2
  number\float\softfloat\f32_sub(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:193](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L193)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_59569f001979613b).

<a id="family-f64-3"></a>
### Формат binary64

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1`, `arg2` | Первый и второй операнды. В `M`-формах передаются адреса их представлений. |
| `arg3` | В обычном `mulAdd` `arg3` — третье слагаемое. В `M_add/sub/mul/div/rem` `arg3` — результат; в `M_mulAdd` третье значение — `arg3`, результат — `arg4`. |

- [`number\float\f64_add`](../../docs/core_catalog/bindings/number.lm2#L12250)

  **Форма вызова [`f64_add`](../../docs/core_catalog/bindings/number.lm2#L12250):**

  ```lm2
  number\float\softfloat\f64_add(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:227](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L227)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_6be15be8fda95332).

- [`number\float\f64_div`](../../docs/core_catalog/bindings/number.lm2#L12256)

  **Форма вызова [`f64_div`](../../docs/core_catalog/bindings/number.lm2#L12256):**

  ```lm2
  number\float\softfloat\f64_div(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:231](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L231)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_d4957181f28596f8).

- [`number\float\f64_mul`](../../docs/core_catalog/bindings/number.lm2#L12262)

  **Форма вызова [`f64_mul`](../../docs/core_catalog/bindings/number.lm2#L12262):**

  ```lm2
  number\float\softfloat\f64_mul(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:229](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L229)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_9420b1b8c354b179).

- [`number\float\f64_mulAdd`](../../docs/core_catalog/bindings/number.lm2#L12287)

  **Форма вызова [`f64_mulAdd`](../../docs/core_catalog/bindings/number.lm2#L12287):**

  ```lm2
  number\float\softfloat\f64_mulAdd(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:230](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L230)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_d1e7aa96cf23a65d).

- [`number\float\f64_rem`](../../docs/core_catalog/bindings/number.lm2#L12268)

  **Форма вызова [`f64_rem`](../../docs/core_catalog/bindings/number.lm2#L12268):**

  ```lm2
  number\float\softfloat\f64_rem(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:232](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L232)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_8aa8e33ed3f113fd).

- [`number\float\f64_sub`](../../docs/core_catalog/bindings/number.lm2#L12274)

  **Форма вызова [`f64_sub`](../../docs/core_catalog/bindings/number.lm2#L12274):**

  ```lm2
  number\float\softfloat\f64_sub(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:228](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L228)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_1b5a96a2a6076c40).

<a id="purpose-transcendental"></a>
## Степени, корни и специальные функции

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1` | Число, из которого вычисляется квадратный корень. |
| `arg2` | Выходное представление в `extF80M_sqrt` и `f128M_sqrt`; остальные формы возвращают число значением. |

- [`number\float\extF80M_sqrt`](../../docs/core_catalog/bindings/number.lm2#L13555)

  **Форма вызова [`extF80M_sqrt`](../../docs/core_catalog/bindings/number.lm2#L13555):**

  ```lm2
  number\float\softfloat\extF80M_sqrt(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:299](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L299)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_6e187ecc809b35af).

- [`number\float\extF80_sqrt`](../../docs/core_catalog/bindings/number.lm2#L11676)

  **Форма вызова [`extF80_sqrt`](../../docs/core_catalog/bindings/number.lm2#L11676):**

  ```lm2
  number\float\softfloat\extF80_sqrt(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:270](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L270)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_60b84e9cfac9b587).

- [`number\float\f128M_sqrt`](../../docs/core_catalog/bindings/number.lm2#L13757)

  **Форма вызова [`f128M_sqrt`](../../docs/core_catalog/bindings/number.lm2#L13757):**

  ```lm2
  number\float\softfloat\f128M_sqrt(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:362](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L362)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_c9458016fc81db43).

- [`number\float\f128_sqrt`](../../docs/core_catalog/bindings/number.lm2#L11807)

  **Форма вызова [`f128_sqrt`](../../docs/core_catalog/bindings/number.lm2#L11807):**

  ```lm2
  number\float\softfloat\f128_sqrt(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:331](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L331)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_5ff6f7af24468277).

- [`number\float\f16_sqrt`](../../docs/core_catalog/bindings/number.lm2#L11951)

  **Форма вызова [`f16_sqrt`](../../docs/core_catalog/bindings/number.lm2#L11951):**

  ```lm2
  number\float\softfloat\f16_sqrt(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L163)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_6c9d879d129b7849).

- [`number\float\f32_sqrt`](../../docs/core_catalog/bindings/number.lm2#L12095)

  **Форма вызова [`f32_sqrt`](../../docs/core_catalog/bindings/number.lm2#L12095):**

  ```lm2
  number\float\softfloat\f32_sqrt(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:198](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L198)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_da15f789be9e1d22).

- [`number\float\f64_sqrt`](../../docs/core_catalog/bindings/number.lm2#L12239)

  **Форма вызова [`f64_sqrt`](../../docs/core_catalog/bindings/number.lm2#L12239):**

  ```lm2
  number\float\softfloat\f64_sqrt(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat.h:233](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L233)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_f43747a304a4ec1f).

<a id="purpose-context"></a>
## Контексты, память и диагностика

**Аргументы:** `arg1` — Битовая маска флагов IEEE 754, добавляемая к текущему состоянию SoftFloat.

- [`number\float\softfloat_raiseFlags`](../../docs/core_catalog/bindings/number.lm2#L12725)

  ---------------------------------------------------------------------------- | Вызывает исключения, указанные `flags'. Floating-point traps can be | defined here if desired. It is currently not possible for such a trap | to substitute a result value. If traps are not implemented, this routine | should be simply `softfloat_exceptionFlags |= flags;'. ----------------------------------------------------------------------------

  **Форма вызова [`softfloat_raiseFlags`](../../docs/core_catalog/bindings/number.lm2#L12725):**

  ```lm2
  number\float\softfloat\softfloat_raiseFlags(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [softfloat_raiseFlags.c:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/8086-SSE/softfloat_raiseFlags.c#L40) · [softfloat.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L95)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_6c03e5dc42ae5b4e).

[Все группы операторов](../operators.ru.md)
