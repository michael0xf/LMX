# Числа с плавающей точкой

Числа с плавающей точкой — библиотеки Berkeley SoftFloat и FP16.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `number\float`.

Эти операции используют явно заданные двоичные форматы: binary16, binary32, binary64, расширенный 80-битный и binary128. Аргумент содержит код числа соответствующего формата. Преобразования `fp16_ieee` используют IEEE binary16, а `fp16_alt` — альтернативный 16-битный формат ARM.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| FP16 | [Справка](../../docs/core_catalog/bindings/numeric_extra_fp16.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/number.lm2#L12770) | Преобразования половинной точности IEEE и альтернативного формата ARM. |
| Berkeley SoftFloat | [Справка](../../docs/core_catalog/bindings/numeric_extra_softfloat.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/number.lm2#L12871) | Программные операции IEEE над структурами с явными битовыми представлениями чисел. |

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

- [`number\float\extF80M_roundToInt`](../../docs/core_catalog/bindings/number.lm2#L14579)

  **Форма вызова [`extF80M_roundToInt`](../../docs/core_catalog/bindings/number.lm2#L14579):**

  ```lm2
  number\float\softfloat\extF80M_roundToInt(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [extF80M_roundToInt.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_roundToInt.c&lang=ru#line-47) · [extF80M_roundToInt.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_roundToInt.c&lang=ru#line-62)

  Источник: [softfloat.h:292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L292) · [extF80M_roundToInt.c:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/extF80M_roundToInt.c#L47)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_1002d6d4221d7474).

  **По теме:** [DevDocs: Числовые преобразования в C: по теме](https://devdocs.io/c/language/conversion) · [Википедия: Округление](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D1%80%D1%83%D0%B3%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80M_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L14511)

  **Форма вызова [`extF80M_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L14511):**

  ```lm2
  number\float\softfloat\extF80M_to_f128M(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [extF80M_to_f128M.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_f128M.c&lang=ru#line-46) · [extF80M_to_f128M.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_f128M.c&lang=ru#line-55)

  Источник: [softfloat.h:290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L290) · [extF80M_to_f128M.c:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/extF80M_to_f128M.c#L46)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_0f856cf795768cc3).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80M_to_f16`](../../docs/core_catalog/bindings/number.lm2#L14865)

  **Форма вызова [`extF80M_to_f16`](../../docs/core_catalog/bindings/number.lm2#L14865):**

  ```lm2
  number\float\softfloat\extF80M_to_f16(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [extF80M_to_f16.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_f16.c&lang=ru#line-46) · [extF80M_to_f16.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_f16.c&lang=ru#line-55)

  Источник: [softfloat.h:287](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L287) · [extF80M_to_f16.c:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/extF80M_to_f16.c#L46)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_fddd1b965fde99e8).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80M_to_f32`](../../docs/core_catalog/bindings/number.lm2#L14874)

  **Форма вызова [`extF80M_to_f32`](../../docs/core_catalog/bindings/number.lm2#L14874):**

  ```lm2
  number\float\softfloat\extF80M_to_f32(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [extF80M_to_f32.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_f32.c&lang=ru#line-46) · [extF80M_to_f32.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_f32.c&lang=ru#line-55)

  Источник: [softfloat.h:288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L288) · [extF80M_to_f32.c:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/extF80M_to_f32.c#L46)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_f73e8cd9ef67150f).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80M_to_f64`](../../docs/core_catalog/bindings/number.lm2#L14883)

  **Форма вызова [`extF80M_to_f64`](../../docs/core_catalog/bindings/number.lm2#L14883):**

  ```lm2
  number\float\softfloat\extF80M_to_f64(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [extF80M_to_f64.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_f64.c&lang=ru#line-46) · [extF80M_to_f64.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_f64.c&lang=ru#line-55)

  Источник: [softfloat.h:289](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L289) · [extF80M_to_f64.c:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/extF80M_to_f64.c#L46)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_f3a52bcc6461a1d6).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80M_to_i32`](../../docs/core_catalog/bindings/number.lm2#L14525)

  **Форма вызова [`extF80M_to_i32`](../../docs/core_catalog/bindings/number.lm2#L14525):**

  ```lm2
  number\float\softfloat\extF80M_to_i32(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [extF80M_to_i32.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_i32.c&lang=ru#line-47) · [extF80M_to_i32.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_i32.c&lang=ru#line-58)

  Источник: [softfloat.h:281](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L281) · [extF80M_to_i32.c:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/extF80M_to_i32.c#L47)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_1f2b0b61dd1bb3d5).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80M_to_i32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14415)

  **Форма вызова [`extF80M_to_i32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14415):**

  ```lm2
  number\float\softfloat\extF80M_to_i32_r_minMag(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [extF80M_to_i32_r_minMag.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_i32_r_minMag.c&lang=ru#line-46) · [extF80M_to_i32_r_minMag.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_i32_r_minMag.c&lang=ru#line-55)

  Источник: [softfloat.h:285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L285) · [extF80M_to_i32_r_minMag.c:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/extF80M_to_i32_r_minMag.c#L46)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_479160f805fe7565).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80M_to_i64`](../../docs/core_catalog/bindings/number.lm2#L14538)

  **Форма вызова [`extF80M_to_i64`](../../docs/core_catalog/bindings/number.lm2#L14538):**

  ```lm2
  number\float\softfloat\extF80M_to_i64(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [extF80M_to_i64.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_i64.c&lang=ru#line-47) · [extF80M_to_i64.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_i64.c&lang=ru#line-58)

  Источник: [softfloat.h:282](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L282) · [extF80M_to_i64.c:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/extF80M_to_i64.c#L47)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_3494e5a8f4002ac5).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80M_to_i64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14426)

  **Форма вызова [`extF80M_to_i64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14426):**

  ```lm2
  number\float\softfloat\extF80M_to_i64_r_minMag(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [extF80M_to_i64_r_minMag.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_i64_r_minMag.c&lang=ru#line-46) · [extF80M_to_i64_r_minMag.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_i64_r_minMag.c&lang=ru#line-55)

  Источник: [softfloat.h:286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L286) · [extF80M_to_i64_r_minMag.c:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/extF80M_to_i64_r_minMag.c#L46)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_9fbbe1d1c470c333).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80M_to_ui32`](../../docs/core_catalog/bindings/number.lm2#L14551)

  **Форма вызова [`extF80M_to_ui32`](../../docs/core_catalog/bindings/number.lm2#L14551):**

  ```lm2
  number\float\softfloat\extF80M_to_ui32(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [extF80M_to_ui32.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_ui32.c&lang=ru#line-47) · [extF80M_to_ui32.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_ui32.c&lang=ru#line-58)

  Источник: [softfloat.h:279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L279) · [extF80M_to_ui32.c:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/extF80M_to_ui32.c#L47)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_dc14c34e1eedc9d0).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80M_to_ui32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14437)

  **Форма вызова [`extF80M_to_ui32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14437):**

  ```lm2
  number\float\softfloat\extF80M_to_ui32_r_minMag(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [extF80M_to_ui32_r_minMag.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_ui32_r_minMag.c&lang=ru#line-46) · [extF80M_to_ui32_r_minMag.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_ui32_r_minMag.c&lang=ru#line-55)

  Источник: [softfloat.h:283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L283) · [extF80M_to_ui32_r_minMag.c:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/extF80M_to_ui32_r_minMag.c#L46)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_f3bdf9cfce9935cb).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80M_to_ui64`](../../docs/core_catalog/bindings/number.lm2#L14564)

  **Форма вызова [`extF80M_to_ui64`](../../docs/core_catalog/bindings/number.lm2#L14564):**

  ```lm2
  number\float\softfloat\extF80M_to_ui64(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [extF80M_to_ui64.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_ui64.c&lang=ru#line-47) · [extF80M_to_ui64.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_ui64.c&lang=ru#line-58)

  Источник: [softfloat.h:280](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L280) · [extF80M_to_ui64.c:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/extF80M_to_ui64.c#L47)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_f610bb96bf8609d0).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80M_to_ui64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14448)

  **Форма вызова [`extF80M_to_ui64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14448):**

  ```lm2
  number\float\softfloat\extF80M_to_ui64_r_minMag(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [extF80M_to_ui64_r_minMag.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_ui64_r_minMag.c&lang=ru#line-46) · [extF80M_to_ui64_r_minMag.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_ui64_r_minMag.c&lang=ru#line-55)

  Источник: [softfloat.h:284](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L284) · [extF80M_to_ui64_r_minMag.c:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/extF80M_to_ui64_r_minMag.c#L46)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_951a27482d72f6be).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80_roundToInt`](../../docs/core_catalog/bindings/number.lm2#L13797)

  **Форма вызова [`extF80_roundToInt`](../../docs/core_catalog/bindings/number.lm2#L13797):**

  ```lm2
  number\float\softfloat\extF80_roundToInt(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [extF80_roundToInt.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_roundToInt.c&lang=ru#line-45)

  Источник: [softfloat.h:264](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L264) · [extF80_roundToInt.c:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/extF80_roundToInt.c#L45)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_9b12329295901522).

  **По теме:** [DevDocs: Числовые преобразования в C: по теме](https://devdocs.io/c/language/conversion) · [Википедия: Округление](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D1%80%D1%83%D0%B3%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80_to_f128`](../../docs/core_catalog/bindings/number.lm2#L12994)

  **Форма вызова [`extF80_to_f128`](../../docs/core_catalog/bindings/number.lm2#L12994):**

  ```lm2
  number\float\softfloat\extF80_to_f128(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [extF80_to_f128.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_f128.c&lang=ru#line-44)

  Источник: [softfloat.h:263](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L263) · [extF80_to_f128.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/extF80_to_f128.c#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_7e3c8db0562c27d1).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80_to_f16`](../../docs/core_catalog/bindings/number.lm2#L13003)

  **Форма вызова [`extF80_to_f16`](../../docs/core_catalog/bindings/number.lm2#L13003):**

  ```lm2
  number\float\softfloat\extF80_to_f16(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [extF80_to_f16.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_f16.c&lang=ru#line-44)

  Источник: [softfloat.h:260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L260) · [extF80_to_f16.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/extF80_to_f16.c#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_ee6225fb6690d562).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80_to_f32`](../../docs/core_catalog/bindings/number.lm2#L13012)

  **Форма вызова [`extF80_to_f32`](../../docs/core_catalog/bindings/number.lm2#L13012):**

  ```lm2
  number\float\softfloat\extF80_to_f32(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [extF80_to_f32.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_f32.c&lang=ru#line-44)

  Источник: [softfloat.h:261](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L261) · [extF80_to_f32.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/extF80_to_f32.c#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_74c51d8a56a4db89).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80_to_f64`](../../docs/core_catalog/bindings/number.lm2#L13021)

  **Форма вызова [`extF80_to_f64`](../../docs/core_catalog/bindings/number.lm2#L13021):**

  ```lm2
  number\float\softfloat\extF80_to_f64(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [extF80_to_f64.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_f64.c&lang=ru#line-44)

  Источник: [softfloat.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L262) · [extF80_to_f64.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/extF80_to_f64.c#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_b34b4a89521e94b1).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80_to_i32`](../../docs/core_catalog/bindings/number.lm2#L13810)

  **Форма вызова [`extF80_to_i32`](../../docs/core_catalog/bindings/number.lm2#L13810):**

  ```lm2
  number\float\softfloat\extF80_to_i32(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [extF80_to_i32.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_i32.c&lang=ru#line-45)

  Источник: [softfloat.h:254](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L254) · [extF80_to_i32.c:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/extF80_to_i32.c#L45)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_7e49cbd5044ea73e).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80_to_i32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L13750)

  **Форма вызова [`extF80_to_i32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L13750):**

  ```lm2
  number\float\softfloat\extF80_to_i32_r_minMag(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [extF80_to_i32_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_i32_r_minMag.c&lang=ru#line-44)

  Источник: [softfloat.h:258](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L258) · [extF80_to_i32_r_minMag.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/extF80_to_i32_r_minMag.c#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_9f9363ccebc9918d).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80_to_i64`](../../docs/core_catalog/bindings/number.lm2#L13823)

  **Форма вызова [`extF80_to_i64`](../../docs/core_catalog/bindings/number.lm2#L13823):**

  ```lm2
  number\float\softfloat\extF80_to_i64(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [extF80_to_i64.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_i64.c&lang=ru#line-45)

  Источник: [softfloat.h:255](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L255) · [extF80_to_i64.c:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/extF80_to_i64.c#L45)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_4af99881e5570623).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80_to_i64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L13761)

  **Форма вызова [`extF80_to_i64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L13761):**

  ```lm2
  number\float\softfloat\extF80_to_i64_r_minMag(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [extF80_to_i64_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_i64_r_minMag.c&lang=ru#line-44)

  Источник: [softfloat.h:259](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L259) · [extF80_to_i64_r_minMag.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/extF80_to_i64_r_minMag.c#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_55a2c4313a72ae71).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80_to_ui32`](../../docs/core_catalog/bindings/number.lm2#L13836)

  **Форма вызова [`extF80_to_ui32`](../../docs/core_catalog/bindings/number.lm2#L13836):**

  ```lm2
  number\float\softfloat\extF80_to_ui32(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [extF80_to_ui32.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_ui32.c&lang=ru#line-45)

  Источник: [softfloat.h:252](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L252) · [extF80_to_ui32.c:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/extF80_to_ui32.c#L45)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_7be9f46360556049).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80_to_ui32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L13772)

  **Форма вызова [`extF80_to_ui32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L13772):**

  ```lm2
  number\float\softfloat\extF80_to_ui32_r_minMag(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [extF80_to_ui32_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_ui32_r_minMag.c&lang=ru#line-44)

  Источник: [softfloat.h:256](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L256) · [extF80_to_ui32_r_minMag.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/extF80_to_ui32_r_minMag.c#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_9dcfba27417bd69a).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80_to_ui64`](../../docs/core_catalog/bindings/number.lm2#L13849)

  **Форма вызова [`extF80_to_ui64`](../../docs/core_catalog/bindings/number.lm2#L13849):**

  ```lm2
  number\float\softfloat\extF80_to_ui64(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [extF80_to_ui64.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_ui64.c&lang=ru#line-45)

  Источник: [softfloat.h:253](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L253) · [extF80_to_ui64.c:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/extF80_to_ui64.c#L45)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_5c42ca9c97b4b34e).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80_to_ui64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L13783)

  **Форма вызова [`extF80_to_ui64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L13783):**

  ```lm2
  number\float\softfloat\extF80_to_ui64_r_minMag(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [extF80_to_ui64_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_ui64_r_minMag.c&lang=ru#line-44)

  Источник: [softfloat.h:257](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L257) · [extF80_to_ui64_r_minMag.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/extF80_to_ui64_r_minMag.c#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_444b15c67f4f881e).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

<a id="family-f128"></a>
### Формат binary128

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1` | Исходное число; в формах с `M` передаётся адрес 80-/128-битного представления. |
| `arg2`, `arg3` | Для `to_i*`, `to_ui*` и `roundToInt`: `arg2` — режим округления, `arg3` — `exact` (отмечать потерю точности). У `_r_minMag` режим фиксирован, `exact` передаётся как `arg2`. |
| `arg2`, `arg4` | Для `to_extF80M`/`to_f128M` `arg2` — выходное представление; у `M_roundToInt` результат записывается через `arg4`. |

- [`number\float\f128M_roundToInt`](../../docs/core_catalog/bindings/number.lm2#L14770)

  **Форма вызова [`f128M_roundToInt`](../../docs/core_catalog/bindings/number.lm2#L14770):**

  ```lm2
  number\float\softfloat\f128M_roundToInt(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [f128M_roundToInt.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_roundToInt.c&lang=ru#line-47) · [f128M_roundToInt.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_roundToInt.c&lang=ru#line-62)

  Источник: [softfloat.h:352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L352) · [f128M_roundToInt.c:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f128M_roundToInt.c#L47)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_cf3c9892d0592494).

  **По теме:** [DevDocs: Числовые преобразования в C: по теме](https://devdocs.io/c/language/conversion) · [Википедия: Округление](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D1%80%D1%83%D0%B3%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128M_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L14691)

  **Форма вызова [`f128M_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L14691):**

  ```lm2
  number\float\softfloat\f128M_to_extF80M(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [f128M_to_extF80M.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_extF80M.c&lang=ru#line-46) · [f128M_to_extF80M.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_extF80M.c&lang=ru#line-55)

  Источник: [softfloat.h:351](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L351) · [f128M_to_extF80M.c:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f128M_to_extF80M.c#L46)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_e4dce6287b99599c).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128M_to_f16`](../../docs/core_catalog/bindings/number.lm2#L14943)

  **Форма вызова [`f128M_to_f16`](../../docs/core_catalog/bindings/number.lm2#L14943):**

  ```lm2
  number\float\softfloat\f128M_to_f16(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [f128M_to_f16.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_f16.c&lang=ru#line-46) · [f128M_to_f16.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_f16.c&lang=ru#line-55)

  Источник: [softfloat.h:348](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L348) · [f128M_to_f16.c:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f128M_to_f16.c#L46)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_fe112ec86e2f1854).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128M_to_f32`](../../docs/core_catalog/bindings/number.lm2#L14952)

  **Форма вызова [`f128M_to_f32`](../../docs/core_catalog/bindings/number.lm2#L14952):**

  ```lm2
  number\float\softfloat\f128M_to_f32(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [f128M_to_f32.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_f32.c&lang=ru#line-46) · [f128M_to_f32.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_f32.c&lang=ru#line-55)

  Источник: [softfloat.h:349](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L349) · [f128M_to_f32.c:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f128M_to_f32.c#L46)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_63eb14305637199b).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128M_to_f64`](../../docs/core_catalog/bindings/number.lm2#L14961)

  **Форма вызова [`f128M_to_f64`](../../docs/core_catalog/bindings/number.lm2#L14961):**

  ```lm2
  number\float\softfloat\f128M_to_f64(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [f128M_to_f64.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_f64.c&lang=ru#line-46) · [f128M_to_f64.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_f64.c&lang=ru#line-55)

  Источник: [softfloat.h:350](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L350) · [f128M_to_f64.c:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f128M_to_f64.c#L46)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_615a7a184f1fcd3c).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128M_to_i32`](../../docs/core_catalog/bindings/number.lm2#L14716)

  **Форма вызова [`f128M_to_i32`](../../docs/core_catalog/bindings/number.lm2#L14716):**

  ```lm2
  number\float\softfloat\f128M_to_i32(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [f128M_to_i32.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_i32.c&lang=ru#line-47) · [f128M_to_i32.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_i32.c&lang=ru#line-57)

  Источник: [softfloat.h:342](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L342) · [f128M_to_i32.c:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f128M_to_i32.c#L47)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_b40a4221f0c1f748).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128M_to_i32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14591)

  **Форма вызова [`f128M_to_i32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14591):**

  ```lm2
  number\float\softfloat\f128M_to_i32_r_minMag(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [f128M_to_i32_r_minMag.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_i32_r_minMag.c&lang=ru#line-46) · [f128M_to_i32_r_minMag.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_i32_r_minMag.c&lang=ru#line-55)

  Источник: [softfloat.h:346](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L346) · [f128M_to_i32_r_minMag.c:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f128M_to_i32_r_minMag.c#L46)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_56869a0fb2313354).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128M_to_i64`](../../docs/core_catalog/bindings/number.lm2#L14729)

  **Форма вызова [`f128M_to_i64`](../../docs/core_catalog/bindings/number.lm2#L14729):**

  ```lm2
  number\float\softfloat\f128M_to_i64(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [f128M_to_i64.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_i64.c&lang=ru#line-47) · [f128M_to_i64.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_i64.c&lang=ru#line-57)

  Источник: [softfloat.h:343](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L343) · [f128M_to_i64.c:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f128M_to_i64.c#L47)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_ea172e43efc039f4).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128M_to_i64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14602)

  **Форма вызова [`f128M_to_i64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14602):**

  ```lm2
  number\float\softfloat\f128M_to_i64_r_minMag(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [f128M_to_i64_r_minMag.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_i64_r_minMag.c&lang=ru#line-46) · [f128M_to_i64_r_minMag.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_i64_r_minMag.c&lang=ru#line-55)

  Источник: [softfloat.h:347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L347) · [f128M_to_i64_r_minMag.c:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f128M_to_i64_r_minMag.c#L46)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_eeadbaa9f5e38b21).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128M_to_ui32`](../../docs/core_catalog/bindings/number.lm2#L14742)

  **Форма вызова [`f128M_to_ui32`](../../docs/core_catalog/bindings/number.lm2#L14742):**

  ```lm2
  number\float\softfloat\f128M_to_ui32(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [f128M_to_ui32.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_ui32.c&lang=ru#line-47) · [f128M_to_ui32.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_ui32.c&lang=ru#line-57)

  Источник: [softfloat.h:340](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L340) · [f128M_to_ui32.c:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f128M_to_ui32.c#L47)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_114faffd429aa6bd).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128M_to_ui32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14613)

  **Форма вызова [`f128M_to_ui32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14613):**

  ```lm2
  number\float\softfloat\f128M_to_ui32_r_minMag(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [f128M_to_ui32_r_minMag.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_ui32_r_minMag.c&lang=ru#line-46) · [f128M_to_ui32_r_minMag.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_ui32_r_minMag.c&lang=ru#line-55)

  Источник: [softfloat.h:344](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L344) · [f128M_to_ui32_r_minMag.c:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f128M_to_ui32_r_minMag.c#L46)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_0de0a220ec2b84f8).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128M_to_ui64`](../../docs/core_catalog/bindings/number.lm2#L14755)

  **Форма вызова [`f128M_to_ui64`](../../docs/core_catalog/bindings/number.lm2#L14755):**

  ```lm2
  number\float\softfloat\f128M_to_ui64(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [f128M_to_ui64.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_ui64.c&lang=ru#line-47) · [f128M_to_ui64.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_ui64.c&lang=ru#line-57)

  Источник: [softfloat.h:341](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L341) · [f128M_to_ui64.c:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f128M_to_ui64.c#L47)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_9db65facb3c89e48).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128M_to_ui64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14624)

  **Форма вызова [`f128M_to_ui64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14624):**

  ```lm2
  number\float\softfloat\f128M_to_ui64_r_minMag(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [f128M_to_ui64_r_minMag.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_ui64_r_minMag.c&lang=ru#line-46) · [f128M_to_ui64_r_minMag.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_ui64_r_minMag.c&lang=ru#line-55)

  Источник: [softfloat.h:345](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L345) · [f128M_to_ui64_r_minMag.c:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f128M_to_ui64_r_minMag.c#L46)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_9fda389957813416).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128_roundToInt`](../../docs/core_catalog/bindings/number.lm2#L13908)

  **Форма вызова [`f128_roundToInt`](../../docs/core_catalog/bindings/number.lm2#L13908):**

  ```lm2
  number\float\softfloat\f128_roundToInt(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [f128_roundToInt.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_roundToInt.c&lang=ru#line-45)

  Источник: [softfloat.h:324](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L324) · [f128_roundToInt.c:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f128_roundToInt.c#L45)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_c4b78dec8c708a76).

  **По теме:** [DevDocs: Числовые преобразования в C: по теме](https://devdocs.io/c/language/conversion) · [Википедия: Округление](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D1%80%D1%83%D0%B3%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L13148)

  **Форма вызова [`f128_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L13148):**

  ```lm2
  number\float\softfloat\f128_to_extF80(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [f128_to_extF80.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_extF80.c&lang=ru#line-44)

  Источник: [softfloat.h:323](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L323) · [f128_to_extF80.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f128_to_extF80.c#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_75099c018224a30c).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128_to_f16`](../../docs/core_catalog/bindings/number.lm2#L13157)

  **Форма вызова [`f128_to_f16`](../../docs/core_catalog/bindings/number.lm2#L13157):**

  ```lm2
  number\float\softfloat\f128_to_f16(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [f128_to_f16.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_f16.c&lang=ru#line-44)

  Источник: [softfloat.h:320](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L320) · [f128_to_f16.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f128_to_f16.c#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_1cba2a4a0bb6c817).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128_to_f32`](../../docs/core_catalog/bindings/number.lm2#L13166)

  **Форма вызова [`f128_to_f32`](../../docs/core_catalog/bindings/number.lm2#L13166):**

  ```lm2
  number\float\softfloat\f128_to_f32(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [f128_to_f32.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_f32.c&lang=ru#line-44)

  Источник: [softfloat.h:321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L321) · [f128_to_f32.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f128_to_f32.c#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_538a348f4e11022f).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128_to_f64`](../../docs/core_catalog/bindings/number.lm2#L13175)

  **Форма вызова [`f128_to_f64`](../../docs/core_catalog/bindings/number.lm2#L13175):**

  ```lm2
  number\float\softfloat\f128_to_f64(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [f128_to_f64.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_f64.c&lang=ru#line-44)

  Источник: [softfloat.h:322](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L322) · [f128_to_f64.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f128_to_f64.c#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_1bca971257a2f4c7).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128_to_i32`](../../docs/core_catalog/bindings/number.lm2#L13921)

  **Форма вызова [`f128_to_i32`](../../docs/core_catalog/bindings/number.lm2#L13921):**

  ```lm2
  number\float\softfloat\f128_to_i32(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [f128_to_i32.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_i32.c&lang=ru#line-44)

  Источник: [softfloat.h:314](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L314) · [f128_to_i32.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f128_to_i32.c#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_c26d786613038bba).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128_to_i32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L13861)

  **Форма вызова [`f128_to_i32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L13861):**

  ```lm2
  number\float\softfloat\f128_to_i32_r_minMag(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [f128_to_i32_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_i32_r_minMag.c&lang=ru#line-44)

  Источник: [softfloat.h:318](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L318) · [f128_to_i32_r_minMag.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f128_to_i32_r_minMag.c#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_82c6dfae1e837a3b).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128_to_i64`](../../docs/core_catalog/bindings/number.lm2#L13934)

  **Форма вызова [`f128_to_i64`](../../docs/core_catalog/bindings/number.lm2#L13934):**

  ```lm2
  number\float\softfloat\f128_to_i64(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [f128_to_i64.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_i64.c&lang=ru#line-44)

  Источник: [softfloat.h:315](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L315) · [f128_to_i64.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f128_to_i64.c#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_c51bbf6ac76cfb0d).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128_to_i64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L13872)

  **Форма вызова [`f128_to_i64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L13872):**

  ```lm2
  number\float\softfloat\f128_to_i64_r_minMag(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [f128_to_i64_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_i64_r_minMag.c&lang=ru#line-44)

  Источник: [softfloat.h:319](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L319) · [f128_to_i64_r_minMag.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f128_to_i64_r_minMag.c#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_03015f5808cacba7).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128_to_ui32`](../../docs/core_catalog/bindings/number.lm2#L13947)

  **Форма вызова [`f128_to_ui32`](../../docs/core_catalog/bindings/number.lm2#L13947):**

  ```lm2
  number\float\softfloat\f128_to_ui32(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [f128_to_ui32.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_ui32.c&lang=ru#line-45)

  Источник: [softfloat.h:312](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L312) · [f128_to_ui32.c:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f128_to_ui32.c#L45)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_be678feda884549a).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128_to_ui32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L13883)

  **Форма вызова [`f128_to_ui32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L13883):**

  ```lm2
  number\float\softfloat\f128_to_ui32_r_minMag(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [f128_to_ui32_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_ui32_r_minMag.c&lang=ru#line-44)

  Источник: [softfloat.h:316](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L316) · [f128_to_ui32_r_minMag.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f128_to_ui32_r_minMag.c#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_ff7fd6ecdfdfdff5).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128_to_ui64`](../../docs/core_catalog/bindings/number.lm2#L13960)

  **Форма вызова [`f128_to_ui64`](../../docs/core_catalog/bindings/number.lm2#L13960):**

  ```lm2
  number\float\softfloat\f128_to_ui64(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [f128_to_ui64.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_ui64.c&lang=ru#line-45)

  Источник: [softfloat.h:313](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L313) · [f128_to_ui64.c:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f128_to_ui64.c#L45)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_eeeabac9cea86602).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128_to_ui64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L13894)

  **Форма вызова [`f128_to_ui64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L13894):**

  ```lm2
  number\float\softfloat\f128_to_ui64_r_minMag(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [f128_to_ui64_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_ui64_r_minMag.c&lang=ru#line-44)

  Источник: [softfloat.h:317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L317) · [f128_to_ui64_r_minMag.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f128_to_ui64_r_minMag.c#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_166b74eb3ea18aa4).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

<a id="family-f16"></a>
### 16-битные представления

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1` | Исходное число; в формах с `M` передаётся адрес 80-/128-битного представления. |
| `arg2`, `arg3` | Для `to_i*`, `to_ui*` и `roundToInt`: `arg2` — режим округления, `arg3` — `exact` (отмечать потерю точности). У `_r_minMag` режим фиксирован, `exact` передаётся как `arg2`. |
| `arg2` | Для `to_extF80M`/`to_f128M` `arg2` — выходное представление; у `M_roundToInt` результат записывается через `arg4`. |
| `h`, `f`, `encoded`, `value` | У fp16 вход — 16-битный код либо значение float32. Семейства `ieee` и `alt` используют свои 16-битные форматы. |

- [`number\float\f16_roundToInt`](../../docs/core_catalog/bindings/number.lm2#L14041)

  **Форма вызова [`f16_roundToInt`](../../docs/core_catalog/bindings/number.lm2#L14041):**

  ```lm2
  number\float\softfloat\f16_roundToInt(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [f16_roundToInt.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_roundToInt.c&lang=ru#line-44)

  Источник: [softfloat.h:156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L156) · [f16_roundToInt.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f16_roundToInt.c#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_febe3b1bfaf41f4f).

  **По теме:** [DevDocs: Числовые преобразования в C: по теме](https://devdocs.io/c/language/conversion) · [Википедия: Округление](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D1%80%D1%83%D0%B3%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f16_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L13302)

  **Форма вызова [`f16_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L13302):**

  ```lm2
  number\float\softfloat\f16_to_extF80(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [f16_to_extF80.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_extF80.c&lang=ru#line-44)

  Источник: [softfloat.h:151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L151) · [f16_to_extF80.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f16_to_extF80.c#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_dfc4ff11c45061d1).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f16_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L14016)

  **Форма вызова [`f16_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L14016):**

  ```lm2
  number\float\softfloat\f16_to_extF80M(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [f16_to_extF80M.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_extF80M.c&lang=ru#line-46) · [f16_to_extF80M.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_extF80M.c&lang=ru#line-55)

  Источник: [softfloat.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L154) · [f16_to_extF80M.c:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f16_to_extF80M.c#L46)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_6f7e94b216025de0).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f16_to_f128`](../../docs/core_catalog/bindings/number.lm2#L13311)

  **Форма вызова [`f16_to_f128`](../../docs/core_catalog/bindings/number.lm2#L13311):**

  ```lm2
  number\float\softfloat\f16_to_f128(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [f16_to_f128.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_f128.c&lang=ru#line-44)

  Источник: [softfloat.h:152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L152) · [f16_to_f128.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f16_to_f128.c#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_3aed9e2361e75396).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f16_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L14027)

  **Форма вызова [`f16_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L14027):**

  ```lm2
  number\float\softfloat\f16_to_f128M(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [f16_to_f128M.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_f128M.c&lang=ru#line-46) · [f16_to_f128M.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_f128M.c&lang=ru#line-55)

  Источник: [softfloat.h:155](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L155) · [f16_to_f128M.c:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f16_to_f128M.c#L46)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_addf765250d37a86).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f16_to_f32`](../../docs/core_catalog/bindings/number.lm2#L13320)

  **Форма вызова [`f16_to_f32`](../../docs/core_catalog/bindings/number.lm2#L13320):**

  ```lm2
  number\float\softfloat\f16_to_f32(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [f16_to_f32.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_f32.c&lang=ru#line-44)

  Источник: [softfloat.h:148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L148) · [f16_to_f32.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f16_to_f32.c#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_37a8588cd062157d).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f16_to_f64`](../../docs/core_catalog/bindings/number.lm2#L13329)

  **Форма вызова [`f16_to_f64`](../../docs/core_catalog/bindings/number.lm2#L13329):**

  ```lm2
  number\float\softfloat\f16_to_f64(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [f16_to_f64.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_f64.c&lang=ru#line-44)

  Источник: [softfloat.h:149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L149) · [f16_to_f64.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f16_to_f64.c#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_5cf6d280930e7ffd).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f16_to_i32`](../../docs/core_catalog/bindings/number.lm2#L14054)

  **Форма вызова [`f16_to_i32`](../../docs/core_catalog/bindings/number.lm2#L14054):**

  ```lm2
  number\float\softfloat\f16_to_i32(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [f16_to_i32.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_i32.c&lang=ru#line-44)

  Источник: [softfloat.h:142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L142) · [f16_to_i32.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f16_to_i32.c#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_e47e41f55af57379).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f16_to_i32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L13972)

  **Форма вызова [`f16_to_i32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L13972):**

  ```lm2
  number\float\softfloat\f16_to_i32_r_minMag(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [f16_to_i32_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_i32_r_minMag.c&lang=ru#line-44)

  Источник: [softfloat.h:146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L146) · [f16_to_i32_r_minMag.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f16_to_i32_r_minMag.c#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_aafbfef62f72b831).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f16_to_i64`](../../docs/core_catalog/bindings/number.lm2#L14067)

  **Форма вызова [`f16_to_i64`](../../docs/core_catalog/bindings/number.lm2#L14067):**

  ```lm2
  number\float\softfloat\f16_to_i64(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [f16_to_i64.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_i64.c&lang=ru#line-44)

  Источник: [softfloat.h:143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L143) · [f16_to_i64.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f16_to_i64.c#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_652e1bb744d6692f).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f16_to_i64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L13983)

  **Форма вызова [`f16_to_i64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L13983):**

  ```lm2
  number\float\softfloat\f16_to_i64_r_minMag(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [f16_to_i64_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_i64_r_minMag.c&lang=ru#line-44)

  Источник: [softfloat.h:147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L147) · [f16_to_i64_r_minMag.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f16_to_i64_r_minMag.c#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_eec5038a3ae861d2).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f16_to_ui32`](../../docs/core_catalog/bindings/number.lm2#L14080)

  **Форма вызова [`f16_to_ui32`](../../docs/core_catalog/bindings/number.lm2#L14080):**

  ```lm2
  number\float\softfloat\f16_to_ui32(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [f16_to_ui32.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_ui32.c&lang=ru#line-44)

  Источник: [softfloat.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L140) · [f16_to_ui32.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f16_to_ui32.c#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_1a798365d89d4c60).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f16_to_ui32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L13994)

  **Форма вызова [`f16_to_ui32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L13994):**

  ```lm2
  number\float\softfloat\f16_to_ui32_r_minMag(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [f16_to_ui32_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_ui32_r_minMag.c&lang=ru#line-44)

  Источник: [softfloat.h:144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L144) · [f16_to_ui32_r_minMag.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f16_to_ui32_r_minMag.c#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_18fc02fb3415981c).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f16_to_ui64`](../../docs/core_catalog/bindings/number.lm2#L14093)

  **Форма вызова [`f16_to_ui64`](../../docs/core_catalog/bindings/number.lm2#L14093):**

  ```lm2
  number\float\softfloat\f16_to_ui64(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [f16_to_ui64.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_ui64.c&lang=ru#line-44)

  Источник: [softfloat.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L141) · [f16_to_ui64.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f16_to_ui64.c#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_056677fc1f126126).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f16_to_ui64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14005)

  **Форма вызова [`f16_to_ui64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14005):**

  ```lm2
  number\float\softfloat\f16_to_ui64_r_minMag(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [f16_to_ui64_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_ui64_r_minMag.c&lang=ru#line-44)

  Источник: [softfloat.h:145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L145) · [f16_to_ui64_r_minMag.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f16_to_ui64_r_minMag.c#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_7a84325ff4a13c28).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\fp16_alt_from_fp32_value`](../../docs/core_catalog/bindings/number.lm2#L12780)

  Преобразуйте битовое число с плавающей запятой 32 в format single precision IEEE в битовое число с плавающей запятой 16 в альтернативном format половинной точности ARM в битовом представлении.

  **Форма вызова [`fp16_alt_from_fp32_value`](../../docs/core_catalog/bindings/number.lm2#L12780):**

  ```lm2
  number\float\fp16\fp16_alt_from_fp32_value(input_f)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [fp16.h:494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=ru#line-494)

  Источник: [fp16.h:487](https://github.com/Maratyszcza/FP16/blob/782eea126dc5c755827be751a099eb01826175cf/include/fp16/fp16.h#L487) · [fp16.h:494](https://github.com/Maratyszcza/FP16/blob/782eea126dc5c755827be751a099eb01826175cf/include/fp16/fp16.h#L494)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_fp16.ru.md#method-capi_787b339a01eaeb12).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Число половинной точности](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D0%BF%D0%BE%D0%BB%D0%BE%D0%B2%D0%B8%D0%BD%D0%BD%D0%BE%D0%B9_%D1%82%D0%BE%D1%87%D0%BD%D0%BE%D1%81%D1%82%D0%B8) · [Репозиторий: fp16: fp16_alt_from_fp32_value](https://github.com/Maratyszcza/FP16/blob/782eea126dc5c755827be751a099eb01826175cf/include/fp16/fp16.h#L494)

- [`number\float\fp16_alt_to_fp32_bits`](../../docs/core_catalog/bindings/number.lm2#L12846)

  Преобразование битового числа с плавающей запятой 16 в альтернативном format половинной точности ARM в битовом представлении в битное число с плавающей запятой 32 в format single precision IEEE в битовом представлении.

  **Форма вызова [`fp16_alt_to_fp32_bits`](../../docs/core_catalog/bindings/number.lm2#L12846):**

  ```lm2
  number\float\fp16\fp16_alt_to_fp32_bits(input_h)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [fp16.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=ru#line-319)

  Источник: [fp16.h:313](https://github.com/Maratyszcza/FP16/blob/782eea126dc5c755827be751a099eb01826175cf/include/fp16/fp16.h#L313) · [fp16.h:319](https://github.com/Maratyszcza/FP16/blob/782eea126dc5c755827be751a099eb01826175cf/include/fp16/fp16.h#L319)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_fp16.ru.md#method-capi_e9c66d559c0d3541).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Число половинной точности](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D0%BF%D0%BE%D0%BB%D0%BE%D0%B2%D0%B8%D0%BD%D0%BD%D0%BE%D0%B9_%D1%82%D0%BE%D1%87%D0%BD%D0%BE%D1%81%D1%82%D0%B8) · [Репозиторий: fp16: fp16_alt_to_fp32_bits](https://github.com/Maratyszcza/FP16/blob/782eea126dc5c755827be751a099eb01826175cf/include/fp16/fp16.h#L319)

- [`number\float\fp16_alt_to_fp32_value`](../../docs/core_catalog/bindings/number.lm2#L12828)

  Преобразуйте битовое число с плавающей запятой 16 в альтернативном format половинной точности ARM в битовом представлении в битовое число с плавающей запятой 32 в format single precision IEEE.

  **Форма вызова [`fp16_alt_to_fp32_value`](../../docs/core_catalog/bindings/number.lm2#L12828):**

  ```lm2
  number\float\fp16\fp16_alt_to_fp32_value(input_h)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [fp16.h:392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=ru#line-392)

  Источник: [fp16.h:385](https://github.com/Maratyszcza/FP16/blob/782eea126dc5c755827be751a099eb01826175cf/include/fp16/fp16.h#L385) · [fp16.h:392](https://github.com/Maratyszcza/FP16/blob/782eea126dc5c755827be751a099eb01826175cf/include/fp16/fp16.h#L392)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_fp16.ru.md#method-capi_d4fe9dfd00889900).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Число половинной точности](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D0%BF%D0%BE%D0%BB%D0%BE%D0%B2%D0%B8%D0%BD%D0%BD%D0%BE%D0%B9_%D1%82%D0%BE%D1%87%D0%BD%D0%BE%D1%81%D1%82%D0%B8) · [Репозиторий: fp16: fp16_alt_to_fp32_value](https://github.com/Maratyszcza/FP16/blob/782eea126dc5c755827be751a099eb01826175cf/include/fp16/fp16.h#L392)

- [`number\float\fp16_ieee_from_fp32_value`](../../docs/core_catalog/bindings/number.lm2#L12787)

  Преобразование битового числа с плавающей запятой 32 в format single precision IEEE в битовое число с плавающей запятой 16 в format половинной точности IEEE в битовом представлении.

  **Форма вызова [`fp16_ieee_from_fp32_value`](../../docs/core_catalog/bindings/number.lm2#L12787):**

  ```lm2
  number\float\fp16\fp16_ieee_from_fp32_value(input_f)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [fp16.h:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=ru#line-256)

  Источник: [fp16.h:249](https://github.com/Maratyszcza/FP16/blob/782eea126dc5c755827be751a099eb01826175cf/include/fp16/fp16.h#L249) · [fp16.h:256](https://github.com/Maratyszcza/FP16/blob/782eea126dc5c755827be751a099eb01826175cf/include/fp16/fp16.h#L256)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_fp16.ru.md#method-capi_e913ebfed223b8ee).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Число половинной точности](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D0%BF%D0%BE%D0%BB%D0%BE%D0%B2%D0%B8%D0%BD%D0%BD%D0%BE%D0%B9_%D1%82%D0%BE%D1%87%D0%BD%D0%BE%D1%81%D1%82%D0%B8) · [Репозиторий: fp16: fp16_ieee_from_fp32_value](https://github.com/Maratyszcza/FP16/blob/782eea126dc5c755827be751a099eb01826175cf/include/fp16/fp16.h#L256)

- [`number\float\fp16_ieee_to_fp32_bits`](../../docs/core_catalog/bindings/number.lm2#L12853)

  Преобразуйте битовое число с плавающей запятой 16 в format половинной точности IEEE в битовом представлении в битовое число с плавающей запятой 32 в format single precision IEEE в битовом представлении.

  **Форма вызова [`fp16_ieee_to_fp32_bits`](../../docs/core_catalog/bindings/number.lm2#L12853):**

  ```lm2
  number\float\fp16\fp16_ieee_to_fp32_bits(input_h)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [fp16.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=ru#line-33)

  Источник: [fp16.h:27](https://github.com/Maratyszcza/FP16/blob/782eea126dc5c755827be751a099eb01826175cf/include/fp16/fp16.h#L27) · [fp16.h:33](https://github.com/Maratyszcza/FP16/blob/782eea126dc5c755827be751a099eb01826175cf/include/fp16/fp16.h#L33)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_fp16.ru.md#method-capi_28c5f578890d1dbf).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Число половинной точности](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D0%BF%D0%BE%D0%BB%D0%BE%D0%B2%D0%B8%D0%BD%D0%BD%D0%BE%D0%B9_%D1%82%D0%BE%D1%87%D0%BD%D0%BE%D1%81%D1%82%D0%B8) · [Репозиторий: fp16: fp16_ieee_to_fp32_bits](https://github.com/Maratyszcza/FP16/blob/782eea126dc5c755827be751a099eb01826175cf/include/fp16/fp16.h#L33)

- [`number\float\fp16_ieee_to_fp32_value`](../../docs/core_catalog/bindings/number.lm2#L12835)

  Преобразуйте битовое число с плавающей запятой 16 в format половинной точности IEEE в битовом представлении в число с плавающей запятой 32 в format single precision IEEE.

  **Форма вызова [`fp16_ieee_to_fp32_value`](../../docs/core_catalog/bindings/number.lm2#L12835):**

  ```lm2
  number\float\fp16\fp16_ieee_to_fp32_value(input_h)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [fp16.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=ru#line-115)

  Источник: [fp16.h:108](https://github.com/Maratyszcza/FP16/blob/782eea126dc5c755827be751a099eb01826175cf/include/fp16/fp16.h#L108) · [fp16.h:115](https://github.com/Maratyszcza/FP16/blob/782eea126dc5c755827be751a099eb01826175cf/include/fp16/fp16.h#L115)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_fp16.ru.md#method-capi_489e42148ed8b5b6).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Число половинной точности](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D0%BF%D0%BE%D0%BB%D0%BE%D0%B2%D0%B8%D0%BD%D0%BD%D0%BE%D0%B9_%D1%82%D0%BE%D1%87%D0%BD%D0%BE%D1%81%D1%82%D0%B8) · [Репозиторий: fp16: fp16_ieee_to_fp32_value](https://github.com/Maratyszcza/FP16/blob/782eea126dc5c755827be751a099eb01826175cf/include/fp16/fp16.h#L115)

- [`number\float\lmx_fp16_alt_from_float`](../../docs/core_catalog/bindings/number.lm2#L12796)

  **Форма вызова [`lmx_fp16_alt_from_float`](../../docs/core_catalog/bindings/number.lm2#L12796):**

  ```lm2
  number\float\fp16\lmx_fp16_alt_from_float(input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [lmx_fp16.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnumeric_extra%2Fsrc%2Flmx_fp16.c&lang=ru#line-6)

  Источник: [lmx_fp16.h:8](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/numeric_extra/include/lmx_fp16.h#L8)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_fp16.ru.md#method-capi_116ba00baa7b24a7).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Число половинной точности](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D0%BF%D0%BE%D0%BB%D0%BE%D0%B2%D0%B8%D0%BD%D0%BD%D0%BE%D0%B9_%D1%82%D0%BE%D1%87%D0%BD%D0%BE%D1%81%D1%82%D0%B8) · [Репозиторий: fp16](https://github.com/Maratyszcza/FP16)

- [`number\float\lmx_fp16_alt_to_float`](../../docs/core_catalog/bindings/number.lm2#L12811)

  **Форма вызова [`lmx_fp16_alt_to_float`](../../docs/core_catalog/bindings/number.lm2#L12811):**

  ```lm2
  number\float\fp16\lmx_fp16_alt_to_float(input_encoded)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [lmx_fp16.c:5](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnumeric_extra%2Fsrc%2Flmx_fp16.c&lang=ru#line-5)

  Источник: [lmx_fp16.h:7](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/numeric_extra/include/lmx_fp16.h#L7)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_fp16.ru.md#method-capi_21e753e6992e30af).

  **По теме:** [DevDocs: Числовые преобразования в C: по теме](https://devdocs.io/c/language/conversion) · [Википедия: Число половинной точности](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D0%BF%D0%BE%D0%BB%D0%BE%D0%B2%D0%B8%D0%BD%D0%BD%D0%BE%D0%B9_%D1%82%D0%BE%D1%87%D0%BD%D0%BE%D1%81%D1%82%D0%B8) · [Репозиторий: fp16](https://github.com/Maratyszcza/FP16)

- [`number\float\lmx_fp16_ieee_from_float`](../../docs/core_catalog/bindings/number.lm2#L12801)

  **Форма вызова [`lmx_fp16_ieee_from_float`](../../docs/core_catalog/bindings/number.lm2#L12801):**

  ```lm2
  number\float\fp16\lmx_fp16_ieee_from_float(input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [lmx_fp16.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnumeric_extra%2Fsrc%2Flmx_fp16.c&lang=ru#line-4)

  Источник: [lmx_fp16.h:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/numeric_extra/include/lmx_fp16.h#L6)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_fp16.ru.md#method-capi_13a34a69631f0371).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Число половинной точности](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D0%BF%D0%BE%D0%BB%D0%BE%D0%B2%D0%B8%D0%BD%D0%BD%D0%BE%D0%B9_%D1%82%D0%BE%D1%87%D0%BD%D0%BE%D1%81%D1%82%D0%B8) · [Репозиторий: fp16](https://github.com/Maratyszcza/FP16)

- [`number\float\lmx_fp16_ieee_to_float`](../../docs/core_catalog/bindings/number.lm2#L12817)

  Явные скалярные записи C только для заголовка FP16; родная половина ABI не нужна.

  **Форма вызова [`lmx_fp16_ieee_to_float`](../../docs/core_catalog/bindings/number.lm2#L12817):**

  ```lm2
  number\float\fp16\lmx_fp16_ieee_to_float(input_encoded)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [lmx_fp16.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnumeric_extra%2Fsrc%2Flmx_fp16.c&lang=ru#line-3)

  Источник: [lmx_fp16.h:4](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/numeric_extra/include/lmx_fp16.h#L4) · [lmx_fp16.h:5](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/numeric_extra/include/lmx_fp16.h#L5)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_fp16.ru.md#method-capi_e39a35e284e54833).

  **По теме:** [DevDocs: Числовые преобразования в C: по теме](https://devdocs.io/c/language/conversion) · [Википедия: Число половинной точности](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D0%BF%D0%BE%D0%BB%D0%BE%D0%B2%D0%B8%D0%BD%D0%BD%D0%BE%D0%B9_%D1%82%D0%BE%D1%87%D0%BD%D0%BE%D1%81%D1%82%D0%B8) · [Репозиторий: fp16](https://github.com/Maratyszcza/FP16)

<a id="example-capi_e39a35e284e54833"></a>
#### Шаблон вызова: `number\float\lmx_fp16_ieee_to_float`

Декодирование битов IEEE binary16 0x3e00 в точно представимое float 1.5.

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        uint16_t: encoded
        return: float
        run:
            return: number\float\lmx_fp16_ieee_to_float(encoded)
```

Нативные входы этого примера:

| Аргумент | Значение и смысл |
| --- | --- |
| `encoded` | `15872` — The uint16_t IEEE binary16 encoding 0x3e00. |

Проверка ожидает нативный результат: `1.5`.

[Пример LMX](../../docs/core_catalog/bindings/numeric_extra_fp16.help.lm2#L47) · [Проверка LMX](../../docs/core_catalog/bindings/numeric_extra_fp16.help.lm2#L60)

Статус исполнения проверок: `NOT_RUN`.

<a id="family-f32"></a>
### Формат binary32

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1` | Исходное число; в формах с `M` передаётся адрес 80-/128-битного представления. |
| `arg2`, `arg3` | Для `to_i*`, `to_ui*` и `roundToInt`: `arg2` — режим округления, `arg3` — `exact` (отмечать потерю точности). У `_r_minMag` режим фиксирован, `exact` передаётся как `arg2`. |
| `arg2` | Для `to_extF80M`/`to_f128M` `arg2` — выходное представление; у `M_roundToInt` результат записывается через `arg4`. |

- [`number\float\f32_roundToInt`](../../docs/core_catalog/bindings/number.lm2#L14174)

  **Форма вызова [`f32_roundToInt`](../../docs/core_catalog/bindings/number.lm2#L14174):**

  ```lm2
  number\float\softfloat\f32_roundToInt(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [f32_roundToInt.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_roundToInt.c&lang=ru#line-44)

  Источник: [softfloat.h:191](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L191) · [f32_roundToInt.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f32_roundToInt.c#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_4994121b4e3246b2).

  **По теме:** [DevDocs: Числовые преобразования в C: по теме](https://devdocs.io/c/language/conversion) · [Википедия: Округление](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D1%80%D1%83%D0%B3%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f32_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L13456)

  **Форма вызова [`f32_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L13456):**

  ```lm2
  number\float\softfloat\f32_to_extF80(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [f32_to_extF80.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_extF80.c&lang=ru#line-44)

  Источник: [softfloat.h:186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L186) · [f32_to_extF80.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f32_to_extF80.c#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_849c49e7bb0fc719).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f32_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L14149)

  **Форма вызова [`f32_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L14149):**

  ```lm2
  number\float\softfloat\f32_to_extF80M(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [f32_to_extF80M.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_extF80M.c&lang=ru#line-46) · [f32_to_extF80M.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_extF80M.c&lang=ru#line-55)

  Источник: [softfloat.h:189](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L189) · [f32_to_extF80M.c:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f32_to_extF80M.c#L46)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_66e23123cc04b97a).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f32_to_f128`](../../docs/core_catalog/bindings/number.lm2#L13465)

  **Форма вызова [`f32_to_f128`](../../docs/core_catalog/bindings/number.lm2#L13465):**

  ```lm2
  number\float\softfloat\f32_to_f128(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [f32_to_f128.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_f128.c&lang=ru#line-44)

  Источник: [softfloat.h:187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L187) · [f32_to_f128.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f32_to_f128.c#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_3e1627ba868a04fc).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f32_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L14160)

  **Форма вызова [`f32_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L14160):**

  ```lm2
  number\float\softfloat\f32_to_f128M(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [f32_to_f128M.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_f128M.c&lang=ru#line-46) · [f32_to_f128M.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_f128M.c&lang=ru#line-55)

  Источник: [softfloat.h:190](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L190) · [f32_to_f128M.c:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f32_to_f128M.c#L46)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_89df8c77abc0ff83).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f32_to_f16`](../../docs/core_catalog/bindings/number.lm2#L13474)

  **Форма вызова [`f32_to_f16`](../../docs/core_catalog/bindings/number.lm2#L13474):**

  ```lm2
  number\float\softfloat\f32_to_f16(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [f32_to_f16.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_f16.c&lang=ru#line-44)

  Источник: [softfloat.h:183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L183) · [f32_to_f16.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f32_to_f16.c#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_28aad585384401b0).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f32_to_f64`](../../docs/core_catalog/bindings/number.lm2#L13483)

  **Форма вызова [`f32_to_f64`](../../docs/core_catalog/bindings/number.lm2#L13483):**

  ```lm2
  number\float\softfloat\f32_to_f64(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [f32_to_f64.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_f64.c&lang=ru#line-44)

  Источник: [softfloat.h:184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L184) · [f32_to_f64.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f32_to_f64.c#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_7db3420859b1d046).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f32_to_i32`](../../docs/core_catalog/bindings/number.lm2#L14187)

  **Форма вызова [`f32_to_i32`](../../docs/core_catalog/bindings/number.lm2#L14187):**

  ```lm2
  number\float\softfloat\f32_to_i32(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [f32_to_i32.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_i32.c&lang=ru#line-44)

  Источник: [softfloat.h:177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L177) · [f32_to_i32.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f32_to_i32.c#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_0b828faba2b87286).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f32_to_i32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14105)

  **Форма вызова [`f32_to_i32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14105):**

  ```lm2
  number\float\softfloat\f32_to_i32_r_minMag(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [f32_to_i32_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_i32_r_minMag.c&lang=ru#line-44)

  Источник: [softfloat.h:181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L181) · [f32_to_i32_r_minMag.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f32_to_i32_r_minMag.c#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_63eb69b936060ee4).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f32_to_i64`](../../docs/core_catalog/bindings/number.lm2#L14200)

  **Форма вызова [`f32_to_i64`](../../docs/core_catalog/bindings/number.lm2#L14200):**

  ```lm2
  number\float\softfloat\f32_to_i64(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [f32_to_i64.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_i64.c&lang=ru#line-44)

  Источник: [softfloat.h:178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L178) · [f32_to_i64.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f32_to_i64.c#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_ddb89d6aa8b44a28).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f32_to_i64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14116)

  **Форма вызова [`f32_to_i64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14116):**

  ```lm2
  number\float\softfloat\f32_to_i64_r_minMag(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [f32_to_i64_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_i64_r_minMag.c&lang=ru#line-44)

  Источник: [softfloat.h:182](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L182) · [f32_to_i64_r_minMag.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f32_to_i64_r_minMag.c#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_3f52f440eb3a21f2).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f32_to_ui32`](../../docs/core_catalog/bindings/number.lm2#L14213)

  **Форма вызова [`f32_to_ui32`](../../docs/core_catalog/bindings/number.lm2#L14213):**

  ```lm2
  number\float\softfloat\f32_to_ui32(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [f32_to_ui32.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_ui32.c&lang=ru#line-44)

  Источник: [softfloat.h:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L175) · [f32_to_ui32.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f32_to_ui32.c#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_2028477b5d6154df).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f32_to_ui32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14127)

  **Форма вызова [`f32_to_ui32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14127):**

  ```lm2
  number\float\softfloat\f32_to_ui32_r_minMag(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [f32_to_ui32_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_ui32_r_minMag.c&lang=ru#line-44)

  Источник: [softfloat.h:179](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L179) · [f32_to_ui32_r_minMag.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f32_to_ui32_r_minMag.c#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_98a289244468c645).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f32_to_ui64`](../../docs/core_catalog/bindings/number.lm2#L14226)

  **Форма вызова [`f32_to_ui64`](../../docs/core_catalog/bindings/number.lm2#L14226):**

  ```lm2
  number\float\softfloat\f32_to_ui64(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [f32_to_ui64.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_ui64.c&lang=ru#line-44)

  Источник: [softfloat.h:176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L176) · [f32_to_ui64.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f32_to_ui64.c#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_d8aa5f118dccb1ad).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f32_to_ui64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14138)

  **Форма вызова [`f32_to_ui64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14138):**

  ```lm2
  number\float\softfloat\f32_to_ui64_r_minMag(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [f32_to_ui64_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_ui64_r_minMag.c&lang=ru#line-44)

  Источник: [softfloat.h:180](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L180) · [f32_to_ui64_r_minMag.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f32_to_ui64_r_minMag.c#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_236609e67e664ff8).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

<a id="family-f64"></a>
### Формат binary64

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1` | Исходное число; в формах с `M` передаётся адрес 80-/128-битного представления. |
| `arg2`, `arg3` | Для `to_i*`, `to_ui*` и `roundToInt`: `arg2` — режим округления, `arg3` — `exact` (отмечать потерю точности). У `_r_minMag` режим фиксирован, `exact` передаётся как `arg2`. |
| `arg2` | Для `to_extF80M`/`to_f128M` `arg2` — выходное представление; у `M_roundToInt` результат записывается через `arg4`. |

- [`number\float\f64_roundToInt`](../../docs/core_catalog/bindings/number.lm2#L14307)

  **Форма вызова [`f64_roundToInt`](../../docs/core_catalog/bindings/number.lm2#L14307):**

  ```lm2
  number\float\softfloat\f64_roundToInt(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [f64_roundToInt.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_roundToInt.c&lang=ru#line-44)

  Источник: [softfloat.h:226](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L226) · [f64_roundToInt.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f64_roundToInt.c#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_4819eb8bf0337227).

  **По теме:** [DevDocs: Числовые преобразования в C: по теме](https://devdocs.io/c/language/conversion) · [Википедия: Округление](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D1%80%D1%83%D0%B3%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f64_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L13610)

  **Форма вызова [`f64_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L13610):**

  ```lm2
  number\float\softfloat\f64_to_extF80(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [f64_to_extF80.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_extF80.c&lang=ru#line-44)

  Источник: [softfloat.h:221](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L221) · [f64_to_extF80.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f64_to_extF80.c#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_38eafd6b6a8d08af).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f64_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L14282)

  **Форма вызова [`f64_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L14282):**

  ```lm2
  number\float\softfloat\f64_to_extF80M(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [f64_to_extF80M.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_extF80M.c&lang=ru#line-46) · [f64_to_extF80M.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_extF80M.c&lang=ru#line-55)

  Источник: [softfloat.h:224](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L224) · [f64_to_extF80M.c:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f64_to_extF80M.c#L46)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_aca2746ce08ddcac).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f64_to_f128`](../../docs/core_catalog/bindings/number.lm2#L13619)

  **Форма вызова [`f64_to_f128`](../../docs/core_catalog/bindings/number.lm2#L13619):**

  ```lm2
  number\float\softfloat\f64_to_f128(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [f64_to_f128.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_f128.c&lang=ru#line-44)

  Источник: [softfloat.h:222](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L222) · [f64_to_f128.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f64_to_f128.c#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_ea491535809c2176).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f64_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L14293)

  **Форма вызова [`f64_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L14293):**

  ```lm2
  number\float\softfloat\f64_to_f128M(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [f64_to_f128M.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_f128M.c&lang=ru#line-46) · [f64_to_f128M.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_f128M.c&lang=ru#line-55)

  Источник: [softfloat.h:225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L225) · [f64_to_f128M.c:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f64_to_f128M.c#L46)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_3350cba54d40e24a).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f64_to_f16`](../../docs/core_catalog/bindings/number.lm2#L13628)

  **Форма вызова [`f64_to_f16`](../../docs/core_catalog/bindings/number.lm2#L13628):**

  ```lm2
  number\float\softfloat\f64_to_f16(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [f64_to_f16.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_f16.c&lang=ru#line-44)

  Источник: [softfloat.h:218](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L218) · [f64_to_f16.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f64_to_f16.c#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_daba76c8b437021a).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f64_to_f32`](../../docs/core_catalog/bindings/number.lm2#L13637)

  **Форма вызова [`f64_to_f32`](../../docs/core_catalog/bindings/number.lm2#L13637):**

  ```lm2
  number\float\softfloat\f64_to_f32(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [f64_to_f32.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_f32.c&lang=ru#line-44)

  Источник: [softfloat.h:219](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L219) · [f64_to_f32.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f64_to_f32.c#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_2469eaac1af29340).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f64_to_i32`](../../docs/core_catalog/bindings/number.lm2#L14320)

  **Форма вызова [`f64_to_i32`](../../docs/core_catalog/bindings/number.lm2#L14320):**

  ```lm2
  number\float\softfloat\f64_to_i32(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [f64_to_i32.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_i32.c&lang=ru#line-44)

  Источник: [softfloat.h:212](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L212) · [f64_to_i32.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f64_to_i32.c#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_b39fc24050b99e8f).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f64_to_i32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14238)

  **Форма вызова [`f64_to_i32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14238):**

  ```lm2
  number\float\softfloat\f64_to_i32_r_minMag(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [f64_to_i32_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_i32_r_minMag.c&lang=ru#line-44)

  Источник: [softfloat.h:216](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L216) · [f64_to_i32_r_minMag.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f64_to_i32_r_minMag.c#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_4c7ece6c702a4992).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f64_to_i64`](../../docs/core_catalog/bindings/number.lm2#L14333)

  **Форма вызова [`f64_to_i64`](../../docs/core_catalog/bindings/number.lm2#L14333):**

  ```lm2
  number\float\softfloat\f64_to_i64(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [f64_to_i64.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_i64.c&lang=ru#line-44)

  Источник: [softfloat.h:213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L213) · [f64_to_i64.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f64_to_i64.c#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_54311251a136ed87).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f64_to_i64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14249)

  **Форма вызова [`f64_to_i64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14249):**

  ```lm2
  number\float\softfloat\f64_to_i64_r_minMag(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [f64_to_i64_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_i64_r_minMag.c&lang=ru#line-44)

  Источник: [softfloat.h:217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L217) · [f64_to_i64_r_minMag.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f64_to_i64_r_minMag.c#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_0970eaa65dfa1645).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f64_to_ui32`](../../docs/core_catalog/bindings/number.lm2#L14346)

  **Форма вызова [`f64_to_ui32`](../../docs/core_catalog/bindings/number.lm2#L14346):**

  ```lm2
  number\float\softfloat\f64_to_ui32(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [f64_to_ui32.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_ui32.c&lang=ru#line-44)

  Источник: [softfloat.h:210](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L210) · [f64_to_ui32.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f64_to_ui32.c#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_47df121659794e20).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f64_to_ui32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14260)

  **Форма вызова [`f64_to_ui32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14260):**

  ```lm2
  number\float\softfloat\f64_to_ui32_r_minMag(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [f64_to_ui32_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_ui32_r_minMag.c&lang=ru#line-44)

  Источник: [softfloat.h:214](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L214) · [f64_to_ui32_r_minMag.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f64_to_ui32_r_minMag.c#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_bb35110b97238306).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f64_to_ui64`](../../docs/core_catalog/bindings/number.lm2#L14359)

  **Форма вызова [`f64_to_ui64`](../../docs/core_catalog/bindings/number.lm2#L14359):**

  ```lm2
  number\float\softfloat\f64_to_ui64(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [f64_to_ui64.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_ui64.c&lang=ru#line-44)

  Источник: [softfloat.h:211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L211) · [f64_to_ui64.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f64_to_ui64.c#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_3dff10b9188e7a36).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f64_to_ui64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14271)

  **Форма вызова [`f64_to_ui64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14271):**

  ```lm2
  number\float\softfloat\f64_to_ui64_r_minMag(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [f64_to_ui64_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_ui64_r_minMag.c&lang=ru#line-44)

  Источник: [softfloat.h:215](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L215) · [f64_to_ui64_r_minMag.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f64_to_ui64_r_minMag.c#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_7a3ff5f38ab3dadf).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

<a id="family-integers"></a>
### Целые числа

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1` | Целое входное значение соответствующей знаковости и разрядности. |
| `arg2` | В `to_extF80M`/`to_f128M` — место для выходного представления; прочие формы возвращают число значением. |

- [`number\float\i32_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L13656)

  **Форма вызова [`i32_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L13656):**

  ```lm2
  number\float\softfloat\i32_to_extF80(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [i32_to_extF80.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_extF80.c&lang=ru#line-43)

  Источник: [softfloat.h:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L122) · [i32_to_extF80.c:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/i32_to_extF80.c#L43)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_10b19992bd17699f).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\i32_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L14370)

  **Форма вызова [`i32_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L14370):**

  ```lm2
  number\float\softfloat\i32_to_extF80M(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [i32_to_extF80M.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_extF80M.c&lang=ru#line-44) · [i32_to_extF80M.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_extF80M.c&lang=ru#line-53)

  Источник: [softfloat.h:125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L125) · [i32_to_extF80M.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/i32_to_extF80M.c#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_fcb4719d2ce6005d).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\i32_to_f128`](../../docs/core_catalog/bindings/number.lm2#L13665)

  **Форма вызова [`i32_to_f128`](../../docs/core_catalog/bindings/number.lm2#L13665):**

  ```lm2
  number\float\softfloat\i32_to_f128(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [i32_to_f128.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_f128.c&lang=ru#line-42)

  Источник: [softfloat.h:123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L123) · [i32_to_f128.c:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/i32_to_f128.c#L42)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_5af0a93eec380674).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\i32_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L14381)

  **Форма вызова [`i32_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L14381):**

  ```lm2
  number\float\softfloat\i32_to_f128M(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [i32_to_f128M.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_f128M.c&lang=ru#line-44) · [i32_to_f128M.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_f128M.c&lang=ru#line-53)

  Источник: [softfloat.h:126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L126) · [i32_to_f128M.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/i32_to_f128M.c#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_df25cf787b40def7).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\i32_to_f16`](../../docs/core_catalog/bindings/number.lm2#L13674)

  **Форма вызова [`i32_to_f16`](../../docs/core_catalog/bindings/number.lm2#L13674):**

  ```lm2
  number\float\softfloat\i32_to_f16(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [i32_to_f16.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_f16.c&lang=ru#line-43)

  Источник: [softfloat.h:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L118) · [i32_to_f16.c:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/i32_to_f16.c#L43)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_22bda176c9691dbc).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\i32_to_f32`](../../docs/core_catalog/bindings/number.lm2#L13683)

  **Форма вызова [`i32_to_f32`](../../docs/core_catalog/bindings/number.lm2#L13683):**

  ```lm2
  number\float\softfloat\i32_to_f32(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [i32_to_f32.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_f32.c&lang=ru#line-43)

  Источник: [softfloat.h:119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L119) · [i32_to_f32.c:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/i32_to_f32.c#L43)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_5ed3a4857704fb89).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\i32_to_f64`](../../docs/core_catalog/bindings/number.lm2#L13692)

  **Форма вызова [`i32_to_f64`](../../docs/core_catalog/bindings/number.lm2#L13692):**

  ```lm2
  number\float\softfloat\i32_to_f64(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [i32_to_f64.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_f64.c&lang=ru#line-43)

  Источник: [softfloat.h:120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L120) · [i32_to_f64.c:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/i32_to_f64.c#L43)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_1a08f820bca338b0).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\i64_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L13702)

  **Форма вызова [`i64_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L13702):**

  ```lm2
  number\float\softfloat\i64_to_extF80(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [i64_to_extF80.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_extF80.c&lang=ru#line-43)

  Источник: [softfloat.h:131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L131) · [i64_to_extF80.c:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/i64_to_extF80.c#L43)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_f78e2183c87fc9ea).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\i64_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L14392)

  **Форма вызова [`i64_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L14392):**

  ```lm2
  number\float\softfloat\i64_to_extF80M(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [i64_to_extF80M.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_extF80M.c&lang=ru#line-44) · [i64_to_extF80M.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_extF80M.c&lang=ru#line-53)

  Источник: [softfloat.h:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L134) · [i64_to_extF80M.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/i64_to_extF80M.c#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_5863428645b2266f).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\i64_to_f128`](../../docs/core_catalog/bindings/number.lm2#L13711)

  **Форма вызова [`i64_to_f128`](../../docs/core_catalog/bindings/number.lm2#L13711):**

  ```lm2
  number\float\softfloat\i64_to_f128(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [i64_to_f128.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_f128.c&lang=ru#line-42)

  Источник: [softfloat.h:132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L132) · [i64_to_f128.c:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/i64_to_f128.c#L42)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_7c4d4013721787be).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\i64_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L14403)

  **Форма вызова [`i64_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L14403):**

  ```lm2
  number\float\softfloat\i64_to_f128M(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [i64_to_f128M.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_f128M.c&lang=ru#line-44) · [i64_to_f128M.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_f128M.c&lang=ru#line-53)

  Источник: [softfloat.h:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L135) · [i64_to_f128M.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/i64_to_f128M.c#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_42151f4d9d1e3575).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\i64_to_f16`](../../docs/core_catalog/bindings/number.lm2#L13720)

  **Форма вызова [`i64_to_f16`](../../docs/core_catalog/bindings/number.lm2#L13720):**

  ```lm2
  number\float\softfloat\i64_to_f16(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [i64_to_f16.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_f16.c&lang=ru#line-43)

  Источник: [softfloat.h:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L127) · [i64_to_f16.c:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/i64_to_f16.c#L43)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_032dcfbe10dfe46c).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\i64_to_f32`](../../docs/core_catalog/bindings/number.lm2#L13729)

  **Форма вызова [`i64_to_f32`](../../docs/core_catalog/bindings/number.lm2#L13729):**

  ```lm2
  number\float\softfloat\i64_to_f32(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [i64_to_f32.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_f32.c&lang=ru#line-43)

  Источник: [softfloat.h:128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L128) · [i64_to_f32.c:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/i64_to_f32.c#L43)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_081060c4cf847de7).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\i64_to_f64`](../../docs/core_catalog/bindings/number.lm2#L13738)

  **Форма вызова [`i64_to_f64`](../../docs/core_catalog/bindings/number.lm2#L13738):**

  ```lm2
  number\float\softfloat\i64_to_f64(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [i64_to_f64.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_f64.c&lang=ru#line-43)

  Источник: [softfloat.h:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L129) · [i64_to_f64.c:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/i64_to_f64.c#L43)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_1a54e23e7563eaa6).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\ui32_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L14980)

  **Форма вызова [`ui32_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L14980):**

  ```lm2
  number\float\softfloat\ui32_to_extF80(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ui32_to_extF80.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_extF80.c&lang=ru#line-42)

  Источник: [softfloat.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L104) · [ui32_to_extF80.c:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/ui32_to_extF80.c#L42)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_722ab3432edc31dc).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\ui32_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L14781)

  **Форма вызова [`ui32_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L14781):**

  ```lm2
  number\float\softfloat\ui32_to_extF80M(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [ui32_to_extF80M.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_extF80M.c&lang=ru#line-44) · [ui32_to_extF80M.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_extF80M.c&lang=ru#line-53)

  Источник: [softfloat.h:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L107) · [ui32_to_extF80M.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/ui32_to_extF80M.c#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_282ff5ae017532f1).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\ui32_to_f128`](../../docs/core_catalog/bindings/number.lm2#L14989)

  **Форма вызова [`ui32_to_f128`](../../docs/core_catalog/bindings/number.lm2#L14989):**

  ```lm2
  number\float\softfloat\ui32_to_f128(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ui32_to_f128.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_f128.c&lang=ru#line-42)

  Источник: [softfloat.h:105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L105) · [ui32_to_f128.c:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/ui32_to_f128.c#L42)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_b2a4324e0d66d0a3).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\ui32_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L14792)

  **Форма вызова [`ui32_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L14792):**

  ```lm2
  number\float\softfloat\ui32_to_f128M(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [ui32_to_f128M.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_f128M.c&lang=ru#line-44) · [ui32_to_f128M.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_f128M.c&lang=ru#line-53)

  Источник: [softfloat.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L108) · [ui32_to_f128M.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/ui32_to_f128M.c#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_ee11b7af19d433fd).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\ui32_to_f16`](../../docs/core_catalog/bindings/number.lm2#L14998)

  **Форма вызова [`ui32_to_f16`](../../docs/core_catalog/bindings/number.lm2#L14998):**

  ```lm2
  number\float\softfloat\ui32_to_f16(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ui32_to_f16.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_f16.c&lang=ru#line-42)

  Источник: [softfloat.h:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L100) · [ui32_to_f16.c:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/ui32_to_f16.c#L42)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_8bfbdb6e8f845964).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\ui32_to_f32`](../../docs/core_catalog/bindings/number.lm2#L15007)

  **Форма вызова [`ui32_to_f32`](../../docs/core_catalog/bindings/number.lm2#L15007):**

  ```lm2
  number\float\softfloat\ui32_to_f32(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ui32_to_f32.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_f32.c&lang=ru#line-42)

  Источник: [softfloat.h:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L101) · [ui32_to_f32.c:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/ui32_to_f32.c#L42)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_99742a7a9cfc8820).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\ui32_to_f64`](../../docs/core_catalog/bindings/number.lm2#L15016)

  **Форма вызова [`ui32_to_f64`](../../docs/core_catalog/bindings/number.lm2#L15016):**

  ```lm2
  number\float\softfloat\ui32_to_f64(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ui32_to_f64.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_f64.c&lang=ru#line-42)

  Источник: [softfloat.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L102) · [ui32_to_f64.c:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/ui32_to_f64.c#L42)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_52f05f046b9e3296).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\ui64_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L15026)

  **Форма вызова [`ui64_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L15026):**

  ```lm2
  number\float\softfloat\ui64_to_extF80(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ui64_to_extF80.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_extF80.c&lang=ru#line-42)

  Источник: [softfloat.h:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L113) · [ui64_to_extF80.c:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/ui64_to_extF80.c#L42)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_e8bdc436e2c60340).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\ui64_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L14803)

  **Форма вызова [`ui64_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L14803):**

  ```lm2
  number\float\softfloat\ui64_to_extF80M(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [ui64_to_extF80M.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_extF80M.c&lang=ru#line-44) · [ui64_to_extF80M.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_extF80M.c&lang=ru#line-53)

  Источник: [softfloat.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L116) · [ui64_to_extF80M.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/ui64_to_extF80M.c#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_2f3df2b04b59a405).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\ui64_to_f128`](../../docs/core_catalog/bindings/number.lm2#L15035)

  **Форма вызова [`ui64_to_f128`](../../docs/core_catalog/bindings/number.lm2#L15035):**

  ```lm2
  number\float\softfloat\ui64_to_f128(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ui64_to_f128.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_f128.c&lang=ru#line-42)

  Источник: [softfloat.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L114) · [ui64_to_f128.c:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/ui64_to_f128.c#L42)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_e31075d1ac295b39).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\ui64_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L14814)

  **Форма вызова [`ui64_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L14814):**

  ```lm2
  number\float\softfloat\ui64_to_f128M(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [ui64_to_f128M.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_f128M.c&lang=ru#line-44) · [ui64_to_f128M.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_f128M.c&lang=ru#line-53)

  Источник: [softfloat.h:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L117) · [ui64_to_f128M.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/ui64_to_f128M.c#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_b5e816686d88197b).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\ui64_to_f16`](../../docs/core_catalog/bindings/number.lm2#L15044)

  **Форма вызова [`ui64_to_f16`](../../docs/core_catalog/bindings/number.lm2#L15044):**

  ```lm2
  number\float\softfloat\ui64_to_f16(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ui64_to_f16.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_f16.c&lang=ru#line-42)

  Источник: [softfloat.h:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L109) · [ui64_to_f16.c:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/ui64_to_f16.c#L42)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_2eae39082113d72b).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\ui64_to_f32`](../../docs/core_catalog/bindings/number.lm2#L15053)

  **Форма вызова [`ui64_to_f32`](../../docs/core_catalog/bindings/number.lm2#L15053):**

  ```lm2
  number\float\softfloat\ui64_to_f32(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ui64_to_f32.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_f32.c&lang=ru#line-42)

  Источник: [softfloat.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L110) · [ui64_to_f32.c:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/ui64_to_f32.c#L42)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_06912acde5b8bfcf).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\ui64_to_f64`](../../docs/core_catalog/bindings/number.lm2#L15062)

  **Форма вызова [`ui64_to_f64`](../../docs/core_catalog/bindings/number.lm2#L15062):**

  ```lm2
  number\float\softfloat\ui64_to_f64(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ui64_to_f64.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_f64.c&lang=ru#line-42)

  Источник: [softfloat.h:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L111) · [ui64_to_f64.c:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/ui64_to_f64.c#L42)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_3257adc27c9c1541).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

<a id="purpose-comparison"></a>
## Сравнение и классификация чисел


<a id="family-f80-2"></a>
### Расширенный 80-битный формат

**Аргументы:** `arg1`, `arg2` — Сравниваемые числа; `isSignalingNaN` получает только `arg1`. В `M`-формах оба операнда передаются адресами.

- [`number\float\extF80M_eq`](../../docs/core_catalog/bindings/number.lm2#L14826)

  **Форма вызова [`extF80M_eq`](../../docs/core_catalog/bindings/number.lm2#L14826):**

  ```lm2
  number\float\softfloat\extF80M_eq(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [extF80M_eq.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_eq.c&lang=ru#line-46) · [extF80M_eq.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_eq.c&lang=ru#line-55)

  Источник: [softfloat.h:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L300) · [extF80M_eq.c:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/extF80M_eq.c#L46)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_9c10f0333a91d9a1).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80M_eq_signaling`](../../docs/core_catalog/bindings/number.lm2#L14832)

  **Форма вызова [`extF80M_eq_signaling`](../../docs/core_catalog/bindings/number.lm2#L14832):**

  ```lm2
  number\float\softfloat\extF80M_eq_signaling(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [extF80M_eq_signaling.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_eq_signaling.c&lang=ru#line-45) · [extF80M_eq_signaling.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_eq_signaling.c&lang=ru#line-54)

  Источник: [softfloat.h:303](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L303) · [extF80M_eq_signaling.c:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/extF80M_eq_signaling.c#L45)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_e22a675c48404dea).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80M_isSignalingNaN`](../../docs/core_catalog/bindings/number.lm2#L14892)

  **Форма вызова [`extF80M_isSignalingNaN`](../../docs/core_catalog/bindings/number.lm2#L14892):**

  ```lm2
  number\float\softfloat\extF80M_isSignalingNaN(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [extF80M_isSignalingNaN.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2F8086-SSE%2FextF80M_isSignalingNaN.c&lang=ru#line-44)

  Источник: [softfloat.h:306](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L306) · [extF80M_isSignalingNaN.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/8086-SSE/extF80M_isSignalingNaN.c#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_53f0887eb8142be3).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80M_le`](../../docs/core_catalog/bindings/number.lm2#L14838)

  **Форма вызова [`extF80M_le`](../../docs/core_catalog/bindings/number.lm2#L14838):**

  ```lm2
  number\float\softfloat\extF80M_le(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [extF80M_le.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_le.c&lang=ru#line-45) · [extF80M_le.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_le.c&lang=ru#line-54)

  Источник: [softfloat.h:301](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L301) · [extF80M_le.c:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/extF80M_le.c#L45)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_4cb8d3c3b0a5f3cd).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80M_le_quiet`](../../docs/core_catalog/bindings/number.lm2#L14844)

  **Форма вызова [`extF80M_le_quiet`](../../docs/core_catalog/bindings/number.lm2#L14844):**

  ```lm2
  number\float\softfloat\extF80M_le_quiet(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [extF80M_le_quiet.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_le_quiet.c&lang=ru#line-46) · [extF80M_le_quiet.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_le_quiet.c&lang=ru#line-55)

  Источник: [softfloat.h:304](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L304) · [extF80M_le_quiet.c:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/extF80M_le_quiet.c#L46)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_ca16ee433bf305b2).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80M_lt`](../../docs/core_catalog/bindings/number.lm2#L14850)

  **Форма вызова [`extF80M_lt`](../../docs/core_catalog/bindings/number.lm2#L14850):**

  ```lm2
  number\float\softfloat\extF80M_lt(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [extF80M_lt.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_lt.c&lang=ru#line-45) · [extF80M_lt.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_lt.c&lang=ru#line-54)

  Источник: [softfloat.h:302](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L302) · [extF80M_lt.c:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/extF80M_lt.c#L45)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_a69c627293310b0b).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80M_lt_quiet`](../../docs/core_catalog/bindings/number.lm2#L14856)

  **Форма вызова [`extF80M_lt_quiet`](../../docs/core_catalog/bindings/number.lm2#L14856):**

  ```lm2
  number\float\softfloat\extF80M_lt_quiet(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [extF80M_lt_quiet.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_lt_quiet.c&lang=ru#line-46) · [extF80M_lt_quiet.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_lt_quiet.c&lang=ru#line-55)

  Источник: [softfloat.h:305](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L305) · [extF80M_lt_quiet.c:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/extF80M_lt_quiet.c#L46)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_1e24a37a703d0176).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80_eq`](../../docs/core_catalog/bindings/number.lm2#L12955)

  **Форма вызова [`extF80_eq`](../../docs/core_catalog/bindings/number.lm2#L12955):**

  ```lm2
  number\float\softfloat\extF80_eq(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [extF80_eq.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_eq.c&lang=ru#line-44)

  Источник: [softfloat.h:271](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L271) · [extF80_eq.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/extF80_eq.c#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_4927f978f652b68d).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80_eq_signaling`](../../docs/core_catalog/bindings/number.lm2#L12961)

  **Форма вызова [`extF80_eq_signaling`](../../docs/core_catalog/bindings/number.lm2#L12961):**

  ```lm2
  number\float\softfloat\extF80_eq_signaling(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [extF80_eq_signaling.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_eq_signaling.c&lang=ru#line-43)

  Источник: [softfloat.h:274](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L274) · [extF80_eq_signaling.c:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/extF80_eq_signaling.c#L43)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_f2c93a4c8c3dc3b9).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80_isSignalingNaN`](../../docs/core_catalog/bindings/number.lm2#L13030)

  **Форма вызова [`extF80_isSignalingNaN`](../../docs/core_catalog/bindings/number.lm2#L13030):**

  ```lm2
  number\float\softfloat\extF80_isSignalingNaN(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [extF80_isSignalingNaN.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_isSignalingNaN.c&lang=ru#line-43)

  Источник: [softfloat.h:277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L277) · [extF80_isSignalingNaN.c:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/extF80_isSignalingNaN.c#L43)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_e7f3d13c0dab62a7).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80_le`](../../docs/core_catalog/bindings/number.lm2#L12967)

  **Форма вызова [`extF80_le`](../../docs/core_catalog/bindings/number.lm2#L12967):**

  ```lm2
  number\float\softfloat\extF80_le(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [extF80_le.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_le.c&lang=ru#line-44)

  Источник: [softfloat.h:272](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L272) · [extF80_le.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/extF80_le.c#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_2fb942029a90981d).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80_le_quiet`](../../docs/core_catalog/bindings/number.lm2#L12973)

  **Форма вызова [`extF80_le_quiet`](../../docs/core_catalog/bindings/number.lm2#L12973):**

  ```lm2
  number\float\softfloat\extF80_le_quiet(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [extF80_le_quiet.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_le_quiet.c&lang=ru#line-44)

  Источник: [softfloat.h:275](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L275) · [extF80_le_quiet.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/extF80_le_quiet.c#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_1bf2f94eeb71d1c3).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80_lt`](../../docs/core_catalog/bindings/number.lm2#L12979)

  **Форма вызова [`extF80_lt`](../../docs/core_catalog/bindings/number.lm2#L12979):**

  ```lm2
  number\float\softfloat\extF80_lt(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [extF80_lt.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_lt.c&lang=ru#line-44)

  Источник: [softfloat.h:273](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L273) · [extF80_lt.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/extF80_lt.c#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_d67e2002221dfbe5).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80_lt_quiet`](../../docs/core_catalog/bindings/number.lm2#L12985)

  **Форма вызова [`extF80_lt_quiet`](../../docs/core_catalog/bindings/number.lm2#L12985):**

  ```lm2
  number\float\softfloat\extF80_lt_quiet(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [extF80_lt_quiet.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_lt_quiet.c&lang=ru#line-44)

  Источник: [softfloat.h:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L276) · [extF80_lt_quiet.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/extF80_lt_quiet.c#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_938ef553ab52c13d).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

<a id="family-f128-2"></a>
### Формат binary128

**Аргументы:** `arg1`, `arg2` — Сравниваемые числа; `isSignalingNaN` получает только `arg1`. В `M`-формах оба операнда передаются адресами.

- [`number\float\f128M_eq`](../../docs/core_catalog/bindings/number.lm2#L14904)

  **Форма вызова [`f128M_eq`](../../docs/core_catalog/bindings/number.lm2#L14904):**

  ```lm2
  number\float\softfloat\f128M_eq(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [f128M_eq.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_eq.c&lang=ru#line-46) · [f128M_eq.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_eq.c&lang=ru#line-55)

  Источник: [softfloat.h:363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L363) · [f128M_eq.c:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f128M_eq.c#L46)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_367e49654803618c).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128M_eq_signaling`](../../docs/core_catalog/bindings/number.lm2#L14910)

  **Форма вызова [`f128M_eq_signaling`](../../docs/core_catalog/bindings/number.lm2#L14910):**

  ```lm2
  number\float\softfloat\f128M_eq_signaling(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [f128M_eq_signaling.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_eq_signaling.c&lang=ru#line-46) · [f128M_eq_signaling.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_eq_signaling.c&lang=ru#line-55)

  Источник: [softfloat.h:366](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L366) · [f128M_eq_signaling.c:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f128M_eq_signaling.c#L46)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_9ffe5a187fec92f8).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128M_isSignalingNaN`](../../docs/core_catalog/bindings/number.lm2#L14970)

  **Форма вызова [`f128M_isSignalingNaN`](../../docs/core_catalog/bindings/number.lm2#L14970):**

  ```lm2
  number\float\softfloat\f128M_isSignalingNaN(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [f128M_isSignalingNaN.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2F8086-SSE%2Ff128M_isSignalingNaN.c&lang=ru#line-45)

  Источник: [softfloat.h:369](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L369) · [f128M_isSignalingNaN.c:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/8086-SSE/f128M_isSignalingNaN.c#L45)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_5e30659d2e11738f).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128M_le`](../../docs/core_catalog/bindings/number.lm2#L14916)

  **Форма вызова [`f128M_le`](../../docs/core_catalog/bindings/number.lm2#L14916):**

  ```lm2
  number\float\softfloat\f128M_le(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [f128M_le.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_le.c&lang=ru#line-45) · [f128M_le.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_le.c&lang=ru#line-54)

  Источник: [softfloat.h:364](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L364) · [f128M_le.c:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f128M_le.c#L45)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_16e05efc015b3bbf).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128M_le_quiet`](../../docs/core_catalog/bindings/number.lm2#L14922)

  **Форма вызова [`f128M_le_quiet`](../../docs/core_catalog/bindings/number.lm2#L14922):**

  ```lm2
  number\float\softfloat\f128M_le_quiet(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [f128M_le_quiet.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_le_quiet.c&lang=ru#line-46) · [f128M_le_quiet.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_le_quiet.c&lang=ru#line-55)

  Источник: [softfloat.h:367](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L367) · [f128M_le_quiet.c:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f128M_le_quiet.c#L46)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_78b28f0b8494876f).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128M_lt`](../../docs/core_catalog/bindings/number.lm2#L14928)

  **Форма вызова [`f128M_lt`](../../docs/core_catalog/bindings/number.lm2#L14928):**

  ```lm2
  number\float\softfloat\f128M_lt(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [f128M_lt.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_lt.c&lang=ru#line-45) · [f128M_lt.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_lt.c&lang=ru#line-54)

  Источник: [softfloat.h:365](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L365) · [f128M_lt.c:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f128M_lt.c#L45)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_75a53630764a7267).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128M_lt_quiet`](../../docs/core_catalog/bindings/number.lm2#L14934)

  **Форма вызова [`f128M_lt_quiet`](../../docs/core_catalog/bindings/number.lm2#L14934):**

  ```lm2
  number\float\softfloat\f128M_lt_quiet(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [f128M_lt_quiet.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_lt_quiet.c&lang=ru#line-46) · [f128M_lt_quiet.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_lt_quiet.c&lang=ru#line-55)

  Источник: [softfloat.h:368](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L368) · [f128M_lt_quiet.c:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f128M_lt_quiet.c#L46)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_1165404494c28f93).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128_eq`](../../docs/core_catalog/bindings/number.lm2#L13109)

  **Форма вызова [`f128_eq`](../../docs/core_catalog/bindings/number.lm2#L13109):**

  ```lm2
  number\float\softfloat\f128_eq(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [f128_eq.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_eq.c&lang=ru#line-44)

  Источник: [softfloat.h:332](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L332) · [f128_eq.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f128_eq.c#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_21bab0c7a628db79).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128_eq_signaling`](../../docs/core_catalog/bindings/number.lm2#L13115)

  **Форма вызова [`f128_eq_signaling`](../../docs/core_catalog/bindings/number.lm2#L13115):**

  ```lm2
  number\float\softfloat\f128_eq_signaling(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [f128_eq_signaling.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_eq_signaling.c&lang=ru#line-43)

  Источник: [softfloat.h:335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L335) · [f128_eq_signaling.c:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f128_eq_signaling.c#L43)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_a4eae39389ab0bdc).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128_isSignalingNaN`](../../docs/core_catalog/bindings/number.lm2#L13184)

  **Форма вызова [`f128_isSignalingNaN`](../../docs/core_catalog/bindings/number.lm2#L13184):**

  ```lm2
  number\float\softfloat\f128_isSignalingNaN(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [f128_isSignalingNaN.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_isSignalingNaN.c&lang=ru#line-43)

  Источник: [softfloat.h:338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L338) · [f128_isSignalingNaN.c:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f128_isSignalingNaN.c#L43)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_28cd63699e3b2710).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128_le`](../../docs/core_catalog/bindings/number.lm2#L13121)

  **Форма вызова [`f128_le`](../../docs/core_catalog/bindings/number.lm2#L13121):**

  ```lm2
  number\float\softfloat\f128_le(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [f128_le.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_le.c&lang=ru#line-43)

  Источник: [softfloat.h:333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L333) · [f128_le.c:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f128_le.c#L43)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_e03647c6046b8b6b).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128_le_quiet`](../../docs/core_catalog/bindings/number.lm2#L13127)

  **Форма вызова [`f128_le_quiet`](../../docs/core_catalog/bindings/number.lm2#L13127):**

  ```lm2
  number\float\softfloat\f128_le_quiet(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [f128_le_quiet.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_le_quiet.c&lang=ru#line-44)

  Источник: [softfloat.h:336](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L336) · [f128_le_quiet.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f128_le_quiet.c#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_c034cf49c61de0ba).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128_lt`](../../docs/core_catalog/bindings/number.lm2#L13133)

  **Форма вызова [`f128_lt`](../../docs/core_catalog/bindings/number.lm2#L13133):**

  ```lm2
  number\float\softfloat\f128_lt(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [f128_lt.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_lt.c&lang=ru#line-43)

  Источник: [softfloat.h:334](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L334) · [f128_lt.c:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f128_lt.c#L43)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_f4a88891c2ff3da4).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128_lt_quiet`](../../docs/core_catalog/bindings/number.lm2#L13139)

  **Форма вызова [`f128_lt_quiet`](../../docs/core_catalog/bindings/number.lm2#L13139):**

  ```lm2
  number\float\softfloat\f128_lt_quiet(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [f128_lt_quiet.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_lt_quiet.c&lang=ru#line-44)

  Источник: [softfloat.h:337](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L337) · [f128_lt_quiet.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f128_lt_quiet.c#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_1f57d8d5e6c976a2).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

<a id="family-f16-2"></a>
### 16-битные представления

**Аргументы:** `arg1`, `arg2` — Сравниваемые числа; `isSignalingNaN` получает только `arg1`. В `M`-формах оба операнда передаются адресами.

- [`number\float\f16_eq`](../../docs/core_catalog/bindings/number.lm2#L13263)

  **Форма вызова [`f16_eq`](../../docs/core_catalog/bindings/number.lm2#L13263):**

  ```lm2
  number\float\softfloat\f16_eq(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [f16_eq.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_eq.c&lang=ru#line-44)

  Источник: [softfloat.h:164](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L164) · [f16_eq.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f16_eq.c#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_1e5ece3dd9a6085b).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f16_eq_signaling`](../../docs/core_catalog/bindings/number.lm2#L13269)

  **Форма вызова [`f16_eq_signaling`](../../docs/core_catalog/bindings/number.lm2#L13269):**

  ```lm2
  number\float\softfloat\f16_eq_signaling(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [f16_eq_signaling.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_eq_signaling.c&lang=ru#line-43)

  Источник: [softfloat.h:167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L167) · [f16_eq_signaling.c:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f16_eq_signaling.c#L43)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_2cedf6ac2fef4200).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f16_isSignalingNaN`](../../docs/core_catalog/bindings/number.lm2#L13338)

  **Форма вызова [`f16_isSignalingNaN`](../../docs/core_catalog/bindings/number.lm2#L13338):**

  ```lm2
  number\float\softfloat\f16_isSignalingNaN(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [f16_isSignalingNaN.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_isSignalingNaN.c&lang=ru#line-43)

  Источник: [softfloat.h:170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L170) · [f16_isSignalingNaN.c:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f16_isSignalingNaN.c#L43)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_eeb4e8e65c25d83e).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f16_le`](../../docs/core_catalog/bindings/number.lm2#L13275)

  **Форма вызова [`f16_le`](../../docs/core_catalog/bindings/number.lm2#L13275):**

  ```lm2
  number\float\softfloat\f16_le(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [f16_le.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_le.c&lang=ru#line-43)

  Источник: [softfloat.h:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L165) · [f16_le.c:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f16_le.c#L43)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_53f4e66b4d14c5ec).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f16_le_quiet`](../../docs/core_catalog/bindings/number.lm2#L13281)

  **Форма вызова [`f16_le_quiet`](../../docs/core_catalog/bindings/number.lm2#L13281):**

  ```lm2
  number\float\softfloat\f16_le_quiet(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [f16_le_quiet.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_le_quiet.c&lang=ru#line-44)

  Источник: [softfloat.h:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L168) · [f16_le_quiet.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f16_le_quiet.c#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_c38367ae37aafbb7).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f16_lt`](../../docs/core_catalog/bindings/number.lm2#L13287)

  **Форма вызова [`f16_lt`](../../docs/core_catalog/bindings/number.lm2#L13287):**

  ```lm2
  number\float\softfloat\f16_lt(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [f16_lt.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_lt.c&lang=ru#line-43)

  Источник: [softfloat.h:166](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L166) · [f16_lt.c:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f16_lt.c#L43)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_b33be2445b6e9bdc).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f16_lt_quiet`](../../docs/core_catalog/bindings/number.lm2#L13293)

  **Форма вызова [`f16_lt_quiet`](../../docs/core_catalog/bindings/number.lm2#L13293):**

  ```lm2
  number\float\softfloat\f16_lt_quiet(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [f16_lt_quiet.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_lt_quiet.c&lang=ru#line-44)

  Источник: [softfloat.h:169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L169) · [f16_lt_quiet.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f16_lt_quiet.c#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_9a47e8520825d2af).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

<a id="family-f32-2"></a>
### Формат binary32

**Аргументы:** `arg1`, `arg2` — Сравниваемые числа; `isSignalingNaN` получает только `arg1`. В `M`-формах оба операнда передаются адресами.

- [`number\float\f32_eq`](../../docs/core_catalog/bindings/number.lm2#L13417)

  **Форма вызова [`f32_eq`](../../docs/core_catalog/bindings/number.lm2#L13417):**

  ```lm2
  number\float\softfloat\f32_eq(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [f32_eq.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_eq.c&lang=ru#line-44)

  Источник: [softfloat.h:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L199) · [f32_eq.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f32_eq.c#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_fd52152f1afd7d6e).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f32_eq_signaling`](../../docs/core_catalog/bindings/number.lm2#L13423)

  **Форма вызова [`f32_eq_signaling`](../../docs/core_catalog/bindings/number.lm2#L13423):**

  ```lm2
  number\float\softfloat\f32_eq_signaling(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [f32_eq_signaling.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_eq_signaling.c&lang=ru#line-43)

  Источник: [softfloat.h:202](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L202) · [f32_eq_signaling.c:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f32_eq_signaling.c#L43)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_0de97c8e36c23621).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f32_isSignalingNaN`](../../docs/core_catalog/bindings/number.lm2#L13492)

  **Форма вызова [`f32_isSignalingNaN`](../../docs/core_catalog/bindings/number.lm2#L13492):**

  ```lm2
  number\float\softfloat\f32_isSignalingNaN(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [f32_isSignalingNaN.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_isSignalingNaN.c&lang=ru#line-43)

  Источник: [softfloat.h:205](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L205) · [f32_isSignalingNaN.c:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f32_isSignalingNaN.c#L43)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_85f75ff6579b686d).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f32_le`](../../docs/core_catalog/bindings/number.lm2#L13429)

  **Форма вызова [`f32_le`](../../docs/core_catalog/bindings/number.lm2#L13429):**

  ```lm2
  number\float\softfloat\f32_le(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [f32_le.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_le.c&lang=ru#line-43)

  Источник: [softfloat.h:200](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L200) · [f32_le.c:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f32_le.c#L43)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_7f0c90ad9c95c5e7).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f32_le_quiet`](../../docs/core_catalog/bindings/number.lm2#L13435)

  **Форма вызова [`f32_le_quiet`](../../docs/core_catalog/bindings/number.lm2#L13435):**

  ```lm2
  number\float\softfloat\f32_le_quiet(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [f32_le_quiet.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_le_quiet.c&lang=ru#line-44)

  Источник: [softfloat.h:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L203) · [f32_le_quiet.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f32_le_quiet.c#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_b381e09c412785d5).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f32_lt`](../../docs/core_catalog/bindings/number.lm2#L13441)

  **Форма вызова [`f32_lt`](../../docs/core_catalog/bindings/number.lm2#L13441):**

  ```lm2
  number\float\softfloat\f32_lt(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [f32_lt.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_lt.c&lang=ru#line-43)

  Источник: [softfloat.h:201](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L201) · [f32_lt.c:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f32_lt.c#L43)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_514e1c00bc14146b).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f32_lt_quiet`](../../docs/core_catalog/bindings/number.lm2#L13447)

  **Форма вызова [`f32_lt_quiet`](../../docs/core_catalog/bindings/number.lm2#L13447):**

  ```lm2
  number\float\softfloat\f32_lt_quiet(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [f32_lt_quiet.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_lt_quiet.c&lang=ru#line-44)

  Источник: [softfloat.h:204](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L204) · [f32_lt_quiet.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f32_lt_quiet.c#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_afcb79a64d31dccf).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

<a id="example-capi_fd52152f1afd7d6e"></a>
#### Шаблон вызова: `number\float\f32_eq`

Сравнение binary32 +0 и -0: по IEEE эти нули равны.

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        number\float\softfloat\float32_t: arg1
        number\float\softfloat\float32_t: arg2
        return: native_bool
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

[Пример LMX](../../docs/core_catalog/bindings/numeric_extra_softfloat.help.lm2#L51) · [Проверка LMX](../../docs/core_catalog/bindings/numeric_extra_softfloat.help.lm2#L65)

Статус исполнения проверок: `NOT_RUN`.

<a id="family-f64-2"></a>
### Формат binary64

**Аргументы:** `arg1`, `arg2` — Сравниваемые числа; `isSignalingNaN` получает только `arg1`. В `M`-формах оба операнда передаются адресами.

- [`number\float\f64_eq`](../../docs/core_catalog/bindings/number.lm2#L13571)

  **Форма вызова [`f64_eq`](../../docs/core_catalog/bindings/number.lm2#L13571):**

  ```lm2
  number\float\softfloat\f64_eq(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [f64_eq.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_eq.c&lang=ru#line-44)

  Источник: [softfloat.h:234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L234) · [f64_eq.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f64_eq.c#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_313bcb4f4ad97903).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f64_eq_signaling`](../../docs/core_catalog/bindings/number.lm2#L13577)

  **Форма вызова [`f64_eq_signaling`](../../docs/core_catalog/bindings/number.lm2#L13577):**

  ```lm2
  number\float\softfloat\f64_eq_signaling(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [f64_eq_signaling.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_eq_signaling.c&lang=ru#line-43)

  Источник: [softfloat.h:237](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L237) · [f64_eq_signaling.c:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f64_eq_signaling.c#L43)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_74b0c44f609a993c).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f64_isSignalingNaN`](../../docs/core_catalog/bindings/number.lm2#L13646)

  **Форма вызова [`f64_isSignalingNaN`](../../docs/core_catalog/bindings/number.lm2#L13646):**

  ```lm2
  number\float\softfloat\f64_isSignalingNaN(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [f64_isSignalingNaN.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_isSignalingNaN.c&lang=ru#line-43)

  Источник: [softfloat.h:240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L240) · [f64_isSignalingNaN.c:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f64_isSignalingNaN.c#L43)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_4e35b65da2f7a2ec).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f64_le`](../../docs/core_catalog/bindings/number.lm2#L13583)

  **Форма вызова [`f64_le`](../../docs/core_catalog/bindings/number.lm2#L13583):**

  ```lm2
  number\float\softfloat\f64_le(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [f64_le.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_le.c&lang=ru#line-43)

  Источник: [softfloat.h:235](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L235) · [f64_le.c:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f64_le.c#L43)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_f724c59f96d68642).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f64_le_quiet`](../../docs/core_catalog/bindings/number.lm2#L13589)

  **Форма вызова [`f64_le_quiet`](../../docs/core_catalog/bindings/number.lm2#L13589):**

  ```lm2
  number\float\softfloat\f64_le_quiet(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [f64_le_quiet.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_le_quiet.c&lang=ru#line-44)

  Источник: [softfloat.h:238](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L238) · [f64_le_quiet.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f64_le_quiet.c#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_7989ee3a62904c78).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f64_lt`](../../docs/core_catalog/bindings/number.lm2#L13595)

  **Форма вызова [`f64_lt`](../../docs/core_catalog/bindings/number.lm2#L13595):**

  ```lm2
  number\float\softfloat\f64_lt(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [f64_lt.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_lt.c&lang=ru#line-43)

  Источник: [softfloat.h:236](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L236) · [f64_lt.c:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f64_lt.c#L43)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_3fa1483a4dbf58de).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f64_lt_quiet`](../../docs/core_catalog/bindings/number.lm2#L13601)

  **Форма вызова [`f64_lt_quiet`](../../docs/core_catalog/bindings/number.lm2#L13601):**

  ```lm2
  number\float\softfloat\f64_lt_quiet(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [f64_lt_quiet.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_lt_quiet.c&lang=ru#line-44)

  Источник: [softfloat.h:239](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L239) · [f64_lt_quiet.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f64_lt_quiet.c#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_8e42d57607521465).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

<a id="purpose-arithmetic"></a>
## Арифметика

Режим округления и флаги исключений SoftFloat относятся к программной арифметике. После вычисления флаги показывают, например, неточный результат, переполнение или деление на ноль.


<a id="family-f80-3"></a>
### Расширенный 80-битный формат

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1`, `arg2` | Первый и второй операнды. В `M`-формах передаются адреса их представлений. |
| `arg3` | В обычном `mulAdd` `arg3` — третье слагаемое. В `M_add/sub/mul/div/rem` `arg3` — результат; в `M_mulAdd` третье значение — `arg3`, результат — `arg4`. |

- [`number\float\extF80M_add`](../../docs/core_catalog/bindings/number.lm2#L14461)

  **Форма вызова [`extF80M_add`](../../docs/core_catalog/bindings/number.lm2#L14461):**

  ```lm2
  number\float\softfloat\extF80M_add(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [extF80M_add.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_add.c&lang=ru#line-45) · [extF80M_add.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_add.c&lang=ru#line-86)

  Источник: [softfloat.h:294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L294) · [extF80M_add.c:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/extF80M_add.c#L45)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_94277bf8aba65950).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80M_div`](../../docs/core_catalog/bindings/number.lm2#L14468)

  **Форма вызова [`extF80M_div`](../../docs/core_catalog/bindings/number.lm2#L14468):**

  ```lm2
  number\float\softfloat\extF80M_div(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [extF80M_div.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_div.c&lang=ru#line-47) · [extF80M_div.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_div.c&lang=ru#line-58)

  Источник: [softfloat.h:297](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L297) · [extF80M_div.c:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/extF80M_div.c#L47)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_db92bdb30b64849a).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80M_mul`](../../docs/core_catalog/bindings/number.lm2#L14475)

  **Форма вызова [`extF80M_mul`](../../docs/core_catalog/bindings/number.lm2#L14475):**

  ```lm2
  number\float\softfloat\extF80M_mul(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [extF80M_mul.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_mul.c&lang=ru#line-47) · [extF80M_mul.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_mul.c&lang=ru#line-58)

  Источник: [softfloat.h:296](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L296) · [extF80M_mul.c:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/extF80M_mul.c#L47)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_56152a505740c0f5).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80M_rem`](../../docs/core_catalog/bindings/number.lm2#L14482)

  **Форма вызова [`extF80M_rem`](../../docs/core_catalog/bindings/number.lm2#L14482):**

  ```lm2
  number\float\softfloat\extF80M_rem(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [extF80M_rem.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_rem.c&lang=ru#line-47) · [extF80M_rem.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_rem.c&lang=ru#line-58)

  Источник: [softfloat.h:298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L298) · [extF80M_rem.c:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/extF80M_rem.c#L47)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_60d73e88105d0653).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80M_sub`](../../docs/core_catalog/bindings/number.lm2#L14489)

  **Форма вызова [`extF80M_sub`](../../docs/core_catalog/bindings/number.lm2#L14489):**

  ```lm2
  number\float\softfloat\extF80M_sub(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [extF80M_sub.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_sub.c&lang=ru#line-45) · [extF80M_sub.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_sub.c&lang=ru#line-86)

  Источник: [softfloat.h:295](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L295) · [extF80M_sub.c:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/extF80M_sub.c#L45)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_f4e8658ddc100e61).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80_add`](../../docs/core_catalog/bindings/number.lm2#L12920)

  **Форма вызова [`extF80_add`](../../docs/core_catalog/bindings/number.lm2#L12920):**

  ```lm2
  number\float\softfloat\extF80_add(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [extF80_add.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_add.c&lang=ru#line-43)

  Источник: [softfloat.h:265](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L265) · [extF80_add.c:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/extF80_add.c#L43)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_2c57de8a60a96b38).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80_div`](../../docs/core_catalog/bindings/number.lm2#L12926)

  **Форма вызова [`extF80_div`](../../docs/core_catalog/bindings/number.lm2#L12926):**

  ```lm2
  number\float\softfloat\extF80_div(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [extF80_div.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_div.c&lang=ru#line-44)

  Источник: [softfloat.h:268](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L268) · [extF80_div.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/extF80_div.c#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_02c7fee9df80acbe).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80_mul`](../../docs/core_catalog/bindings/number.lm2#L12932)

  **Форма вызова [`extF80_mul`](../../docs/core_catalog/bindings/number.lm2#L12932):**

  ```lm2
  number\float\softfloat\extF80_mul(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [extF80_mul.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_mul.c&lang=ru#line-44)

  Источник: [softfloat.h:267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L267) · [extF80_mul.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/extF80_mul.c#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_bbdda61bdb64d6aa).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80_rem`](../../docs/core_catalog/bindings/number.lm2#L12938)

  **Форма вызова [`extF80_rem`](../../docs/core_catalog/bindings/number.lm2#L12938):**

  ```lm2
  number\float\softfloat\extF80_rem(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [extF80_rem.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_rem.c&lang=ru#line-44)

  Источник: [softfloat.h:269](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L269) · [extF80_rem.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/extF80_rem.c#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_32b5b9b54c923e1c).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80_sub`](../../docs/core_catalog/bindings/number.lm2#L12944)

  **Форма вызова [`extF80_sub`](../../docs/core_catalog/bindings/number.lm2#L12944):**

  ```lm2
  number\float\softfloat\extF80_sub(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [extF80_sub.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_sub.c&lang=ru#line-43)

  Источник: [softfloat.h:266](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L266) · [extF80_sub.c:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/extF80_sub.c#L43)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_e45a72ced8c7af0f).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

<a id="family-f128-3"></a>
### Формат binary128

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1`, `arg2` | Первый и второй операнды. В `M`-формах передаются адреса их представлений. |
| `arg3`, `arg4` | В обычном `mulAdd` `arg3` — третье слагаемое. В `M_add/sub/mul/div/rem` `arg3` — результат; в `M_mulAdd` третье значение — `arg3`, результат — `arg4`. |

- [`number\float\f128M_add`](../../docs/core_catalog/bindings/number.lm2#L14652)

  **Форма вызова [`f128M_add`](../../docs/core_catalog/bindings/number.lm2#L14652):**

  ```lm2
  number\float\softfloat\f128M_add(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [f128M_add.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_add.c&lang=ru#line-46) · [f128M_add.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_add.c&lang=ru#line-84)

  Источник: [softfloat.h:353](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L353) · [f128M_add.c:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f128M_add.c#L46)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_4a5d22ceae5fac7e).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128M_div`](../../docs/core_catalog/bindings/number.lm2#L14659)

  **Форма вызова [`f128M_div`](../../docs/core_catalog/bindings/number.lm2#L14659):**

  ```lm2
  number\float\softfloat\f128M_div(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [f128M_div.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_div.c&lang=ru#line-47) · [f128M_div.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_div.c&lang=ru#line-57)

  Источник: [softfloat.h:360](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L360) · [f128M_div.c:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f128M_div.c#L47)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_27187426189e1c3d).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128M_mul`](../../docs/core_catalog/bindings/number.lm2#L14666)

  **Форма вызова [`f128M_mul`](../../docs/core_catalog/bindings/number.lm2#L14666):**

  ```lm2
  number\float\softfloat\f128M_mul(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [f128M_mul.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_mul.c&lang=ru#line-47) · [f128M_mul.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_mul.c&lang=ru#line-57)

  Источник: [softfloat.h:355](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L355) · [f128M_mul.c:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f128M_mul.c#L47)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_388180e5480360b7).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128M_mulAdd`](../../docs/core_catalog/bindings/number.lm2#L14639)

  **Форма вызова [`f128M_mulAdd`](../../docs/core_catalog/bindings/number.lm2#L14639):**

  ```lm2
  number\float\softfloat\f128M_mulAdd(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [f128M_mulAdd.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_mulAdd.c&lang=ru#line-45) · [f128M_mulAdd.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_mulAdd.c&lang=ru#line-73)

  Источник: [softfloat.h:357](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L357) · [f128M_mulAdd.c:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f128M_mulAdd.c#L45)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_64d66187fe2ef2b8).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128M_rem`](../../docs/core_catalog/bindings/number.lm2#L14673)

  **Форма вызова [`f128M_rem`](../../docs/core_catalog/bindings/number.lm2#L14673):**

  ```lm2
  number\float\softfloat\f128M_rem(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [f128M_rem.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_rem.c&lang=ru#line-47) · [f128M_rem.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_rem.c&lang=ru#line-57)

  Источник: [softfloat.h:361](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L361) · [f128M_rem.c:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f128M_rem.c#L47)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_cd5109b49ce58b90).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128M_sub`](../../docs/core_catalog/bindings/number.lm2#L14680)

  **Форма вызова [`f128M_sub`](../../docs/core_catalog/bindings/number.lm2#L14680):**

  ```lm2
  number\float\softfloat\f128M_sub(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [f128M_sub.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_sub.c&lang=ru#line-46) · [f128M_sub.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_sub.c&lang=ru#line-84)

  Источник: [softfloat.h:354](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L354) · [f128M_sub.c:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f128M_sub.c#L46)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_2e028c130dffa245).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128_add`](../../docs/core_catalog/bindings/number.lm2#L13061)

  **Форма вызова [`f128_add`](../../docs/core_catalog/bindings/number.lm2#L13061):**

  ```lm2
  number\float\softfloat\f128_add(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [f128_add.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_add.c&lang=ru#line-43)

  Источник: [softfloat.h:325](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L325) · [f128_add.c:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f128_add.c#L43)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_e70e656bfc1fd2cc).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128_div`](../../docs/core_catalog/bindings/number.lm2#L13067)

  **Форма вызова [`f128_div`](../../docs/core_catalog/bindings/number.lm2#L13067):**

  ```lm2
  number\float\softfloat\f128_div(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [f128_div.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_div.c&lang=ru#line-44)

  Источник: [softfloat.h:329](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L329) · [f128_div.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f128_div.c#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_1157ef3729ce03f4).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128_mul`](../../docs/core_catalog/bindings/number.lm2#L13073)

  **Форма вызова [`f128_mul`](../../docs/core_catalog/bindings/number.lm2#L13073):**

  ```lm2
  number\float\softfloat\f128_mul(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [f128_mul.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_mul.c&lang=ru#line-44)

  Источник: [softfloat.h:327](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L327) · [f128_mul.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f128_mul.c#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_bf405d39bea7a8d2).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128_mulAdd`](../../docs/core_catalog/bindings/number.lm2#L13098)

  **Форма вызова [`f128_mulAdd`](../../docs/core_catalog/bindings/number.lm2#L13098):**

  ```lm2
  number\float\softfloat\f128_mulAdd(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [f128_mulAdd.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_mulAdd.c&lang=ru#line-42)

  Источник: [softfloat.h:328](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L328) · [f128_mulAdd.c:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f128_mulAdd.c#L42)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_73c59907436a802e).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128_rem`](../../docs/core_catalog/bindings/number.lm2#L13079)

  **Форма вызова [`f128_rem`](../../docs/core_catalog/bindings/number.lm2#L13079):**

  ```lm2
  number\float\softfloat\f128_rem(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [f128_rem.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_rem.c&lang=ru#line-44)

  Источник: [softfloat.h:330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L330) · [f128_rem.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f128_rem.c#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_38b5224be755b261).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128_sub`](../../docs/core_catalog/bindings/number.lm2#L13085)

  **Форма вызова [`f128_sub`](../../docs/core_catalog/bindings/number.lm2#L13085):**

  ```lm2
  number\float\softfloat\f128_sub(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [f128_sub.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_sub.c&lang=ru#line-43)

  Источник: [softfloat.h:326](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L326) · [f128_sub.c:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f128_sub.c#L43)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_49b20d79936d47eb).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

<a id="family-f16-3"></a>
### 16-битные представления

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1`, `arg2` | Первый и второй операнды. В `M`-формах передаются адреса их представлений. |
| `arg3` | В обычном `mulAdd` `arg3` — третье слагаемое. В `M_add/sub/mul/div/rem` `arg3` — результат; в `M_mulAdd` третье значение — `arg3`, результат — `arg4`. |

- [`number\float\f16_add`](../../docs/core_catalog/bindings/number.lm2#L13215)

  **Форма вызова [`f16_add`](../../docs/core_catalog/bindings/number.lm2#L13215):**

  ```lm2
  number\float\softfloat\f16_add(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [f16_add.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_add.c&lang=ru#line-43)

  Источник: [softfloat.h:157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L157) · [f16_add.c:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f16_add.c#L43)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_5480714c999883ca).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f16_div`](../../docs/core_catalog/bindings/number.lm2#L13221)

  **Форма вызова [`f16_div`](../../docs/core_catalog/bindings/number.lm2#L13221):**

  ```lm2
  number\float\softfloat\f16_div(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [f16_div.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_div.c&lang=ru#line-47)

  Источник: [softfloat.h:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L161) · [f16_div.c:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f16_div.c#L47)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_5d3c905956ae4dcc).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f16_mul`](../../docs/core_catalog/bindings/number.lm2#L13227)

  **Форма вызова [`f16_mul`](../../docs/core_catalog/bindings/number.lm2#L13227):**

  ```lm2
  number\float\softfloat\f16_mul(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [f16_mul.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_mul.c&lang=ru#line-44)

  Источник: [softfloat.h:159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L159) · [f16_mul.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f16_mul.c#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_840d3e110aae4c0b).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f16_mulAdd`](../../docs/core_catalog/bindings/number.lm2#L13252)

  **Форма вызова [`f16_mulAdd`](../../docs/core_catalog/bindings/number.lm2#L13252):**

  ```lm2
  number\float\softfloat\f16_mulAdd(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [f16_mulAdd.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_mulAdd.c&lang=ru#line-42)

  Источник: [softfloat.h:160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L160) · [f16_mulAdd.c:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f16_mulAdd.c#L42)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_644e0c15c30540a4).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f16_rem`](../../docs/core_catalog/bindings/number.lm2#L13233)

  **Форма вызова [`f16_rem`](../../docs/core_catalog/bindings/number.lm2#L13233):**

  ```lm2
  number\float\softfloat\f16_rem(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [f16_rem.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_rem.c&lang=ru#line-44)

  Источник: [softfloat.h:162](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L162) · [f16_rem.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f16_rem.c#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_432477f7a1b7ed24).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f16_sub`](../../docs/core_catalog/bindings/number.lm2#L13239)

  **Форма вызова [`f16_sub`](../../docs/core_catalog/bindings/number.lm2#L13239):**

  ```lm2
  number\float\softfloat\f16_sub(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [f16_sub.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_sub.c&lang=ru#line-43)

  Источник: [softfloat.h:158](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L158) · [f16_sub.c:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f16_sub.c#L43)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_eedc30f6086699d9).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

<a id="family-f32-3"></a>
### Формат binary32

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1`, `arg2` | Первый и второй операнды. В `M`-формах передаются адреса их представлений. |
| `arg3` | В обычном `mulAdd` `arg3` — третье слагаемое. В `M_add/sub/mul/div/rem` `arg3` — результат; в `M_mulAdd` третье значение — `arg3`, результат — `arg4`. |

- [`number\float\f32_add`](../../docs/core_catalog/bindings/number.lm2#L13369)

  **Форма вызова [`f32_add`](../../docs/core_catalog/bindings/number.lm2#L13369):**

  ```lm2
  number\float\softfloat\f32_add(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [f32_add.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_add.c&lang=ru#line-43)

  Источник: [softfloat.h:192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L192) · [f32_add.c:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f32_add.c#L43)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_1c243ee297004c7e).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f32_div`](../../docs/core_catalog/bindings/number.lm2#L13375)

  **Форма вызова [`f32_div`](../../docs/core_catalog/bindings/number.lm2#L13375):**

  ```lm2
  number\float\softfloat\f32_div(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [f32_div.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_div.c&lang=ru#line-44)

  Источник: [softfloat.h:196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L196) · [f32_div.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f32_div.c#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_906bc918952e7d7c).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f32_mul`](../../docs/core_catalog/bindings/number.lm2#L13381)

  **Форма вызова [`f32_mul`](../../docs/core_catalog/bindings/number.lm2#L13381):**

  ```lm2
  number\float\softfloat\f32_mul(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [f32_mul.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_mul.c&lang=ru#line-44)

  Источник: [softfloat.h:194](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L194) · [f32_mul.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f32_mul.c#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_6610eaaa4e6c7374).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f32_mulAdd`](../../docs/core_catalog/bindings/number.lm2#L13406)

  **Форма вызова [`f32_mulAdd`](../../docs/core_catalog/bindings/number.lm2#L13406):**

  ```lm2
  number\float\softfloat\f32_mulAdd(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [f32_mulAdd.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_mulAdd.c&lang=ru#line-42)

  Источник: [softfloat.h:195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L195) · [f32_mulAdd.c:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f32_mulAdd.c#L42)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_134c0c119f596a27).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f32_rem`](../../docs/core_catalog/bindings/number.lm2#L13387)

  **Форма вызова [`f32_rem`](../../docs/core_catalog/bindings/number.lm2#L13387):**

  ```lm2
  number\float\softfloat\f32_rem(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [f32_rem.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_rem.c&lang=ru#line-44)

  Источник: [softfloat.h:197](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L197) · [f32_rem.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f32_rem.c#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_38a8e6fe8acdfb48).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f32_sub`](../../docs/core_catalog/bindings/number.lm2#L13393)

  **Форма вызова [`f32_sub`](../../docs/core_catalog/bindings/number.lm2#L13393):**

  ```lm2
  number\float\softfloat\f32_sub(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [f32_sub.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_sub.c&lang=ru#line-43)

  Источник: [softfloat.h:193](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L193) · [f32_sub.c:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f32_sub.c#L43)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_59569f001979613b).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

<a id="family-f64-3"></a>
### Формат binary64

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1`, `arg2` | Первый и второй операнды. В `M`-формах передаются адреса их представлений. |
| `arg3` | В обычном `mulAdd` `arg3` — третье слагаемое. В `M_add/sub/mul/div/rem` `arg3` — результат; в `M_mulAdd` третье значение — `arg3`, результат — `arg4`. |

- [`number\float\f64_add`](../../docs/core_catalog/bindings/number.lm2#L13523)

  **Форма вызова [`f64_add`](../../docs/core_catalog/bindings/number.lm2#L13523):**

  ```lm2
  number\float\softfloat\f64_add(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [f64_add.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_add.c&lang=ru#line-43)

  Источник: [softfloat.h:227](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L227) · [f64_add.c:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f64_add.c#L43)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_6be15be8fda95332).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f64_div`](../../docs/core_catalog/bindings/number.lm2#L13529)

  **Форма вызова [`f64_div`](../../docs/core_catalog/bindings/number.lm2#L13529):**

  ```lm2
  number\float\softfloat\f64_div(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [f64_div.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_div.c&lang=ru#line-44)

  Источник: [softfloat.h:231](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L231) · [f64_div.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f64_div.c#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_d4957181f28596f8).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f64_mul`](../../docs/core_catalog/bindings/number.lm2#L13535)

  **Форма вызова [`f64_mul`](../../docs/core_catalog/bindings/number.lm2#L13535):**

  ```lm2
  number\float\softfloat\f64_mul(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [f64_mul.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_mul.c&lang=ru#line-44)

  Источник: [softfloat.h:229](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L229) · [f64_mul.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f64_mul.c#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_9420b1b8c354b179).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f64_mulAdd`](../../docs/core_catalog/bindings/number.lm2#L13560)

  **Форма вызова [`f64_mulAdd`](../../docs/core_catalog/bindings/number.lm2#L13560):**

  ```lm2
  number\float\softfloat\f64_mulAdd(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [f64_mulAdd.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_mulAdd.c&lang=ru#line-42)

  Источник: [softfloat.h:230](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L230) · [f64_mulAdd.c:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f64_mulAdd.c#L42)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_d1e7aa96cf23a65d).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f64_rem`](../../docs/core_catalog/bindings/number.lm2#L13541)

  **Форма вызова [`f64_rem`](../../docs/core_catalog/bindings/number.lm2#L13541):**

  ```lm2
  number\float\softfloat\f64_rem(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [f64_rem.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_rem.c&lang=ru#line-44)

  Источник: [softfloat.h:232](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L232) · [f64_rem.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f64_rem.c#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_8aa8e33ed3f113fd).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f64_sub`](../../docs/core_catalog/bindings/number.lm2#L13547)

  **Форма вызова [`f64_sub`](../../docs/core_catalog/bindings/number.lm2#L13547):**

  ```lm2
  number\float\softfloat\f64_sub(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [f64_sub.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_sub.c&lang=ru#line-43)

  Источник: [softfloat.h:228](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L228) · [f64_sub.c:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f64_sub.c#L43)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_1b5a96a2a6076c40).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

<a id="purpose-transcendental"></a>
## Степени, корни и специальные функции

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1` | Число, из которого вычисляется квадратный корень. |
| `arg2` | Выходное представление в `extF80M_sqrt` и `f128M_sqrt`; остальные формы возвращают число значением. |

- [`number\float\extF80M_sqrt`](../../docs/core_catalog/bindings/number.lm2#L14500)

  **Форма вызова [`extF80M_sqrt`](../../docs/core_catalog/bindings/number.lm2#L14500):**

  ```lm2
  number\float\softfloat\extF80M_sqrt(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [extF80M_sqrt.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_sqrt.c&lang=ru#line-46) · [extF80M_sqrt.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_sqrt.c&lang=ru#line-55)

  Источник: [softfloat.h:299](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L299) · [extF80M_sqrt.c:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/extF80M_sqrt.c#L46)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_6e187ecc809b35af).

  **По теме:** [DevDocs: sqrt (связанная операция C)](https://devdocs.io/c/numeric/math/sqrt) · [Википедия: Корень (математика)](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D0%B5%D0%BD%D1%8C_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80_sqrt`](../../docs/core_catalog/bindings/number.lm2#L12909)

  **Форма вызова [`extF80_sqrt`](../../docs/core_catalog/bindings/number.lm2#L12909):**

  ```lm2
  number\float\softfloat\extF80_sqrt(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [extF80_sqrt.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_sqrt.c&lang=ru#line-44)

  Источник: [softfloat.h:270](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L270) · [extF80_sqrt.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/extF80_sqrt.c#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_60b84e9cfac9b587).

  **По теме:** [DevDocs: sqrt (связанная операция C)](https://devdocs.io/c/numeric/math/sqrt) · [Википедия: Корень (математика)](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D0%B5%D0%BD%D1%8C_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128M_sqrt`](../../docs/core_catalog/bindings/number.lm2#L14702)

  **Форма вызова [`f128M_sqrt`](../../docs/core_catalog/bindings/number.lm2#L14702):**

  ```lm2
  number\float\softfloat\f128M_sqrt(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [f128M_sqrt.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_sqrt.c&lang=ru#line-46) · [f128M_sqrt.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_sqrt.c&lang=ru#line-55)

  Источник: [softfloat.h:362](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L362) · [f128M_sqrt.c:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f128M_sqrt.c#L46)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_c9458016fc81db43).

  **По теме:** [DevDocs: sqrt (связанная операция C)](https://devdocs.io/c/numeric/math/sqrt) · [Википедия: Корень (математика)](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D0%B5%D0%BD%D1%8C_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128_sqrt`](../../docs/core_catalog/bindings/number.lm2#L13050)

  **Форма вызова [`f128_sqrt`](../../docs/core_catalog/bindings/number.lm2#L13050):**

  ```lm2
  number\float\softfloat\f128_sqrt(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [f128_sqrt.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_sqrt.c&lang=ru#line-44)

  Источник: [softfloat.h:331](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L331) · [f128_sqrt.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f128_sqrt.c#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_5ff6f7af24468277).

  **По теме:** [DevDocs: sqrt (связанная операция C)](https://devdocs.io/c/numeric/math/sqrt) · [Википедия: Корень (математика)](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D0%B5%D0%BD%D1%8C_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f16_sqrt`](../../docs/core_catalog/bindings/number.lm2#L13204)

  **Форма вызова [`f16_sqrt`](../../docs/core_catalog/bindings/number.lm2#L13204):**

  ```lm2
  number\float\softfloat\f16_sqrt(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [f16_sqrt.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_sqrt.c&lang=ru#line-47)

  Источник: [softfloat.h:163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L163) · [f16_sqrt.c:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f16_sqrt.c#L47)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_6c9d879d129b7849).

  **По теме:** [DevDocs: sqrt (связанная операция C)](https://devdocs.io/c/numeric/math/sqrt) · [Википедия: Корень (математика)](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D0%B5%D0%BD%D1%8C_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f32_sqrt`](../../docs/core_catalog/bindings/number.lm2#L13358)

  **Форма вызова [`f32_sqrt`](../../docs/core_catalog/bindings/number.lm2#L13358):**

  ```lm2
  number\float\softfloat\f32_sqrt(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [f32_sqrt.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_sqrt.c&lang=ru#line-44)

  Источник: [softfloat.h:198](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L198) · [f32_sqrt.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f32_sqrt.c#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_da15f789be9e1d22).

  **По теме:** [DevDocs: sqrt (связанная операция C)](https://devdocs.io/c/numeric/math/sqrt) · [Википедия: Корень (математика)](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D0%B5%D0%BD%D1%8C_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f64_sqrt`](../../docs/core_catalog/bindings/number.lm2#L13512)

  **Форма вызова [`f64_sqrt`](../../docs/core_catalog/bindings/number.lm2#L13512):**

  ```lm2
  number\float\softfloat\f64_sqrt(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [f64_sqrt.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_sqrt.c&lang=ru#line-44)

  Источник: [softfloat.h:233](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L233) · [f64_sqrt.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f64_sqrt.c#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_f43747a304a4ec1f).

  **По теме:** [DevDocs: sqrt (связанная операция C)](https://devdocs.io/c/numeric/math/sqrt) · [Википедия: Корень (математика)](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D0%B5%D0%BD%D1%8C_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

<a id="purpose-context"></a>
## Контексты, память и диагностика

**Аргументы:** `arg1` — Битовая маска флагов IEEE 754, добавляемая к текущему состоянию SoftFloat.

- [`number\float\softfloat_raiseFlags`](../../docs/core_catalog/bindings/number.lm2#L15074)

  ---------------------------------------------------------------------------- | Вызывает исключения, указанные `flags'. Floating-point traps can be | defined here if desired. It is currently not possible for such a trap | to substitute a result value. If traps are not implemented, this routine | should be simply `softfloat_exceptionFlags |= flags;'. ----------------------------------------------------------------------------

  **Форма вызова [`softfloat_raiseFlags`](../../docs/core_catalog/bindings/number.lm2#L15074):**

  ```lm2
  number\float\softfloat\softfloat_raiseFlags(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [softfloat_raiseFlags.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2F8086-SSE%2Fsoftfloat_raiseFlags.c&lang=ru#line-46)

  Источник: [softfloat_raiseFlags.c:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/8086-SSE/softfloat_raiseFlags.c#L40) · [softfloat.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L95)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_6c03e5dc42ae5b4e).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

[Все группы операторов](../operators.ru.md)
