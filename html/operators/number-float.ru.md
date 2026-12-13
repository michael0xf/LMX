# Числа с плавающей точкой

Числа с плавающей точкой — библиотеки Berkeley SoftFloat и FP16.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `number\float`.

Эти операции используют явно заданные двоичные форматы: binary16, binary32, binary64, расширенный 80-битный и binary128. Аргумент содержит код числа соответствующего формата. Преобразования `fp16_ieee` используют IEEE binary16, а `fp16_alt` — альтернативный 16-битный формат ARM.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| FP16 | [Справка](../../docs/core_catalog/bindings/numeric_extra_fp16.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/numeric_extra_fp16.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/number.lm2#L13029) | Преобразования половинной точности IEEE и альтернативного формата ARM. |
| Berkeley SoftFloat | [Справка](../../docs/core_catalog/bindings/numeric_extra_softfloat.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/number.lm2#L13130) | Программные операции IEEE над структурами с явными битовыми представлениями чисел. |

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

- [`number\float\extF80M_roundToInt`](../../docs/core_catalog/bindings/number.lm2#L14818)

  **Форма вызова [`extF80M_roundToInt`](../../docs/core_catalog/bindings/number.lm2#L14818):**

  ```lm2
  number\float\softfloat\extF80M_roundToInt(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C — варианты исходников:** [extF80M_roundToInt.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_roundToInt.c&lang=ru#line-47) · [extF80M_roundToInt.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_roundToInt.c&lang=ru#line-62)

  Источник: [softfloat.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-292) · [Адаптер LMX: number.lm2:14808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14808) · [extF80M_roundToInt.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_roundToInt.c&lang=ru#line-47)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_1002d6d4221d7474).

  **По теме:** [DevDocs: Числовые преобразования в C: по теме](https://devdocs.io/c/language/conversion) · [Википедия: Округление](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D1%80%D1%83%D0%B3%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80M_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L14750)

  **Форма вызова [`extF80M_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L14750):**

  ```lm2
  number\float\softfloat\extF80M_to_f128M(input_arg1 input_arg2)
  ```

  **Реализация C — варианты исходников:** [extF80M_to_f128M.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_f128M.c&lang=ru#line-46) · [extF80M_to_f128M.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_f128M.c&lang=ru#line-55)

  Источник: [softfloat.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-290) · [Адаптер LMX: number.lm2:14744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14744) · [extF80M_to_f128M.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_f128M.c&lang=ru#line-46)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_0f856cf795768cc3).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80M_to_f16`](../../docs/core_catalog/bindings/number.lm2#L15104)

  **Форма вызова [`extF80M_to_f16`](../../docs/core_catalog/bindings/number.lm2#L15104):**

  ```lm2
  number\float\softfloat\extF80M_to_f16(input_arg1)
  ```

  **Реализация C — варианты исходников:** [extF80M_to_f16.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_f16.c&lang=ru#line-46) · [extF80M_to_f16.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_f16.c&lang=ru#line-55)

  Источник: [softfloat.h:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-287) · [Адаптер LMX: number.lm2:15099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-15099) · [extF80M_to_f16.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_f16.c&lang=ru#line-46)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_fddd1b965fde99e8).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80M_to_f32`](../../docs/core_catalog/bindings/number.lm2#L15113)

  **Форма вызова [`extF80M_to_f32`](../../docs/core_catalog/bindings/number.lm2#L15113):**

  ```lm2
  number\float\softfloat\extF80M_to_f32(input_arg1)
  ```

  **Реализация C — варианты исходников:** [extF80M_to_f32.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_f32.c&lang=ru#line-46) · [extF80M_to_f32.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_f32.c&lang=ru#line-55)

  Источник: [softfloat.h:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-288) · [Адаптер LMX: number.lm2:15108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-15108) · [extF80M_to_f32.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_f32.c&lang=ru#line-46)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_f73e8cd9ef67150f).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80M_to_f64`](../../docs/core_catalog/bindings/number.lm2#L15122)

  **Форма вызова [`extF80M_to_f64`](../../docs/core_catalog/bindings/number.lm2#L15122):**

  ```lm2
  number\float\softfloat\extF80M_to_f64(input_arg1)
  ```

  **Реализация C — варианты исходников:** [extF80M_to_f64.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_f64.c&lang=ru#line-46) · [extF80M_to_f64.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_f64.c&lang=ru#line-55)

  Источник: [softfloat.h:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-289) · [Адаптер LMX: number.lm2:15117](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-15117) · [extF80M_to_f64.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_f64.c&lang=ru#line-46)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_f3a52bcc6461a1d6).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80M_to_i32`](../../docs/core_catalog/bindings/number.lm2#L14764)

  **Форма вызова [`extF80M_to_i32`](../../docs/core_catalog/bindings/number.lm2#L14764):**

  ```lm2
  number\float\softfloat\extF80M_to_i32(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C — варианты исходников:** [extF80M_to_i32.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_i32.c&lang=ru#line-47) · [extF80M_to_i32.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_i32.c&lang=ru#line-58)

  Источник: [softfloat.h:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-281) · [Адаптер LMX: number.lm2:14755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14755) · [extF80M_to_i32.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_i32.c&lang=ru#line-47)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_1f2b0b61dd1bb3d5).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80M_to_i32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14654)

  **Форма вызова [`extF80M_to_i32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14654):**

  ```lm2
  number\float\softfloat\extF80M_to_i32_r_minMag(input_arg1 input_arg2)
  ```

  **Реализация C — варианты исходников:** [extF80M_to_i32_r_minMag.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_i32_r_minMag.c&lang=ru#line-46) · [extF80M_to_i32_r_minMag.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_i32_r_minMag.c&lang=ru#line-55)

  Источник: [softfloat.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-285) · [Адаптер LMX: number.lm2:14647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14647) · [extF80M_to_i32_r_minMag.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_i32_r_minMag.c&lang=ru#line-46)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_479160f805fe7565).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80M_to_i64`](../../docs/core_catalog/bindings/number.lm2#L14777)

  **Форма вызова [`extF80M_to_i64`](../../docs/core_catalog/bindings/number.lm2#L14777):**

  ```lm2
  number\float\softfloat\extF80M_to_i64(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C — варианты исходников:** [extF80M_to_i64.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_i64.c&lang=ru#line-47) · [extF80M_to_i64.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_i64.c&lang=ru#line-58)

  Источник: [softfloat.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-282) · [Адаптер LMX: number.lm2:14768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14768) · [extF80M_to_i64.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_i64.c&lang=ru#line-47)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_3494e5a8f4002ac5).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80M_to_i64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14665)

  **Форма вызова [`extF80M_to_i64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14665):**

  ```lm2
  number\float\softfloat\extF80M_to_i64_r_minMag(input_arg1 input_arg2)
  ```

  **Реализация C — варианты исходников:** [extF80M_to_i64_r_minMag.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_i64_r_minMag.c&lang=ru#line-46) · [extF80M_to_i64_r_minMag.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_i64_r_minMag.c&lang=ru#line-55)

  Источник: [softfloat.h:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-286) · [Адаптер LMX: number.lm2:14658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14658) · [extF80M_to_i64_r_minMag.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_i64_r_minMag.c&lang=ru#line-46)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_9fbbe1d1c470c333).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80M_to_ui32`](../../docs/core_catalog/bindings/number.lm2#L14790)

  **Форма вызова [`extF80M_to_ui32`](../../docs/core_catalog/bindings/number.lm2#L14790):**

  ```lm2
  number\float\softfloat\extF80M_to_ui32(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C — варианты исходников:** [extF80M_to_ui32.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_ui32.c&lang=ru#line-47) · [extF80M_to_ui32.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_ui32.c&lang=ru#line-58)

  Источник: [softfloat.h:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-279) · [Адаптер LMX: number.lm2:14781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14781) · [extF80M_to_ui32.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_ui32.c&lang=ru#line-47)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_dc14c34e1eedc9d0).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80M_to_ui32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14676)

  **Форма вызова [`extF80M_to_ui32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14676):**

  ```lm2
  number\float\softfloat\extF80M_to_ui32_r_minMag(input_arg1 input_arg2)
  ```

  **Реализация C — варианты исходников:** [extF80M_to_ui32_r_minMag.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_ui32_r_minMag.c&lang=ru#line-46) · [extF80M_to_ui32_r_minMag.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_ui32_r_minMag.c&lang=ru#line-55)

  Источник: [softfloat.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-283) · [Адаптер LMX: number.lm2:14669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14669) · [extF80M_to_ui32_r_minMag.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_ui32_r_minMag.c&lang=ru#line-46)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_f3bdf9cfce9935cb).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80M_to_ui64`](../../docs/core_catalog/bindings/number.lm2#L14803)

  **Форма вызова [`extF80M_to_ui64`](../../docs/core_catalog/bindings/number.lm2#L14803):**

  ```lm2
  number\float\softfloat\extF80M_to_ui64(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C — варианты исходников:** [extF80M_to_ui64.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_ui64.c&lang=ru#line-47) · [extF80M_to_ui64.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_ui64.c&lang=ru#line-58)

  Источник: [softfloat.h:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-280) · [Адаптер LMX: number.lm2:14794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14794) · [extF80M_to_ui64.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_ui64.c&lang=ru#line-47)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_f610bb96bf8609d0).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80M_to_ui64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14687)

  **Форма вызова [`extF80M_to_ui64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14687):**

  ```lm2
  number\float\softfloat\extF80M_to_ui64_r_minMag(input_arg1 input_arg2)
  ```

  **Реализация C — варианты исходников:** [extF80M_to_ui64_r_minMag.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_ui64_r_minMag.c&lang=ru#line-46) · [extF80M_to_ui64_r_minMag.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_ui64_r_minMag.c&lang=ru#line-55)

  Источник: [softfloat.h:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-284) · [Адаптер LMX: number.lm2:14680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14680) · [extF80M_to_ui64_r_minMag.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_ui64_r_minMag.c&lang=ru#line-46)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_951a27482d72f6be).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80_roundToInt`](../../docs/core_catalog/bindings/number.lm2#L14036)

  **Форма вызова [`extF80_roundToInt`](../../docs/core_catalog/bindings/number.lm2#L14036):**

  ```lm2
  number\float\softfloat\extF80_roundToInt(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [extF80_roundToInt.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_roundToInt.c&lang=ru#line-45)

  Источник: [softfloat.h:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-264) · [Адаптер LMX: number.lm2:14027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14027) · [extF80_roundToInt.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_roundToInt.c&lang=ru#line-45)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_9b12329295901522).

  **По теме:** [DevDocs: Числовые преобразования в C: по теме](https://devdocs.io/c/language/conversion) · [Википедия: Округление](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D1%80%D1%83%D0%B3%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80_to_f128`](../../docs/core_catalog/bindings/number.lm2#L13233)

  **Форма вызова [`extF80_to_f128`](../../docs/core_catalog/bindings/number.lm2#L13233):**

  ```lm2
  number\float\softfloat\extF80_to_f128(input_arg1)
  ```

  **Реализация C:** [extF80_to_f128.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_f128.c&lang=ru#line-44)

  Источник: [softfloat.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-263) · [Адаптер LMX: number.lm2:13228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13228) · [extF80_to_f128.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_f128.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_7e3c8db0562c27d1).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80_to_f16`](../../docs/core_catalog/bindings/number.lm2#L13242)

  **Форма вызова [`extF80_to_f16`](../../docs/core_catalog/bindings/number.lm2#L13242):**

  ```lm2
  number\float\softfloat\extF80_to_f16(input_arg1)
  ```

  <a id="worked-capi_ee6225fb6690d562"></a>
  **Пример на LMX · `extF80_to_f16`**

  Соберём входные данные для `extF80_to_f16` в одном описании метода.

  ```lm2
  ReadExtF80ToF16:
      number\float\softfloat\extFloat80_t: inputExtFloat80T1
      return: number\float\softfloat\float16_t
      run:
          return: number\float\softfloat\extF80_to_f16(inputExtFloat80T1)
  ```

  При вызове `run` получим значение типа `float16_t`. Его можно передать следующему методу с таким же типом входа.

  **Реализация C:** [extF80_to_f16.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_f16.c&lang=ru#line-44)

  Источник: [softfloat.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-260) · [Адаптер LMX: number.lm2:13237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13237) · [extF80_to_f16.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_f16.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_ee6225fb6690d562).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80_to_f32`](../../docs/core_catalog/bindings/number.lm2#L13251)

  **Форма вызова [`extF80_to_f32`](../../docs/core_catalog/bindings/number.lm2#L13251):**

  ```lm2
  number\float\softfloat\extF80_to_f32(input_arg1)
  ```

  **Реализация C:** [extF80_to_f32.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_f32.c&lang=ru#line-44)

  Источник: [softfloat.h:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-261) · [Адаптер LMX: number.lm2:13246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13246) · [extF80_to_f32.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_f32.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_74c51d8a56a4db89).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80_to_f64`](../../docs/core_catalog/bindings/number.lm2#L13260)

  **Форма вызова [`extF80_to_f64`](../../docs/core_catalog/bindings/number.lm2#L13260):**

  ```lm2
  number\float\softfloat\extF80_to_f64(input_arg1)
  ```

  **Реализация C:** [extF80_to_f64.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_f64.c&lang=ru#line-44)

  Источник: [softfloat.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-262) · [Адаптер LMX: number.lm2:13255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13255) · [extF80_to_f64.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_f64.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_b34b4a89521e94b1).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80_to_i32`](../../docs/core_catalog/bindings/number.lm2#L14049)

  **Форма вызова [`extF80_to_i32`](../../docs/core_catalog/bindings/number.lm2#L14049):**

  ```lm2
  number\float\softfloat\extF80_to_i32(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [extF80_to_i32.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_i32.c&lang=ru#line-45)

  Источник: [softfloat.h:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-254) · [Адаптер LMX: number.lm2:14040](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14040) · [extF80_to_i32.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_i32.c&lang=ru#line-45)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_7e49cbd5044ea73e).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80_to_i32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L13989)

  **Форма вызова [`extF80_to_i32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L13989):**

  ```lm2
  number\float\softfloat\extF80_to_i32_r_minMag(input_arg1 input_arg2)
  ```

  **Реализация C:** [extF80_to_i32_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_i32_r_minMag.c&lang=ru#line-44)

  Источник: [softfloat.h:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-258) · [Адаптер LMX: number.lm2:13982](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13982) · [extF80_to_i32_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_i32_r_minMag.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_9f9363ccebc9918d).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80_to_i64`](../../docs/core_catalog/bindings/number.lm2#L14062)

  **Форма вызова [`extF80_to_i64`](../../docs/core_catalog/bindings/number.lm2#L14062):**

  ```lm2
  number\float\softfloat\extF80_to_i64(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [extF80_to_i64.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_i64.c&lang=ru#line-45)

  Источник: [softfloat.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-255) · [Адаптер LMX: number.lm2:14053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14053) · [extF80_to_i64.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_i64.c&lang=ru#line-45)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_4af99881e5570623).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80_to_i64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14000)

  **Форма вызова [`extF80_to_i64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14000):**

  ```lm2
  number\float\softfloat\extF80_to_i64_r_minMag(input_arg1 input_arg2)
  ```

  **Реализация C:** [extF80_to_i64_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_i64_r_minMag.c&lang=ru#line-44)

  Источник: [softfloat.h:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-259) · [Адаптер LMX: number.lm2:13993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13993) · [extF80_to_i64_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_i64_r_minMag.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_55a2c4313a72ae71).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80_to_ui32`](../../docs/core_catalog/bindings/number.lm2#L14075)

  **Форма вызова [`extF80_to_ui32`](../../docs/core_catalog/bindings/number.lm2#L14075):**

  ```lm2
  number\float\softfloat\extF80_to_ui32(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [extF80_to_ui32.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_ui32.c&lang=ru#line-45)

  Источник: [softfloat.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-252) · [Адаптер LMX: number.lm2:14066](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14066) · [extF80_to_ui32.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_ui32.c&lang=ru#line-45)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_7be9f46360556049).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80_to_ui32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14011)

  **Форма вызова [`extF80_to_ui32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14011):**

  ```lm2
  number\float\softfloat\extF80_to_ui32_r_minMag(input_arg1 input_arg2)
  ```

  **Реализация C:** [extF80_to_ui32_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_ui32_r_minMag.c&lang=ru#line-44)

  Источник: [softfloat.h:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-256) · [Адаптер LMX: number.lm2:14004](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14004) · [extF80_to_ui32_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_ui32_r_minMag.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_9dcfba27417bd69a).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80_to_ui64`](../../docs/core_catalog/bindings/number.lm2#L14088)

  **Форма вызова [`extF80_to_ui64`](../../docs/core_catalog/bindings/number.lm2#L14088):**

  ```lm2
  number\float\softfloat\extF80_to_ui64(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [extF80_to_ui64.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_ui64.c&lang=ru#line-45)

  Источник: [softfloat.h:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-253) · [Адаптер LMX: number.lm2:14079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14079) · [extF80_to_ui64.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_ui64.c&lang=ru#line-45)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_5c42ca9c97b4b34e).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80_to_ui64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14022)

  **Форма вызова [`extF80_to_ui64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14022):**

  ```lm2
  number\float\softfloat\extF80_to_ui64_r_minMag(input_arg1 input_arg2)
  ```

  **Реализация C:** [extF80_to_ui64_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_ui64_r_minMag.c&lang=ru#line-44)

  Источник: [softfloat.h:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-257) · [Адаптер LMX: number.lm2:14015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14015) · [extF80_to_ui64_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_ui64_r_minMag.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_444b15c67f4f881e).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

<a id="family-f128"></a>
### Формат binary128

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1` | Исходное число; в формах с `M` передаётся адрес 80-/128-битного представления. |
| `arg2`, `arg3` | Для `to_i*`, `to_ui*` и `roundToInt`: `arg2` — режим округления, `arg3` — `exact` (отмечать потерю точности). У `_r_minMag` режим фиксирован, `exact` передаётся как `arg2`. |
| `arg2`, `arg4` | Для `to_extF80M`/`to_f128M` `arg2` — выходное представление; у `M_roundToInt` результат записывается через `arg4`. |

- [`number\float\f128M_roundToInt`](../../docs/core_catalog/bindings/number.lm2#L15009)

  **Форма вызова [`f128M_roundToInt`](../../docs/core_catalog/bindings/number.lm2#L15009):**

  ```lm2
  number\float\softfloat\f128M_roundToInt(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C — варианты исходников:** [f128M_roundToInt.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_roundToInt.c&lang=ru#line-47) · [f128M_roundToInt.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_roundToInt.c&lang=ru#line-62)

  Источник: [softfloat.h:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-352) · [Адаптер LMX: number.lm2:14999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14999) · [f128M_roundToInt.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_roundToInt.c&lang=ru#line-47)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_cf3c9892d0592494).

  **По теме:** [DevDocs: Числовые преобразования в C: по теме](https://devdocs.io/c/language/conversion) · [Википедия: Округление](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D1%80%D1%83%D0%B3%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128M_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L14930)

  **Форма вызова [`f128M_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L14930):**

  ```lm2
  number\float\softfloat\f128M_to_extF80M(input_arg1 input_arg2)
  ```

  **Реализация C — варианты исходников:** [f128M_to_extF80M.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_extF80M.c&lang=ru#line-46) · [f128M_to_extF80M.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_extF80M.c&lang=ru#line-55)

  Источник: [softfloat.h:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-351) · [Адаптер LMX: number.lm2:14924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14924) · [f128M_to_extF80M.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_extF80M.c&lang=ru#line-46)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_e4dce6287b99599c).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128M_to_f16`](../../docs/core_catalog/bindings/number.lm2#L15182)

  **Форма вызова [`f128M_to_f16`](../../docs/core_catalog/bindings/number.lm2#L15182):**

  ```lm2
  number\float\softfloat\f128M_to_f16(input_arg1)
  ```

  **Реализация C — варианты исходников:** [f128M_to_f16.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_f16.c&lang=ru#line-46) · [f128M_to_f16.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_f16.c&lang=ru#line-55)

  Источник: [softfloat.h:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-348) · [Адаптер LMX: number.lm2:15177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-15177) · [f128M_to_f16.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_f16.c&lang=ru#line-46)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_fe112ec86e2f1854).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128M_to_f32`](../../docs/core_catalog/bindings/number.lm2#L15191)

  **Форма вызова [`f128M_to_f32`](../../docs/core_catalog/bindings/number.lm2#L15191):**

  ```lm2
  number\float\softfloat\f128M_to_f32(input_arg1)
  ```

  **Реализация C — варианты исходников:** [f128M_to_f32.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_f32.c&lang=ru#line-46) · [f128M_to_f32.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_f32.c&lang=ru#line-55)

  Источник: [softfloat.h:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-349) · [Адаптер LMX: number.lm2:15186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-15186) · [f128M_to_f32.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_f32.c&lang=ru#line-46)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_63eb14305637199b).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128M_to_f64`](../../docs/core_catalog/bindings/number.lm2#L15200)

  **Форма вызова [`f128M_to_f64`](../../docs/core_catalog/bindings/number.lm2#L15200):**

  ```lm2
  number\float\softfloat\f128M_to_f64(input_arg1)
  ```

  **Реализация C — варианты исходников:** [f128M_to_f64.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_f64.c&lang=ru#line-46) · [f128M_to_f64.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_f64.c&lang=ru#line-55)

  Источник: [softfloat.h:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-350) · [Адаптер LMX: number.lm2:15195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-15195) · [f128M_to_f64.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_f64.c&lang=ru#line-46)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_615a7a184f1fcd3c).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128M_to_i32`](../../docs/core_catalog/bindings/number.lm2#L14955)

  **Форма вызова [`f128M_to_i32`](../../docs/core_catalog/bindings/number.lm2#L14955):**

  ```lm2
  number\float\softfloat\f128M_to_i32(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C — варианты исходников:** [f128M_to_i32.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_i32.c&lang=ru#line-47) · [f128M_to_i32.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_i32.c&lang=ru#line-57)

  Источник: [softfloat.h:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-342) · [Адаптер LMX: number.lm2:14946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14946) · [f128M_to_i32.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_i32.c&lang=ru#line-47)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_b40a4221f0c1f748).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128M_to_i32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14830)

  **Форма вызова [`f128M_to_i32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14830):**

  ```lm2
  number\float\softfloat\f128M_to_i32_r_minMag(input_arg1 input_arg2)
  ```

  **Реализация C — варианты исходников:** [f128M_to_i32_r_minMag.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_i32_r_minMag.c&lang=ru#line-46) · [f128M_to_i32_r_minMag.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_i32_r_minMag.c&lang=ru#line-55)

  Источник: [softfloat.h:346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-346) · [Адаптер LMX: number.lm2:14823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14823) · [f128M_to_i32_r_minMag.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_i32_r_minMag.c&lang=ru#line-46)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_56869a0fb2313354).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128M_to_i64`](../../docs/core_catalog/bindings/number.lm2#L14968)

  **Форма вызова [`f128M_to_i64`](../../docs/core_catalog/bindings/number.lm2#L14968):**

  ```lm2
  number\float\softfloat\f128M_to_i64(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C — варианты исходников:** [f128M_to_i64.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_i64.c&lang=ru#line-47) · [f128M_to_i64.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_i64.c&lang=ru#line-57)

  Источник: [softfloat.h:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-343) · [Адаптер LMX: number.lm2:14959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14959) · [f128M_to_i64.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_i64.c&lang=ru#line-47)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_ea172e43efc039f4).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128M_to_i64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14841)

  **Форма вызова [`f128M_to_i64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14841):**

  ```lm2
  number\float\softfloat\f128M_to_i64_r_minMag(input_arg1 input_arg2)
  ```

  **Реализация C — варианты исходников:** [f128M_to_i64_r_minMag.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_i64_r_minMag.c&lang=ru#line-46) · [f128M_to_i64_r_minMag.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_i64_r_minMag.c&lang=ru#line-55)

  Источник: [softfloat.h:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-347) · [Адаптер LMX: number.lm2:14834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14834) · [f128M_to_i64_r_minMag.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_i64_r_minMag.c&lang=ru#line-46)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_eeadbaa9f5e38b21).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128M_to_ui32`](../../docs/core_catalog/bindings/number.lm2#L14981)

  **Форма вызова [`f128M_to_ui32`](../../docs/core_catalog/bindings/number.lm2#L14981):**

  ```lm2
  number\float\softfloat\f128M_to_ui32(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C — варианты исходников:** [f128M_to_ui32.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_ui32.c&lang=ru#line-47) · [f128M_to_ui32.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_ui32.c&lang=ru#line-57)

  Источник: [softfloat.h:340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-340) · [Адаптер LMX: number.lm2:14972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14972) · [f128M_to_ui32.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_ui32.c&lang=ru#line-47)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_114faffd429aa6bd).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128M_to_ui32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14852)

  **Форма вызова [`f128M_to_ui32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14852):**

  ```lm2
  number\float\softfloat\f128M_to_ui32_r_minMag(input_arg1 input_arg2)
  ```

  **Реализация C — варианты исходников:** [f128M_to_ui32_r_minMag.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_ui32_r_minMag.c&lang=ru#line-46) · [f128M_to_ui32_r_minMag.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_ui32_r_minMag.c&lang=ru#line-55)

  Источник: [softfloat.h:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-344) · [Адаптер LMX: number.lm2:14845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14845) · [f128M_to_ui32_r_minMag.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_ui32_r_minMag.c&lang=ru#line-46)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_0de0a220ec2b84f8).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128M_to_ui64`](../../docs/core_catalog/bindings/number.lm2#L14994)

  **Форма вызова [`f128M_to_ui64`](../../docs/core_catalog/bindings/number.lm2#L14994):**

  ```lm2
  number\float\softfloat\f128M_to_ui64(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C — варианты исходников:** [f128M_to_ui64.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_ui64.c&lang=ru#line-47) · [f128M_to_ui64.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_ui64.c&lang=ru#line-57)

  Источник: [softfloat.h:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-341) · [Адаптер LMX: number.lm2:14985](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14985) · [f128M_to_ui64.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_ui64.c&lang=ru#line-47)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_9db65facb3c89e48).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128M_to_ui64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14863)

  **Форма вызова [`f128M_to_ui64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14863):**

  ```lm2
  number\float\softfloat\f128M_to_ui64_r_minMag(input_arg1 input_arg2)
  ```

  **Реализация C — варианты исходников:** [f128M_to_ui64_r_minMag.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_ui64_r_minMag.c&lang=ru#line-46) · [f128M_to_ui64_r_minMag.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_ui64_r_minMag.c&lang=ru#line-55)

  Источник: [softfloat.h:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-345) · [Адаптер LMX: number.lm2:14856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14856) · [f128M_to_ui64_r_minMag.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_ui64_r_minMag.c&lang=ru#line-46)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_9fda389957813416).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128_roundToInt`](../../docs/core_catalog/bindings/number.lm2#L14147)

  **Форма вызова [`f128_roundToInt`](../../docs/core_catalog/bindings/number.lm2#L14147):**

  ```lm2
  number\float\softfloat\f128_roundToInt(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [f128_roundToInt.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_roundToInt.c&lang=ru#line-45)

  Источник: [softfloat.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-324) · [Адаптер LMX: number.lm2:14138](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14138) · [f128_roundToInt.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_roundToInt.c&lang=ru#line-45)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_c4b78dec8c708a76).

  **По теме:** [DevDocs: Числовые преобразования в C: по теме](https://devdocs.io/c/language/conversion) · [Википедия: Округление](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D1%80%D1%83%D0%B3%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L13387)

  **Форма вызова [`f128_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L13387):**

  ```lm2
  number\float\softfloat\f128_to_extF80(input_arg1)
  ```

  **Реализация C:** [f128_to_extF80.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_extF80.c&lang=ru#line-44)

  Источник: [softfloat.h:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-323) · [Адаптер LMX: number.lm2:13382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13382) · [f128_to_extF80.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_extF80.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_75099c018224a30c).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128_to_f16`](../../docs/core_catalog/bindings/number.lm2#L13396)

  **Форма вызова [`f128_to_f16`](../../docs/core_catalog/bindings/number.lm2#L13396):**

  ```lm2
  number\float\softfloat\f128_to_f16(input_arg1)
  ```

  <a id="worked-capi_1cba2a4a0bb6c817"></a>
  **Пример на LMX · `f128_to_f16`**

  Соберём входные данные для `f128_to_f16` в одном описании метода.

  ```lm2
  ReadF128ToF16:
      number\float\softfloat\float128_t: inputFloat128T1
      return: number\float\softfloat\float16_t
      run:
          return: number\float\softfloat\f128_to_f16(inputFloat128T1)
  ```

  При вызове `run` получим значение типа `float16_t`. Его можно передать следующему методу с таким же типом входа.

  **Реализация C:** [f128_to_f16.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_f16.c&lang=ru#line-44)

  Источник: [softfloat.h:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-320) · [Адаптер LMX: number.lm2:13391](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13391) · [f128_to_f16.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_f16.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_1cba2a4a0bb6c817).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128_to_f32`](../../docs/core_catalog/bindings/number.lm2#L13405)

  **Форма вызова [`f128_to_f32`](../../docs/core_catalog/bindings/number.lm2#L13405):**

  ```lm2
  number\float\softfloat\f128_to_f32(input_arg1)
  ```

  **Реализация C:** [f128_to_f32.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_f32.c&lang=ru#line-44)

  Источник: [softfloat.h:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-321) · [Адаптер LMX: number.lm2:13400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13400) · [f128_to_f32.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_f32.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_538a348f4e11022f).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128_to_f64`](../../docs/core_catalog/bindings/number.lm2#L13414)

  **Форма вызова [`f128_to_f64`](../../docs/core_catalog/bindings/number.lm2#L13414):**

  ```lm2
  number\float\softfloat\f128_to_f64(input_arg1)
  ```

  **Реализация C:** [f128_to_f64.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_f64.c&lang=ru#line-44)

  Источник: [softfloat.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-322) · [Адаптер LMX: number.lm2:13409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13409) · [f128_to_f64.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_f64.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_1bca971257a2f4c7).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128_to_i32`](../../docs/core_catalog/bindings/number.lm2#L14160)

  **Форма вызова [`f128_to_i32`](../../docs/core_catalog/bindings/number.lm2#L14160):**

  ```lm2
  number\float\softfloat\f128_to_i32(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [f128_to_i32.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_i32.c&lang=ru#line-44)

  Источник: [softfloat.h:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-314) · [Адаптер LMX: number.lm2:14151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14151) · [f128_to_i32.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_i32.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_c26d786613038bba).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128_to_i32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14100)

  **Форма вызова [`f128_to_i32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14100):**

  ```lm2
  number\float\softfloat\f128_to_i32_r_minMag(input_arg1 input_arg2)
  ```

  **Реализация C:** [f128_to_i32_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_i32_r_minMag.c&lang=ru#line-44)

  Источник: [softfloat.h:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-318) · [Адаптер LMX: number.lm2:14093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14093) · [f128_to_i32_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_i32_r_minMag.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_82c6dfae1e837a3b).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128_to_i64`](../../docs/core_catalog/bindings/number.lm2#L14173)

  **Форма вызова [`f128_to_i64`](../../docs/core_catalog/bindings/number.lm2#L14173):**

  ```lm2
  number\float\softfloat\f128_to_i64(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [f128_to_i64.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_i64.c&lang=ru#line-44)

  Источник: [softfloat.h:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-315) · [Адаптер LMX: number.lm2:14164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14164) · [f128_to_i64.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_i64.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_c51bbf6ac76cfb0d).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128_to_i64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14111)

  **Форма вызова [`f128_to_i64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14111):**

  ```lm2
  number\float\softfloat\f128_to_i64_r_minMag(input_arg1 input_arg2)
  ```

  **Реализация C:** [f128_to_i64_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_i64_r_minMag.c&lang=ru#line-44)

  Источник: [softfloat.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-319) · [Адаптер LMX: number.lm2:14104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14104) · [f128_to_i64_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_i64_r_minMag.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_03015f5808cacba7).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128_to_ui32`](../../docs/core_catalog/bindings/number.lm2#L14186)

  **Форма вызова [`f128_to_ui32`](../../docs/core_catalog/bindings/number.lm2#L14186):**

  ```lm2
  number\float\softfloat\f128_to_ui32(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [f128_to_ui32.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_ui32.c&lang=ru#line-45)

  Источник: [softfloat.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-312) · [Адаптер LMX: number.lm2:14177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14177) · [f128_to_ui32.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_ui32.c&lang=ru#line-45)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_be678feda884549a).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128_to_ui32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14122)

  **Форма вызова [`f128_to_ui32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14122):**

  ```lm2
  number\float\softfloat\f128_to_ui32_r_minMag(input_arg1 input_arg2)
  ```

  **Реализация C:** [f128_to_ui32_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_ui32_r_minMag.c&lang=ru#line-44)

  Источник: [softfloat.h:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-316) · [Адаптер LMX: number.lm2:14115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14115) · [f128_to_ui32_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_ui32_r_minMag.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_ff7fd6ecdfdfdff5).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128_to_ui64`](../../docs/core_catalog/bindings/number.lm2#L14199)

  **Форма вызова [`f128_to_ui64`](../../docs/core_catalog/bindings/number.lm2#L14199):**

  ```lm2
  number\float\softfloat\f128_to_ui64(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [f128_to_ui64.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_ui64.c&lang=ru#line-45)

  Источник: [softfloat.h:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-313) · [Адаптер LMX: number.lm2:14190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14190) · [f128_to_ui64.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_ui64.c&lang=ru#line-45)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_eeeabac9cea86602).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128_to_ui64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14133)

  **Форма вызова [`f128_to_ui64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14133):**

  ```lm2
  number\float\softfloat\f128_to_ui64_r_minMag(input_arg1 input_arg2)
  ```

  **Реализация C:** [f128_to_ui64_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_ui64_r_minMag.c&lang=ru#line-44)

  Источник: [softfloat.h:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-317) · [Адаптер LMX: number.lm2:14126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14126) · [f128_to_ui64_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_ui64_r_minMag.c&lang=ru#line-44)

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

- [`number\float\f16_roundToInt`](../../docs/core_catalog/bindings/number.lm2#L14280)

  **Форма вызова [`f16_roundToInt`](../../docs/core_catalog/bindings/number.lm2#L14280):**

  ```lm2
  number\float\softfloat\f16_roundToInt(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [f16_roundToInt.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_roundToInt.c&lang=ru#line-44)

  Источник: [softfloat.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-156) · [Адаптер LMX: number.lm2:14271](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14271) · [f16_roundToInt.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_roundToInt.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_febe3b1bfaf41f4f).

  **По теме:** [DevDocs: Числовые преобразования в C: по теме](https://devdocs.io/c/language/conversion) · [Википедия: Округление](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D1%80%D1%83%D0%B3%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f16_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L13541)

  **Форма вызова [`f16_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L13541):**

  ```lm2
  number\float\softfloat\f16_to_extF80(input_arg1)
  ```

  **Реализация C:** [f16_to_extF80.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_extF80.c&lang=ru#line-44)

  Источник: [softfloat.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-151) · [Адаптер LMX: number.lm2:13536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13536) · [f16_to_extF80.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_extF80.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_dfc4ff11c45061d1).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f16_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L14255)

  **Форма вызова [`f16_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L14255):**

  ```lm2
  number\float\softfloat\f16_to_extF80M(input_arg1 input_arg2)
  ```

  **Реализация C — варианты исходников:** [f16_to_extF80M.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_extF80M.c&lang=ru#line-46) · [f16_to_extF80M.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_extF80M.c&lang=ru#line-55)

  Источник: [softfloat.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-154) · [Адаптер LMX: number.lm2:14249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14249) · [f16_to_extF80M.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_extF80M.c&lang=ru#line-46)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_6f7e94b216025de0).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f16_to_f128`](../../docs/core_catalog/bindings/number.lm2#L13550)

  **Форма вызова [`f16_to_f128`](../../docs/core_catalog/bindings/number.lm2#L13550):**

  ```lm2
  number\float\softfloat\f16_to_f128(input_arg1)
  ```

  **Реализация C:** [f16_to_f128.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_f128.c&lang=ru#line-44)

  Источник: [softfloat.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-152) · [Адаптер LMX: number.lm2:13545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13545) · [f16_to_f128.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_f128.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_3aed9e2361e75396).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f16_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L14266)

  **Форма вызова [`f16_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L14266):**

  ```lm2
  number\float\softfloat\f16_to_f128M(input_arg1 input_arg2)
  ```

  **Реализация C — варианты исходников:** [f16_to_f128M.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_f128M.c&lang=ru#line-46) · [f16_to_f128M.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_f128M.c&lang=ru#line-55)

  Источник: [softfloat.h:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-155) · [Адаптер LMX: number.lm2:14260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14260) · [f16_to_f128M.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_f128M.c&lang=ru#line-46)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_addf765250d37a86).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f16_to_f32`](../../docs/core_catalog/bindings/number.lm2#L13559)

  **Форма вызова [`f16_to_f32`](../../docs/core_catalog/bindings/number.lm2#L13559):**

  ```lm2
  number\float\softfloat\f16_to_f32(input_arg1)
  ```

  **Реализация C:** [f16_to_f32.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_f32.c&lang=ru#line-44)

  Источник: [softfloat.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-148) · [Адаптер LMX: number.lm2:13554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13554) · [f16_to_f32.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_f32.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_37a8588cd062157d).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f16_to_f64`](../../docs/core_catalog/bindings/number.lm2#L13568)

  **Форма вызова [`f16_to_f64`](../../docs/core_catalog/bindings/number.lm2#L13568):**

  ```lm2
  number\float\softfloat\f16_to_f64(input_arg1)
  ```

  **Реализация C:** [f16_to_f64.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_f64.c&lang=ru#line-44)

  Источник: [softfloat.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-149) · [Адаптер LMX: number.lm2:13563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13563) · [f16_to_f64.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_f64.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_5cf6d280930e7ffd).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f16_to_i32`](../../docs/core_catalog/bindings/number.lm2#L14293)

  **Форма вызова [`f16_to_i32`](../../docs/core_catalog/bindings/number.lm2#L14293):**

  ```lm2
  number\float\softfloat\f16_to_i32(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [f16_to_i32.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_i32.c&lang=ru#line-44)

  Источник: [softfloat.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-142) · [Адаптер LMX: number.lm2:14284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14284) · [f16_to_i32.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_i32.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_e47e41f55af57379).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f16_to_i32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14211)

  **Форма вызова [`f16_to_i32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14211):**

  ```lm2
  number\float\softfloat\f16_to_i32_r_minMag(input_arg1 input_arg2)
  ```

  **Реализация C:** [f16_to_i32_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_i32_r_minMag.c&lang=ru#line-44)

  Источник: [softfloat.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-146) · [Адаптер LMX: number.lm2:14204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14204) · [f16_to_i32_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_i32_r_minMag.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_aafbfef62f72b831).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f16_to_i64`](../../docs/core_catalog/bindings/number.lm2#L14306)

  **Форма вызова [`f16_to_i64`](../../docs/core_catalog/bindings/number.lm2#L14306):**

  ```lm2
  number\float\softfloat\f16_to_i64(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [f16_to_i64.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_i64.c&lang=ru#line-44)

  Источник: [softfloat.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-143) · [Адаптер LMX: number.lm2:14297](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14297) · [f16_to_i64.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_i64.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_652e1bb744d6692f).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f16_to_i64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14222)

  **Форма вызова [`f16_to_i64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14222):**

  ```lm2
  number\float\softfloat\f16_to_i64_r_minMag(input_arg1 input_arg2)
  ```

  **Реализация C:** [f16_to_i64_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_i64_r_minMag.c&lang=ru#line-44)

  Источник: [softfloat.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-147) · [Адаптер LMX: number.lm2:14215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14215) · [f16_to_i64_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_i64_r_minMag.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_eec5038a3ae861d2).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f16_to_ui32`](../../docs/core_catalog/bindings/number.lm2#L14319)

  **Форма вызова [`f16_to_ui32`](../../docs/core_catalog/bindings/number.lm2#L14319):**

  ```lm2
  number\float\softfloat\f16_to_ui32(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [f16_to_ui32.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_ui32.c&lang=ru#line-44)

  Источник: [softfloat.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-140) · [Адаптер LMX: number.lm2:14310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14310) · [f16_to_ui32.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_ui32.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_1a798365d89d4c60).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f16_to_ui32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14233)

  **Форма вызова [`f16_to_ui32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14233):**

  ```lm2
  number\float\softfloat\f16_to_ui32_r_minMag(input_arg1 input_arg2)
  ```

  **Реализация C:** [f16_to_ui32_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_ui32_r_minMag.c&lang=ru#line-44)

  Источник: [softfloat.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-144) · [Адаптер LMX: number.lm2:14226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14226) · [f16_to_ui32_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_ui32_r_minMag.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_18fc02fb3415981c).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f16_to_ui64`](../../docs/core_catalog/bindings/number.lm2#L14332)

  **Форма вызова [`f16_to_ui64`](../../docs/core_catalog/bindings/number.lm2#L14332):**

  ```lm2
  number\float\softfloat\f16_to_ui64(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [f16_to_ui64.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_ui64.c&lang=ru#line-44)

  Источник: [softfloat.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-141) · [Адаптер LMX: number.lm2:14323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14323) · [f16_to_ui64.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_ui64.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_056677fc1f126126).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f16_to_ui64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14244)

  **Форма вызова [`f16_to_ui64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14244):**

  ```lm2
  number\float\softfloat\f16_to_ui64_r_minMag(input_arg1 input_arg2)
  ```

  **Реализация C:** [f16_to_ui64_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_ui64_r_minMag.c&lang=ru#line-44)

  Источник: [softfloat.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-145) · [Адаптер LMX: number.lm2:14237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14237) · [f16_to_ui64_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_ui64_r_minMag.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_7a84325ff4a13c28).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\fp16_alt_from_fp32_value`](../../docs/core_catalog/bindings/number.lm2#L13039)

  Преобразуйте битовое число с плавающей запятой 32 в format single precision IEEE в битовое число с плавающей запятой 16 в альтернативном format половинной точности ARM в битовом представлении.

  **Форма вызова [`fp16_alt_from_fp32_value`](../../docs/core_catalog/bindings/number.lm2#L13039):**

  ```lm2
  number\float\fp16\fp16_alt_from_fp32_value(input_f)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Реализация основана на операциях с плавающей запятой, подобных IEEE (без предположений о режиме округления и без операций с денормализованными числами), и битовых преобразованиях между integer переменными и переменными с плавающей запятой.

  </details>

  **Реализация в заголовке:** [fp16.h:494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=ru#line-494) · [Адаптер LMX: number.lm2:13032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13032)

  Источник: [fp16.h:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=ru#line-487) · [Адаптер LMX: number.lm2:13032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13032) · [fp16.h:494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=ru#line-494) · [Адаптер LMX: number.lm2:13032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13032)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_fp16.ru.md#method-capi_787b339a01eaeb12).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Число половинной точности](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D0%BF%D0%BE%D0%BB%D0%BE%D0%B2%D0%B8%D0%BD%D0%BD%D0%BE%D0%B9_%D1%82%D0%BE%D1%87%D0%BD%D0%BE%D1%81%D1%82%D0%B8) · [Исходник C: fp16.h:494 (fp16: fp16_alt_from_fp32_value)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=ru#line-494) · [Адаптер LMX: number.lm2:13032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13032)

- [`number\float\fp16_alt_to_fp32_bits`](../../docs/core_catalog/bindings/number.lm2#L13105)

  Преобразование битового числа с плавающей запятой 16 в альтернативном format половинной точности ARM в битовом представлении в битное число с плавающей запятой 32 в format single precision IEEE в битовом представлении.

  **Форма вызова [`fp16_alt_to_fp32_bits`](../../docs/core_catalog/bindings/number.lm2#L13105):**

  ```lm2
  number\float\fp16\fp16_alt_to_fp32_bits(input_h)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: реализация не использует никаких операций с плавающей запятой.

  </details>

  **Реализация в заголовке:** [fp16.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=ru#line-319) · [Адаптер LMX: number.lm2:13098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13098)

  Источник: [fp16.h:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=ru#line-313) · [Адаптер LMX: number.lm2:13098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13098) · [fp16.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=ru#line-319) · [Адаптер LMX: number.lm2:13098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13098)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_fp16.ru.md#method-capi_e9c66d559c0d3541).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Число половинной точности](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D0%BF%D0%BE%D0%BB%D0%BE%D0%B2%D0%B8%D0%BD%D0%BD%D0%BE%D0%B9_%D1%82%D0%BE%D1%87%D0%BD%D0%BE%D1%81%D1%82%D0%B8) · [Исходник C: fp16.h:319 (fp16: fp16_alt_to_fp32_bits)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=ru#line-319) · [Адаптер LMX: number.lm2:13098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13098)

- [`number\float\fp16_alt_to_fp32_value`](../../docs/core_catalog/bindings/number.lm2#L13087)

  Преобразуйте битовое число с плавающей запятой 16 в альтернативном format половинной точности ARM в битовом представлении в битовое число с плавающей запятой 32 в format single precision IEEE.

  **Форма вызова [`fp16_alt_to_fp32_value`](../../docs/core_catalog/bindings/number.lm2#L13087):**

  ```lm2
  number\float\fp16\fp16_alt_to_fp32_value(input_h)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Реализация основана на операциях с плавающей запятой, подобных IEEE (без предположений о режиме округления и без операций с денормализованными числами), и битовых преобразованиях между integer переменными и переменными с плавающей запятой.

  </details>

  **Реализация в заголовке:** [fp16.h:392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=ru#line-392) · [Адаптер LMX: number.lm2:13080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13080)

  Источник: [fp16.h:385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=ru#line-385) · [Адаптер LMX: number.lm2:13080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13080) · [fp16.h:392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=ru#line-392) · [Адаптер LMX: number.lm2:13080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13080)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_fp16.ru.md#method-capi_d4fe9dfd00889900).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Число половинной точности](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D0%BF%D0%BE%D0%BB%D0%BE%D0%B2%D0%B8%D0%BD%D0%BD%D0%BE%D0%B9_%D1%82%D0%BE%D1%87%D0%BD%D0%BE%D1%81%D1%82%D0%B8) · [Исходник C: fp16.h:392 (fp16: fp16_alt_to_fp32_value)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=ru#line-392) · [Адаптер LMX: number.lm2:13080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13080)

- [`number\float\fp16_ieee_from_fp32_value`](../../docs/core_catalog/bindings/number.lm2#L13046)

  Преобразование битового числа с плавающей запятой 32 в format single precision IEEE в битовое число с плавающей запятой 16 в format половинной точности IEEE в битовом представлении.

  **Форма вызова [`fp16_ieee_from_fp32_value`](../../docs/core_catalog/bindings/number.lm2#L13046):**

  ```lm2
  number\float\fp16\fp16_ieee_from_fp32_value(input_f)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Реализация основана на операциях с плавающей запятой, подобных IEEE (без предположений о режиме округления и без операций с денормализованными числами), и битовых преобразованиях между integer переменными и переменными с плавающей запятой.

  </details>

  **Реализация в заголовке:** [fp16.h:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=ru#line-256) · [Адаптер LMX: number.lm2:13032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13032)

  Источник: [fp16.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=ru#line-249) · [Адаптер LMX: number.lm2:13032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13032) · [fp16.h:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=ru#line-256) · [Адаптер LMX: number.lm2:13032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13032)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_fp16.ru.md#method-capi_e913ebfed223b8ee).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Число половинной точности](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D0%BF%D0%BE%D0%BB%D0%BE%D0%B2%D0%B8%D0%BD%D0%BD%D0%BE%D0%B9_%D1%82%D0%BE%D1%87%D0%BD%D0%BE%D1%81%D1%82%D0%B8) · [Исходник C: fp16.h:256 (fp16: fp16_ieee_from_fp32_value)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=ru#line-256) · [Адаптер LMX: number.lm2:13032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13032)

  <a id="scenario-more_science_half_precision_storage"></a>
  **Хранение отсчёта в половинной точности**

  Упакуем отсчёт 1.5 в 16-битный формат IEEE 754 binary16 и восстановим его в float. Это значение представимо точно в обоих форматах.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/number.lm2"

  HalfPrecisionStorage:
      return: int
      run:
          uint16_t: stored := number\float\fp16_ieee_from_fp32_value(1.5)
          float: restored := number\float\fp16_ieee_to_fp32_value(stored)
          Standard\assert(stored = 0x3E00)
          Standard\assert(restored = 1.5)
          Standard\puts("binary16 = 0x3E00; restored = 1.5")
          return: 0
  ```

  Код binary16 равен 0x3E00, восстановленный отсчёт — 1.5. Проверки показывают и представление в памяти, и отсутствие потери для выбранного входа.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_half_precision_storage.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_half_precision_storage.lm3&lang=ru&ref=main#line-1)

- [`number\float\fp16_ieee_to_fp32_bits`](../../docs/core_catalog/bindings/number.lm2#L13112)

  Преобразуйте битовое число с плавающей запятой 16 в format половинной точности IEEE в битовом представлении в битовое число с плавающей запятой 32 в format single precision IEEE в битовом представлении.

  **Форма вызова [`fp16_ieee_to_fp32_bits`](../../docs/core_catalog/bindings/number.lm2#L13112):**

  ```lm2
  number\float\fp16\fp16_ieee_to_fp32_bits(input_h)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: реализация не использует никаких операций с плавающей запятой.

  </details>

  **Реализация в заголовке:** [fp16.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=ru#line-33) · [Адаптер LMX: number.lm2:13098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13098)

  Источник: [fp16.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=ru#line-27) · [Адаптер LMX: number.lm2:13098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13098) · [fp16.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=ru#line-33) · [Адаптер LMX: number.lm2:13098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13098)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_fp16.ru.md#method-capi_28c5f578890d1dbf).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Число половинной точности](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D0%BF%D0%BE%D0%BB%D0%BE%D0%B2%D0%B8%D0%BD%D0%BD%D0%BE%D0%B9_%D1%82%D0%BE%D1%87%D0%BD%D0%BE%D1%81%D1%82%D0%B8) · [Исходник C: fp16.h:33 (fp16: fp16_ieee_to_fp32_bits)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=ru#line-33) · [Адаптер LMX: number.lm2:13098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13098)

- [`number\float\fp16_ieee_to_fp32_value`](../../docs/core_catalog/bindings/number.lm2#L13094)

  Преобразуйте битовое число с плавающей запятой 16 в format половинной точности IEEE в битовом представлении в число с плавающей запятой 32 в format single precision IEEE.

  **Форма вызова [`fp16_ieee_to_fp32_value`](../../docs/core_catalog/bindings/number.lm2#L13094):**

  ```lm2
  number\float\fp16\fp16_ieee_to_fp32_value(input_h)
  ```

  <a id="worked-capi_489e42148ed8b5b6"></a>
  **Пример на LMX · `fp16_ieee_to_fp32_value`**

  Значение пикселя хранится в 16-битном формате IEEE 754. Прочитаем его как обычное число float.

  ```lm2
  uint16_t: bits := 0x3800
  float: intensity := number\float\fp16\fp16_ieee_to_fp32_value(bits)
  ```

  Код 0x3800 обозначает 0,5. Это половина единичной интенсивности.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Реализация основана на операциях с плавающей запятой, подобных IEEE (без предположений о режиме округления и без операций с денормализованными числами), и битовых преобразованиях между integer переменными и переменными с плавающей запятой.

  </details>

  **Реализация в заголовке:** [fp16.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=ru#line-115) · [Адаптер LMX: number.lm2:13080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13080)

  Источник: [fp16.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=ru#line-108) · [Адаптер LMX: number.lm2:13080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13080) · [fp16.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=ru#line-115) · [Адаптер LMX: number.lm2:13080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13080)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_fp16.ru.md#method-capi_489e42148ed8b5b6).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Число половинной точности](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D0%BF%D0%BE%D0%BB%D0%BE%D0%B2%D0%B8%D0%BD%D0%BD%D0%BE%D0%B9_%D1%82%D0%BE%D1%87%D0%BD%D0%BE%D1%81%D1%82%D0%B8) · [Исходник C: fp16.h:115 (fp16: fp16_ieee_to_fp32_value)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=ru#line-115) · [Адаптер LMX: number.lm2:13080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13080)

- [`number\float\lmx_fp16_alt_from_float`](../../docs/core_catalog/bindings/number.lm2#L13055)

  **Форма вызова [`lmx_fp16_alt_from_float`](../../docs/core_catalog/bindings/number.lm2#L13055):**

  ```lm2
  number\float\fp16\lmx_fp16_alt_from_float(input_value)
  ```

  **Реализация C:** [lmx_fp16.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnumeric_extra%2Fsrc%2Flmx_fp16.c&lang=ru#line-6)

  Источник: [lmx_fp16.h:8](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnumeric_extra%2Finclude%2Flmx_fp16.h&lang=ru#line-8) · [Адаптер LMX: number.lm2:13050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13050)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_fp16.ru.md#method-capi_116ba00baa7b24a7).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Число половинной точности](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D0%BF%D0%BE%D0%BB%D0%BE%D0%B2%D0%B8%D0%BD%D0%BD%D0%BE%D0%B9_%D1%82%D0%BE%D1%87%D0%BD%D0%BE%D1%81%D1%82%D0%B8) · [Репозиторий: fp16](https://github.com/Maratyszcza/FP16)

- [`number\float\lmx_fp16_alt_to_float`](../../docs/core_catalog/bindings/number.lm2#L13070)

  **Форма вызова [`lmx_fp16_alt_to_float`](../../docs/core_catalog/bindings/number.lm2#L13070):**

  ```lm2
  number\float\fp16\lmx_fp16_alt_to_float(input_encoded)
  ```

  **Реализация C:** [lmx_fp16.c:5](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnumeric_extra%2Fsrc%2Flmx_fp16.c&lang=ru#line-5)

  Источник: [lmx_fp16.h:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnumeric_extra%2Finclude%2Flmx_fp16.h&lang=ru#line-7) · [Адаптер LMX: number.lm2:13065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13065)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_fp16.ru.md#method-capi_21e753e6992e30af).

  **По теме:** [DevDocs: Числовые преобразования в C: по теме](https://devdocs.io/c/language/conversion) · [Википедия: Число половинной точности](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D0%BF%D0%BE%D0%BB%D0%BE%D0%B2%D0%B8%D0%BD%D0%BD%D0%BE%D0%B9_%D1%82%D0%BE%D1%87%D0%BD%D0%BE%D1%81%D1%82%D0%B8) · [Репозиторий: fp16](https://github.com/Maratyszcza/FP16)

- [`number\float\lmx_fp16_ieee_from_float`](../../docs/core_catalog/bindings/number.lm2#L13060)

  **Форма вызова [`lmx_fp16_ieee_from_float`](../../docs/core_catalog/bindings/number.lm2#L13060):**

  ```lm2
  number\float\fp16\lmx_fp16_ieee_from_float(input_value)
  ```

  **Реализация C:** [lmx_fp16.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnumeric_extra%2Fsrc%2Flmx_fp16.c&lang=ru#line-4)

  Источник: [lmx_fp16.h:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnumeric_extra%2Finclude%2Flmx_fp16.h&lang=ru#line-6) · [Адаптер LMX: number.lm2:13050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13050)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_fp16.ru.md#method-capi_13a34a69631f0371).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Число половинной точности](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D0%BF%D0%BE%D0%BB%D0%BE%D0%B2%D0%B8%D0%BD%D0%BD%D0%BE%D0%B9_%D1%82%D0%BE%D1%87%D0%BD%D0%BE%D1%81%D1%82%D0%B8) · [Репозиторий: fp16](https://github.com/Maratyszcza/FP16)

- [`number\float\lmx_fp16_ieee_to_float`](../../docs/core_catalog/bindings/number.lm2#L13076)

  Явные скалярные записи C только для заголовка FP16; родная половина ABI не нужна.

  **Форма вызова [`lmx_fp16_ieee_to_float`](../../docs/core_catalog/bindings/number.lm2#L13076):**

  ```lm2
  number\float\fp16\lmx_fp16_ieee_to_float(input_encoded)
  ```

  **Реализация C:** [lmx_fp16.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnumeric_extra%2Fsrc%2Flmx_fp16.c&lang=ru#line-3)

  Источник: [lmx_fp16.h:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnumeric_extra%2Finclude%2Flmx_fp16.h&lang=ru#line-4) · [Адаптер LMX: number.lm2:13065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13065) · [lmx_fp16.h:5](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnumeric_extra%2Finclude%2Flmx_fp16.h&lang=ru#line-5) · [Адаптер LMX: number.lm2:13065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13065)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_fp16.ru.md#method-capi_e39a35e284e54833).

  **По теме:** [DevDocs: Числовые преобразования в C: по теме](https://devdocs.io/c/language/conversion) · [Википедия: Число половинной точности](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D0%BF%D0%BE%D0%BB%D0%BE%D0%B2%D0%B8%D0%BD%D0%BD%D0%BE%D0%B9_%D1%82%D0%BE%D1%87%D0%BD%D0%BE%D1%81%D1%82%D0%B8) · [Репозиторий: fp16](https://github.com/Maratyszcza/FP16)

<a id="example-capi_e39a35e284e54833"></a>
#### Пример на LMX · `lmx_fp16_ieee_to_float`

В файле число записано в 16-битном формате IEEE binary16. Прочитаем битовую комбинацию `0x3E00` и преобразуем в `float`.

```lm2
DecodeHalf:
    return: float
    run:
        uint16_t: bits := 0x3E00
        return: number\float\fp16\lmx_fp16_ieee_to_float(bits)
```

Получим 1,5. Вход хранит двоичную запись числа, поэтому обычное преобразование целого в вещественное дало бы другой результат.

[`lmx_fp16_ieee_to_float`](../../docs/core_catalog/bindings/help/numeric_extra_fp16.ru.md#method-capi_e39a35e284e54833) · [Исходные данные](../../docs/core_catalog/bindings/numeric_extra_fp16.help.lm2#L47) · [Проверка вызова](../../docs/core_catalog/bindings/numeric_extra_fp16.help.lm2#L60)

**Практические примеры**

- [Хранение отсчёта в половинной точности](../../docs/core_catalog/bindings/help/numeric_extra_fp16.ru.md#scenario-more_science_half_precision_storage)

<a id="family-f32"></a>
### Формат binary32

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1` | Исходное число; в формах с `M` передаётся адрес 80-/128-битного представления. |
| `arg2`, `arg3` | Для `to_i*`, `to_ui*` и `roundToInt`: `arg2` — режим округления, `arg3` — `exact` (отмечать потерю точности). У `_r_minMag` режим фиксирован, `exact` передаётся как `arg2`. |
| `arg2` | Для `to_extF80M`/`to_f128M` `arg2` — выходное представление; у `M_roundToInt` результат записывается через `arg4`. |

- [`number\float\f32_roundToInt`](../../docs/core_catalog/bindings/number.lm2#L14413)

  **Форма вызова [`f32_roundToInt`](../../docs/core_catalog/bindings/number.lm2#L14413):**

  ```lm2
  number\float\softfloat\f32_roundToInt(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [f32_roundToInt.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_roundToInt.c&lang=ru#line-44)

  Источник: [softfloat.h:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-191) · [Адаптер LMX: number.lm2:14404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14404) · [f32_roundToInt.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_roundToInt.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_4994121b4e3246b2).

  **По теме:** [DevDocs: Числовые преобразования в C: по теме](https://devdocs.io/c/language/conversion) · [Википедия: Округление](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D1%80%D1%83%D0%B3%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f32_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L13695)

  **Форма вызова [`f32_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L13695):**

  ```lm2
  number\float\softfloat\f32_to_extF80(input_arg1)
  ```

  **Реализация C:** [f32_to_extF80.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_extF80.c&lang=ru#line-44)

  Источник: [softfloat.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-186) · [Адаптер LMX: number.lm2:13690](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13690) · [f32_to_extF80.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_extF80.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_849c49e7bb0fc719).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f32_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L14388)

  **Форма вызова [`f32_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L14388):**

  ```lm2
  number\float\softfloat\f32_to_extF80M(input_arg1 input_arg2)
  ```

  **Реализация C — варианты исходников:** [f32_to_extF80M.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_extF80M.c&lang=ru#line-46) · [f32_to_extF80M.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_extF80M.c&lang=ru#line-55)

  Источник: [softfloat.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-189) · [Адаптер LMX: number.lm2:14382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14382) · [f32_to_extF80M.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_extF80M.c&lang=ru#line-46)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_66e23123cc04b97a).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f32_to_f128`](../../docs/core_catalog/bindings/number.lm2#L13704)

  **Форма вызова [`f32_to_f128`](../../docs/core_catalog/bindings/number.lm2#L13704):**

  ```lm2
  number\float\softfloat\f32_to_f128(input_arg1)
  ```

  **Реализация C:** [f32_to_f128.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_f128.c&lang=ru#line-44)

  Источник: [softfloat.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-187) · [Адаптер LMX: number.lm2:13699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13699) · [f32_to_f128.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_f128.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_3e1627ba868a04fc).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f32_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L14399)

  **Форма вызова [`f32_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L14399):**

  ```lm2
  number\float\softfloat\f32_to_f128M(input_arg1 input_arg2)
  ```

  **Реализация C — варианты исходников:** [f32_to_f128M.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_f128M.c&lang=ru#line-46) · [f32_to_f128M.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_f128M.c&lang=ru#line-55)

  Источник: [softfloat.h:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-190) · [Адаптер LMX: number.lm2:14393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14393) · [f32_to_f128M.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_f128M.c&lang=ru#line-46)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_89df8c77abc0ff83).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f32_to_f16`](../../docs/core_catalog/bindings/number.lm2#L13713)

  **Форма вызова [`f32_to_f16`](../../docs/core_catalog/bindings/number.lm2#L13713):**

  ```lm2
  number\float\softfloat\f32_to_f16(input_arg1)
  ```

  <a id="worked-capi_28aad585384401b0"></a>
  **Пример на LMX · `f32_to_f16`**

  Соберём входные данные для `f32_to_f16` в одном описании метода.

  ```lm2
  ReadF32ToF16:
      number\float\softfloat\float32_t: inputFloat32T1
      return: number\float\softfloat\float16_t
      run:
          return: number\float\softfloat\f32_to_f16(inputFloat32T1)
  ```

  При вызове `run` получим значение типа `float16_t`. Его можно передать следующему методу с таким же типом входа.

  **Реализация C:** [f32_to_f16.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_f16.c&lang=ru#line-44)

  Источник: [softfloat.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-183) · [Адаптер LMX: number.lm2:13708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13708) · [f32_to_f16.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_f16.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_28aad585384401b0).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f32_to_f64`](../../docs/core_catalog/bindings/number.lm2#L13722)

  **Форма вызова [`f32_to_f64`](../../docs/core_catalog/bindings/number.lm2#L13722):**

  ```lm2
  number\float\softfloat\f32_to_f64(input_arg1)
  ```

  **Реализация C:** [f32_to_f64.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_f64.c&lang=ru#line-44)

  Источник: [softfloat.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-184) · [Адаптер LMX: number.lm2:13717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13717) · [f32_to_f64.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_f64.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_7db3420859b1d046).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f32_to_i32`](../../docs/core_catalog/bindings/number.lm2#L14426)

  **Форма вызова [`f32_to_i32`](../../docs/core_catalog/bindings/number.lm2#L14426):**

  ```lm2
  number\float\softfloat\f32_to_i32(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [f32_to_i32.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_i32.c&lang=ru#line-44)

  Источник: [softfloat.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-177) · [Адаптер LMX: number.lm2:14417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14417) · [f32_to_i32.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_i32.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_0b828faba2b87286).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f32_to_i32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14344)

  **Форма вызова [`f32_to_i32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14344):**

  ```lm2
  number\float\softfloat\f32_to_i32_r_minMag(input_arg1 input_arg2)
  ```

  **Реализация C:** [f32_to_i32_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_i32_r_minMag.c&lang=ru#line-44)

  Источник: [softfloat.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-181) · [Адаптер LMX: number.lm2:14337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14337) · [f32_to_i32_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_i32_r_minMag.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_63eb69b936060ee4).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f32_to_i64`](../../docs/core_catalog/bindings/number.lm2#L14439)

  **Форма вызова [`f32_to_i64`](../../docs/core_catalog/bindings/number.lm2#L14439):**

  ```lm2
  number\float\softfloat\f32_to_i64(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [f32_to_i64.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_i64.c&lang=ru#line-44)

  Источник: [softfloat.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-178) · [Адаптер LMX: number.lm2:14430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14430) · [f32_to_i64.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_i64.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_ddb89d6aa8b44a28).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f32_to_i64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14355)

  **Форма вызова [`f32_to_i64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14355):**

  ```lm2
  number\float\softfloat\f32_to_i64_r_minMag(input_arg1 input_arg2)
  ```

  **Реализация C:** [f32_to_i64_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_i64_r_minMag.c&lang=ru#line-44)

  Источник: [softfloat.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-182) · [Адаптер LMX: number.lm2:14348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14348) · [f32_to_i64_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_i64_r_minMag.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_3f52f440eb3a21f2).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f32_to_ui32`](../../docs/core_catalog/bindings/number.lm2#L14452)

  **Форма вызова [`f32_to_ui32`](../../docs/core_catalog/bindings/number.lm2#L14452):**

  ```lm2
  number\float\softfloat\f32_to_ui32(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [f32_to_ui32.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_ui32.c&lang=ru#line-44)

  Источник: [softfloat.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-175) · [Адаптер LMX: number.lm2:14443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14443) · [f32_to_ui32.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_ui32.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_2028477b5d6154df).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f32_to_ui32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14366)

  **Форма вызова [`f32_to_ui32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14366):**

  ```lm2
  number\float\softfloat\f32_to_ui32_r_minMag(input_arg1 input_arg2)
  ```

  **Реализация C:** [f32_to_ui32_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_ui32_r_minMag.c&lang=ru#line-44)

  Источник: [softfloat.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-179) · [Адаптер LMX: number.lm2:14359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14359) · [f32_to_ui32_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_ui32_r_minMag.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_98a289244468c645).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f32_to_ui64`](../../docs/core_catalog/bindings/number.lm2#L14465)

  **Форма вызова [`f32_to_ui64`](../../docs/core_catalog/bindings/number.lm2#L14465):**

  ```lm2
  number\float\softfloat\f32_to_ui64(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [f32_to_ui64.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_ui64.c&lang=ru#line-44)

  Источник: [softfloat.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-176) · [Адаптер LMX: number.lm2:14456](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14456) · [f32_to_ui64.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_ui64.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_d8aa5f118dccb1ad).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f32_to_ui64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14377)

  **Форма вызова [`f32_to_ui64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14377):**

  ```lm2
  number\float\softfloat\f32_to_ui64_r_minMag(input_arg1 input_arg2)
  ```

  **Реализация C:** [f32_to_ui64_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_ui64_r_minMag.c&lang=ru#line-44)

  Источник: [softfloat.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-180) · [Адаптер LMX: number.lm2:14370](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14370) · [f32_to_ui64_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_ui64_r_minMag.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_236609e67e664ff8).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

<a id="family-f64"></a>
### Формат binary64

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1` | Исходное число; в формах с `M` передаётся адрес 80-/128-битного представления. |
| `arg2`, `arg3` | Для `to_i*`, `to_ui*` и `roundToInt`: `arg2` — режим округления, `arg3` — `exact` (отмечать потерю точности). У `_r_minMag` режим фиксирован, `exact` передаётся как `arg2`. |
| `arg2` | Для `to_extF80M`/`to_f128M` `arg2` — выходное представление; у `M_roundToInt` результат записывается через `arg4`. |

- [`number\float\f64_roundToInt`](../../docs/core_catalog/bindings/number.lm2#L14546)

  **Форма вызова [`f64_roundToInt`](../../docs/core_catalog/bindings/number.lm2#L14546):**

  ```lm2
  number\float\softfloat\f64_roundToInt(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [f64_roundToInt.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_roundToInt.c&lang=ru#line-44)

  Источник: [softfloat.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-226) · [Адаптер LMX: number.lm2:14537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14537) · [f64_roundToInt.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_roundToInt.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_4819eb8bf0337227).

  **По теме:** [DevDocs: Числовые преобразования в C: по теме](https://devdocs.io/c/language/conversion) · [Википедия: Округление](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D1%80%D1%83%D0%B3%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f64_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L13849)

  **Форма вызова [`f64_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L13849):**

  ```lm2
  number\float\softfloat\f64_to_extF80(input_arg1)
  ```

  **Реализация C:** [f64_to_extF80.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_extF80.c&lang=ru#line-44)

  Источник: [softfloat.h:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-221) · [Адаптер LMX: number.lm2:13844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13844) · [f64_to_extF80.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_extF80.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_38eafd6b6a8d08af).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f64_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L14521)

  **Форма вызова [`f64_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L14521):**

  ```lm2
  number\float\softfloat\f64_to_extF80M(input_arg1 input_arg2)
  ```

  **Реализация C — варианты исходников:** [f64_to_extF80M.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_extF80M.c&lang=ru#line-46) · [f64_to_extF80M.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_extF80M.c&lang=ru#line-55)

  Источник: [softfloat.h:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-224) · [Адаптер LMX: number.lm2:14515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14515) · [f64_to_extF80M.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_extF80M.c&lang=ru#line-46)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_aca2746ce08ddcac).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f64_to_f128`](../../docs/core_catalog/bindings/number.lm2#L13858)

  **Форма вызова [`f64_to_f128`](../../docs/core_catalog/bindings/number.lm2#L13858):**

  ```lm2
  number\float\softfloat\f64_to_f128(input_arg1)
  ```

  **Реализация C:** [f64_to_f128.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_f128.c&lang=ru#line-44)

  Источник: [softfloat.h:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-222) · [Адаптер LMX: number.lm2:13853](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13853) · [f64_to_f128.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_f128.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_ea491535809c2176).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f64_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L14532)

  **Форма вызова [`f64_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L14532):**

  ```lm2
  number\float\softfloat\f64_to_f128M(input_arg1 input_arg2)
  ```

  **Реализация C — варианты исходников:** [f64_to_f128M.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_f128M.c&lang=ru#line-46) · [f64_to_f128M.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_f128M.c&lang=ru#line-55)

  Источник: [softfloat.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-225) · [Адаптер LMX: number.lm2:14526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14526) · [f64_to_f128M.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_f128M.c&lang=ru#line-46)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_3350cba54d40e24a).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f64_to_f16`](../../docs/core_catalog/bindings/number.lm2#L13867)

  **Форма вызова [`f64_to_f16`](../../docs/core_catalog/bindings/number.lm2#L13867):**

  ```lm2
  number\float\softfloat\f64_to_f16(input_arg1)
  ```

  <a id="worked-capi_daba76c8b437021a"></a>
  **Пример на LMX · `f64_to_f16`**

  Соберём входные данные для `f64_to_f16` в одном описании метода.

  ```lm2
  ReadF64ToF16:
      number\float\softfloat\float64_t: inputFloat64T1
      return: number\float\softfloat\float16_t
      run:
          return: number\float\softfloat\f64_to_f16(inputFloat64T1)
  ```

  При вызове `run` получим значение типа `float16_t`. Его можно передать следующему методу с таким же типом входа.

  **Реализация C:** [f64_to_f16.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_f16.c&lang=ru#line-44)

  Источник: [softfloat.h:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-218) · [Адаптер LMX: number.lm2:13862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13862) · [f64_to_f16.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_f16.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_daba76c8b437021a).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f64_to_f32`](../../docs/core_catalog/bindings/number.lm2#L13876)

  **Форма вызова [`f64_to_f32`](../../docs/core_catalog/bindings/number.lm2#L13876):**

  ```lm2
  number\float\softfloat\f64_to_f32(input_arg1)
  ```

  **Реализация C:** [f64_to_f32.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_f32.c&lang=ru#line-44)

  Источник: [softfloat.h:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-219) · [Адаптер LMX: number.lm2:13871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13871) · [f64_to_f32.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_f32.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_2469eaac1af29340).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f64_to_i32`](../../docs/core_catalog/bindings/number.lm2#L14559)

  **Форма вызова [`f64_to_i32`](../../docs/core_catalog/bindings/number.lm2#L14559):**

  ```lm2
  number\float\softfloat\f64_to_i32(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [f64_to_i32.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_i32.c&lang=ru#line-44)

  Источник: [softfloat.h:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-212) · [Адаптер LMX: number.lm2:14550](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14550) · [f64_to_i32.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_i32.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_b39fc24050b99e8f).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f64_to_i32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14477)

  **Форма вызова [`f64_to_i32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14477):**

  ```lm2
  number\float\softfloat\f64_to_i32_r_minMag(input_arg1 input_arg2)
  ```

  **Реализация C:** [f64_to_i32_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_i32_r_minMag.c&lang=ru#line-44)

  Источник: [softfloat.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-216) · [Адаптер LMX: number.lm2:14470](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14470) · [f64_to_i32_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_i32_r_minMag.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_4c7ece6c702a4992).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f64_to_i64`](../../docs/core_catalog/bindings/number.lm2#L14572)

  **Форма вызова [`f64_to_i64`](../../docs/core_catalog/bindings/number.lm2#L14572):**

  ```lm2
  number\float\softfloat\f64_to_i64(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [f64_to_i64.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_i64.c&lang=ru#line-44)

  Источник: [softfloat.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-213) · [Адаптер LMX: number.lm2:14563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14563) · [f64_to_i64.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_i64.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_54311251a136ed87).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f64_to_i64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14488)

  **Форма вызова [`f64_to_i64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14488):**

  ```lm2
  number\float\softfloat\f64_to_i64_r_minMag(input_arg1 input_arg2)
  ```

  **Реализация C:** [f64_to_i64_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_i64_r_minMag.c&lang=ru#line-44)

  Источник: [softfloat.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-217) · [Адаптер LMX: number.lm2:14481](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14481) · [f64_to_i64_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_i64_r_minMag.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_0970eaa65dfa1645).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f64_to_ui32`](../../docs/core_catalog/bindings/number.lm2#L14585)

  **Форма вызова [`f64_to_ui32`](../../docs/core_catalog/bindings/number.lm2#L14585):**

  ```lm2
  number\float\softfloat\f64_to_ui32(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [f64_to_ui32.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_ui32.c&lang=ru#line-44)

  Источник: [softfloat.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-210) · [Адаптер LMX: number.lm2:14576](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14576) · [f64_to_ui32.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_ui32.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_47df121659794e20).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f64_to_ui32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14499)

  **Форма вызова [`f64_to_ui32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14499):**

  ```lm2
  number\float\softfloat\f64_to_ui32_r_minMag(input_arg1 input_arg2)
  ```

  **Реализация C:** [f64_to_ui32_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_ui32_r_minMag.c&lang=ru#line-44)

  Источник: [softfloat.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-214) · [Адаптер LMX: number.lm2:14492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14492) · [f64_to_ui32_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_ui32_r_minMag.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_bb35110b97238306).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f64_to_ui64`](../../docs/core_catalog/bindings/number.lm2#L14598)

  **Форма вызова [`f64_to_ui64`](../../docs/core_catalog/bindings/number.lm2#L14598):**

  ```lm2
  number\float\softfloat\f64_to_ui64(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [f64_to_ui64.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_ui64.c&lang=ru#line-44)

  Источник: [softfloat.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-211) · [Адаптер LMX: number.lm2:14589](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14589) · [f64_to_ui64.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_ui64.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_3dff10b9188e7a36).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f64_to_ui64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14510)

  **Форма вызова [`f64_to_ui64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14510):**

  ```lm2
  number\float\softfloat\f64_to_ui64_r_minMag(input_arg1 input_arg2)
  ```

  **Реализация C:** [f64_to_ui64_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_ui64_r_minMag.c&lang=ru#line-44)

  Источник: [softfloat.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-215) · [Адаптер LMX: number.lm2:14503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14503) · [f64_to_ui64_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_ui64_r_minMag.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_7a3ff5f38ab3dadf).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

<a id="family-integers"></a>
### Целые числа

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1` | Целое входное значение соответствующей знаковости и разрядности. |
| `arg2` | В `to_extF80M`/`to_f128M` — место для выходного представления; прочие формы возвращают число значением. |

- [`number\float\i32_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L13895)

  **Форма вызова [`i32_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L13895):**

  ```lm2
  number\float\softfloat\i32_to_extF80(input_arg1)
  ```

  **Реализация C:** [i32_to_extF80.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_extF80.c&lang=ru#line-43)

  Источник: [softfloat.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-122) · [Адаптер LMX: number.lm2:13890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13890) · [i32_to_extF80.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_extF80.c&lang=ru#line-43)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_10b19992bd17699f).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\i32_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L14609)

  **Форма вызова [`i32_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L14609):**

  ```lm2
  number\float\softfloat\i32_to_extF80M(input_arg1 input_arg2)
  ```

  **Реализация C — варианты исходников:** [i32_to_extF80M.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_extF80M.c&lang=ru#line-44) · [i32_to_extF80M.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_extF80M.c&lang=ru#line-53)

  Источник: [softfloat.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-125) · [Адаптер LMX: number.lm2:14603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14603) · [i32_to_extF80M.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_extF80M.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_fcb4719d2ce6005d).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\i32_to_f128`](../../docs/core_catalog/bindings/number.lm2#L13904)

  **Форма вызова [`i32_to_f128`](../../docs/core_catalog/bindings/number.lm2#L13904):**

  ```lm2
  number\float\softfloat\i32_to_f128(input_arg1)
  ```

  **Реализация C:** [i32_to_f128.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_f128.c&lang=ru#line-42)

  Источник: [softfloat.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-123) · [Адаптер LMX: number.lm2:13899](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13899) · [i32_to_f128.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_f128.c&lang=ru#line-42)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_5af0a93eec380674).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\i32_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L14620)

  **Форма вызова [`i32_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L14620):**

  ```lm2
  number\float\softfloat\i32_to_f128M(input_arg1 input_arg2)
  ```

  **Реализация C — варианты исходников:** [i32_to_f128M.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_f128M.c&lang=ru#line-44) · [i32_to_f128M.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_f128M.c&lang=ru#line-53)

  Источник: [softfloat.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-126) · [Адаптер LMX: number.lm2:14614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14614) · [i32_to_f128M.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_f128M.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_df25cf787b40def7).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\i32_to_f16`](../../docs/core_catalog/bindings/number.lm2#L13913)

  **Форма вызова [`i32_to_f16`](../../docs/core_catalog/bindings/number.lm2#L13913):**

  ```lm2
  number\float\softfloat\i32_to_f16(input_arg1)
  ```

  <a id="worked-capi_22bda176c9691dbc"></a>
  **Пример на LMX · `i32_to_f16`**

  Соберём входные данные для `i32_to_f16` в одном описании метода.

  ```lm2
  ReadI32ToF16:
      int32_t: inputInt32T1
      return: number\float\softfloat\float16_t
      run:
          return: number\float\softfloat\i32_to_f16(inputInt32T1)
  ```

  При вызове `run` получим значение типа `float16_t`. Его можно передать следующему методу с таким же типом входа.

  **Реализация C:** [i32_to_f16.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_f16.c&lang=ru#line-43)

  Источник: [softfloat.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-118) · [Адаптер LMX: number.lm2:13908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13908) · [i32_to_f16.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_f16.c&lang=ru#line-43)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_22bda176c9691dbc).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\i32_to_f32`](../../docs/core_catalog/bindings/number.lm2#L13922)

  **Форма вызова [`i32_to_f32`](../../docs/core_catalog/bindings/number.lm2#L13922):**

  ```lm2
  number\float\softfloat\i32_to_f32(input_arg1)
  ```

  **Реализация C:** [i32_to_f32.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_f32.c&lang=ru#line-43)

  Источник: [softfloat.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-119) · [Адаптер LMX: number.lm2:13917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13917) · [i32_to_f32.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_f32.c&lang=ru#line-43)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_5ed3a4857704fb89).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\i32_to_f64`](../../docs/core_catalog/bindings/number.lm2#L13931)

  **Форма вызова [`i32_to_f64`](../../docs/core_catalog/bindings/number.lm2#L13931):**

  ```lm2
  number\float\softfloat\i32_to_f64(input_arg1)
  ```

  **Реализация C:** [i32_to_f64.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_f64.c&lang=ru#line-43)

  Источник: [softfloat.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-120) · [Адаптер LMX: number.lm2:13926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13926) · [i32_to_f64.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_f64.c&lang=ru#line-43)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_1a08f820bca338b0).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\i64_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L13941)

  **Форма вызова [`i64_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L13941):**

  ```lm2
  number\float\softfloat\i64_to_extF80(input_arg1)
  ```

  **Реализация C:** [i64_to_extF80.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_extF80.c&lang=ru#line-43)

  Источник: [softfloat.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-131) · [Адаптер LMX: number.lm2:13936](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13936) · [i64_to_extF80.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_extF80.c&lang=ru#line-43)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_f78e2183c87fc9ea).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\i64_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L14631)

  **Форма вызова [`i64_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L14631):**

  ```lm2
  number\float\softfloat\i64_to_extF80M(input_arg1 input_arg2)
  ```

  **Реализация C — варианты исходников:** [i64_to_extF80M.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_extF80M.c&lang=ru#line-44) · [i64_to_extF80M.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_extF80M.c&lang=ru#line-53)

  Источник: [softfloat.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-134) · [Адаптер LMX: number.lm2:14625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14625) · [i64_to_extF80M.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_extF80M.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_5863428645b2266f).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\i64_to_f128`](../../docs/core_catalog/bindings/number.lm2#L13950)

  **Форма вызова [`i64_to_f128`](../../docs/core_catalog/bindings/number.lm2#L13950):**

  ```lm2
  number\float\softfloat\i64_to_f128(input_arg1)
  ```

  **Реализация C:** [i64_to_f128.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_f128.c&lang=ru#line-42)

  Источник: [softfloat.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-132) · [Адаптер LMX: number.lm2:13945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13945) · [i64_to_f128.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_f128.c&lang=ru#line-42)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_7c4d4013721787be).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\i64_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L14642)

  **Форма вызова [`i64_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L14642):**

  ```lm2
  number\float\softfloat\i64_to_f128M(input_arg1 input_arg2)
  ```

  **Реализация C — варианты исходников:** [i64_to_f128M.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_f128M.c&lang=ru#line-44) · [i64_to_f128M.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_f128M.c&lang=ru#line-53)

  Источник: [softfloat.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-135) · [Адаптер LMX: number.lm2:14636](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14636) · [i64_to_f128M.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_f128M.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_42151f4d9d1e3575).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\i64_to_f16`](../../docs/core_catalog/bindings/number.lm2#L13959)

  **Форма вызова [`i64_to_f16`](../../docs/core_catalog/bindings/number.lm2#L13959):**

  ```lm2
  number\float\softfloat\i64_to_f16(input_arg1)
  ```

  **Реализация C:** [i64_to_f16.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_f16.c&lang=ru#line-43)

  Источник: [softfloat.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-127) · [Адаптер LMX: number.lm2:13954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13954) · [i64_to_f16.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_f16.c&lang=ru#line-43)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_032dcfbe10dfe46c).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\i64_to_f32`](../../docs/core_catalog/bindings/number.lm2#L13968)

  **Форма вызова [`i64_to_f32`](../../docs/core_catalog/bindings/number.lm2#L13968):**

  ```lm2
  number\float\softfloat\i64_to_f32(input_arg1)
  ```

  **Реализация C:** [i64_to_f32.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_f32.c&lang=ru#line-43)

  Источник: [softfloat.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-128) · [Адаптер LMX: number.lm2:13963](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13963) · [i64_to_f32.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_f32.c&lang=ru#line-43)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_081060c4cf847de7).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\i64_to_f64`](../../docs/core_catalog/bindings/number.lm2#L13977)

  **Форма вызова [`i64_to_f64`](../../docs/core_catalog/bindings/number.lm2#L13977):**

  ```lm2
  number\float\softfloat\i64_to_f64(input_arg1)
  ```

  **Реализация C:** [i64_to_f64.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_f64.c&lang=ru#line-43)

  Источник: [softfloat.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-129) · [Адаптер LMX: number.lm2:13972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13972) · [i64_to_f64.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_f64.c&lang=ru#line-43)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_1a54e23e7563eaa6).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\ui32_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L15219)

  **Форма вызова [`ui32_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L15219):**

  ```lm2
  number\float\softfloat\ui32_to_extF80(input_arg1)
  ```

  **Реализация C:** [ui32_to_extF80.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_extF80.c&lang=ru#line-42)

  Источник: [softfloat.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-104) · [Адаптер LMX: number.lm2:15214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-15214) · [ui32_to_extF80.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_extF80.c&lang=ru#line-42)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_722ab3432edc31dc).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\ui32_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L15020)

  **Форма вызова [`ui32_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L15020):**

  ```lm2
  number\float\softfloat\ui32_to_extF80M(input_arg1 input_arg2)
  ```

  **Реализация C — варианты исходников:** [ui32_to_extF80M.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_extF80M.c&lang=ru#line-44) · [ui32_to_extF80M.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_extF80M.c&lang=ru#line-53)

  Источник: [softfloat.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-107) · [Адаптер LMX: number.lm2:15014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-15014) · [ui32_to_extF80M.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_extF80M.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_282ff5ae017532f1).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\ui32_to_f128`](../../docs/core_catalog/bindings/number.lm2#L15228)

  **Форма вызова [`ui32_to_f128`](../../docs/core_catalog/bindings/number.lm2#L15228):**

  ```lm2
  number\float\softfloat\ui32_to_f128(input_arg1)
  ```

  **Реализация C:** [ui32_to_f128.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_f128.c&lang=ru#line-42)

  Источник: [softfloat.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-105) · [Адаптер LMX: number.lm2:15223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-15223) · [ui32_to_f128.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_f128.c&lang=ru#line-42)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_b2a4324e0d66d0a3).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\ui32_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L15031)

  **Форма вызова [`ui32_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L15031):**

  ```lm2
  number\float\softfloat\ui32_to_f128M(input_arg1 input_arg2)
  ```

  **Реализация C — варианты исходников:** [ui32_to_f128M.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_f128M.c&lang=ru#line-44) · [ui32_to_f128M.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_f128M.c&lang=ru#line-53)

  Источник: [softfloat.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-108) · [Адаптер LMX: number.lm2:15025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-15025) · [ui32_to_f128M.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_f128M.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_ee11b7af19d433fd).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\ui32_to_f16`](../../docs/core_catalog/bindings/number.lm2#L15237)

  **Форма вызова [`ui32_to_f16`](../../docs/core_catalog/bindings/number.lm2#L15237):**

  ```lm2
  number\float\softfloat\ui32_to_f16(input_arg1)
  ```

  **Реализация C:** [ui32_to_f16.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_f16.c&lang=ru#line-42)

  Источник: [softfloat.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-100) · [Адаптер LMX: number.lm2:15232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-15232) · [ui32_to_f16.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_f16.c&lang=ru#line-42)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_8bfbdb6e8f845964).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\ui32_to_f32`](../../docs/core_catalog/bindings/number.lm2#L15246)

  **Форма вызова [`ui32_to_f32`](../../docs/core_catalog/bindings/number.lm2#L15246):**

  ```lm2
  number\float\softfloat\ui32_to_f32(input_arg1)
  ```

  **Реализация C:** [ui32_to_f32.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_f32.c&lang=ru#line-42)

  Источник: [softfloat.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-101) · [Адаптер LMX: number.lm2:15241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-15241) · [ui32_to_f32.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_f32.c&lang=ru#line-42)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_99742a7a9cfc8820).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\ui32_to_f64`](../../docs/core_catalog/bindings/number.lm2#L15255)

  **Форма вызова [`ui32_to_f64`](../../docs/core_catalog/bindings/number.lm2#L15255):**

  ```lm2
  number\float\softfloat\ui32_to_f64(input_arg1)
  ```

  **Реализация C:** [ui32_to_f64.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_f64.c&lang=ru#line-42)

  Источник: [softfloat.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-102) · [Адаптер LMX: number.lm2:15250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-15250) · [ui32_to_f64.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_f64.c&lang=ru#line-42)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_52f05f046b9e3296).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\ui64_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L15265)

  **Форма вызова [`ui64_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L15265):**

  ```lm2
  number\float\softfloat\ui64_to_extF80(input_arg1)
  ```

  **Реализация C:** [ui64_to_extF80.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_extF80.c&lang=ru#line-42)

  Источник: [softfloat.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-113) · [Адаптер LMX: number.lm2:15260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-15260) · [ui64_to_extF80.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_extF80.c&lang=ru#line-42)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_e8bdc436e2c60340).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\ui64_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L15042)

  **Форма вызова [`ui64_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L15042):**

  ```lm2
  number\float\softfloat\ui64_to_extF80M(input_arg1 input_arg2)
  ```

  **Реализация C — варианты исходников:** [ui64_to_extF80M.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_extF80M.c&lang=ru#line-44) · [ui64_to_extF80M.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_extF80M.c&lang=ru#line-53)

  Источник: [softfloat.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-116) · [Адаптер LMX: number.lm2:15036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-15036) · [ui64_to_extF80M.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_extF80M.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_2f3df2b04b59a405).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\ui64_to_f128`](../../docs/core_catalog/bindings/number.lm2#L15274)

  **Форма вызова [`ui64_to_f128`](../../docs/core_catalog/bindings/number.lm2#L15274):**

  ```lm2
  number\float\softfloat\ui64_to_f128(input_arg1)
  ```

  **Реализация C:** [ui64_to_f128.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_f128.c&lang=ru#line-42)

  Источник: [softfloat.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-114) · [Адаптер LMX: number.lm2:15269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-15269) · [ui64_to_f128.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_f128.c&lang=ru#line-42)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_e31075d1ac295b39).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\ui64_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L15053)

  **Форма вызова [`ui64_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L15053):**

  ```lm2
  number\float\softfloat\ui64_to_f128M(input_arg1 input_arg2)
  ```

  **Реализация C — варианты исходников:** [ui64_to_f128M.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_f128M.c&lang=ru#line-44) · [ui64_to_f128M.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_f128M.c&lang=ru#line-53)

  Источник: [softfloat.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-117) · [Адаптер LMX: number.lm2:15047](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-15047) · [ui64_to_f128M.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_f128M.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_b5e816686d88197b).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\ui64_to_f16`](../../docs/core_catalog/bindings/number.lm2#L15283)

  **Форма вызова [`ui64_to_f16`](../../docs/core_catalog/bindings/number.lm2#L15283):**

  ```lm2
  number\float\softfloat\ui64_to_f16(input_arg1)
  ```

  **Реализация C:** [ui64_to_f16.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_f16.c&lang=ru#line-42)

  Источник: [softfloat.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-109) · [Адаптер LMX: number.lm2:15278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-15278) · [ui64_to_f16.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_f16.c&lang=ru#line-42)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_2eae39082113d72b).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\ui64_to_f32`](../../docs/core_catalog/bindings/number.lm2#L15292)

  **Форма вызова [`ui64_to_f32`](../../docs/core_catalog/bindings/number.lm2#L15292):**

  ```lm2
  number\float\softfloat\ui64_to_f32(input_arg1)
  ```

  **Реализация C:** [ui64_to_f32.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_f32.c&lang=ru#line-42)

  Источник: [softfloat.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-110) · [Адаптер LMX: number.lm2:15287](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-15287) · [ui64_to_f32.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_f32.c&lang=ru#line-42)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_06912acde5b8bfcf).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\ui64_to_f64`](../../docs/core_catalog/bindings/number.lm2#L15301)

  **Форма вызова [`ui64_to_f64`](../../docs/core_catalog/bindings/number.lm2#L15301):**

  ```lm2
  number\float\softfloat\ui64_to_f64(input_arg1)
  ```

  **Реализация C:** [ui64_to_f64.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_f64.c&lang=ru#line-42)

  Источник: [softfloat.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-111) · [Адаптер LMX: number.lm2:15296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-15296) · [ui64_to_f64.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_f64.c&lang=ru#line-42)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_3257adc27c9c1541).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

<a id="purpose-comparison"></a>
## Сравнение и классификация чисел


<a id="family-f80-2"></a>
### Расширенный 80-битный формат

**Аргументы:** `arg1`, `arg2` — Сравниваемые числа; `isSignalingNaN` получает только `arg1`. В `M`-формах оба операнда передаются адресами.

- [`number\float\extF80M_eq`](../../docs/core_catalog/bindings/number.lm2#L15065)

  **Форма вызова [`extF80M_eq`](../../docs/core_catalog/bindings/number.lm2#L15065):**

  ```lm2
  number\float\softfloat\extF80M_eq(input_arg1 input_arg2)
  ```

  **Реализация C — варианты исходников:** [extF80M_eq.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_eq.c&lang=ru#line-46) · [extF80M_eq.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_eq.c&lang=ru#line-55)

  Источник: [softfloat.h:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-300) · [Адаптер LMX: number.lm2:15058](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-15058) · [extF80M_eq.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_eq.c&lang=ru#line-46)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_9c10f0333a91d9a1).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80M_eq_signaling`](../../docs/core_catalog/bindings/number.lm2#L15071)

  **Форма вызова [`extF80M_eq_signaling`](../../docs/core_catalog/bindings/number.lm2#L15071):**

  ```lm2
  number\float\softfloat\extF80M_eq_signaling(input_arg1 input_arg2)
  ```

  **Реализация C — варианты исходников:** [extF80M_eq_signaling.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_eq_signaling.c&lang=ru#line-45) · [extF80M_eq_signaling.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_eq_signaling.c&lang=ru#line-54)

  Источник: [softfloat.h:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-303) · [Адаптер LMX: number.lm2:15058](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-15058) · [extF80M_eq_signaling.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_eq_signaling.c&lang=ru#line-45)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_e22a675c48404dea).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80M_isSignalingNaN`](../../docs/core_catalog/bindings/number.lm2#L15131)

  **Форма вызова [`extF80M_isSignalingNaN`](../../docs/core_catalog/bindings/number.lm2#L15131):**

  ```lm2
  number\float\softfloat\extF80M_isSignalingNaN(input_arg1)
  ```

  **Реализация C:** [extF80M_isSignalingNaN.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2F8086-SSE%2FextF80M_isSignalingNaN.c&lang=ru#line-44)

  Источник: [softfloat.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-306) · [Адаптер LMX: number.lm2:15126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-15126) · [extF80M_isSignalingNaN.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2F8086-SSE%2FextF80M_isSignalingNaN.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_53f0887eb8142be3).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80M_le`](../../docs/core_catalog/bindings/number.lm2#L15077)

  **Форма вызова [`extF80M_le`](../../docs/core_catalog/bindings/number.lm2#L15077):**

  ```lm2
  number\float\softfloat\extF80M_le(input_arg1 input_arg2)
  ```

  **Реализация C — варианты исходников:** [extF80M_le.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_le.c&lang=ru#line-45) · [extF80M_le.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_le.c&lang=ru#line-54)

  Источник: [softfloat.h:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-301) · [Адаптер LMX: number.lm2:15058](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-15058) · [extF80M_le.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_le.c&lang=ru#line-45)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_4cb8d3c3b0a5f3cd).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80M_le_quiet`](../../docs/core_catalog/bindings/number.lm2#L15083)

  **Форма вызова [`extF80M_le_quiet`](../../docs/core_catalog/bindings/number.lm2#L15083):**

  ```lm2
  number\float\softfloat\extF80M_le_quiet(input_arg1 input_arg2)
  ```

  **Реализация C — варианты исходников:** [extF80M_le_quiet.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_le_quiet.c&lang=ru#line-46) · [extF80M_le_quiet.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_le_quiet.c&lang=ru#line-55)

  Источник: [softfloat.h:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-304) · [Адаптер LMX: number.lm2:15058](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-15058) · [extF80M_le_quiet.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_le_quiet.c&lang=ru#line-46)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_ca16ee433bf305b2).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80M_lt`](../../docs/core_catalog/bindings/number.lm2#L15089)

  **Форма вызова [`extF80M_lt`](../../docs/core_catalog/bindings/number.lm2#L15089):**

  ```lm2
  number\float\softfloat\extF80M_lt(input_arg1 input_arg2)
  ```

  **Реализация C — варианты исходников:** [extF80M_lt.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_lt.c&lang=ru#line-45) · [extF80M_lt.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_lt.c&lang=ru#line-54)

  Источник: [softfloat.h:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-302) · [Адаптер LMX: number.lm2:15058](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-15058) · [extF80M_lt.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_lt.c&lang=ru#line-45)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_a69c627293310b0b).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80M_lt_quiet`](../../docs/core_catalog/bindings/number.lm2#L15095)

  **Форма вызова [`extF80M_lt_quiet`](../../docs/core_catalog/bindings/number.lm2#L15095):**

  ```lm2
  number\float\softfloat\extF80M_lt_quiet(input_arg1 input_arg2)
  ```

  **Реализация C — варианты исходников:** [extF80M_lt_quiet.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_lt_quiet.c&lang=ru#line-46) · [extF80M_lt_quiet.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_lt_quiet.c&lang=ru#line-55)

  Источник: [softfloat.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-305) · [Адаптер LMX: number.lm2:15058](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-15058) · [extF80M_lt_quiet.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_lt_quiet.c&lang=ru#line-46)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_1e24a37a703d0176).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80_eq`](../../docs/core_catalog/bindings/number.lm2#L13194)

  **Форма вызова [`extF80_eq`](../../docs/core_catalog/bindings/number.lm2#L13194):**

  ```lm2
  number\float\softfloat\extF80_eq(input_arg1 input_arg2)
  ```

  **Реализация C:** [extF80_eq.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_eq.c&lang=ru#line-44)

  Источник: [softfloat.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-271) · [Адаптер LMX: number.lm2:13187](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13187) · [extF80_eq.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_eq.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_4927f978f652b68d).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80_eq_signaling`](../../docs/core_catalog/bindings/number.lm2#L13200)

  **Форма вызова [`extF80_eq_signaling`](../../docs/core_catalog/bindings/number.lm2#L13200):**

  ```lm2
  number\float\softfloat\extF80_eq_signaling(input_arg1 input_arg2)
  ```

  **Реализация C:** [extF80_eq_signaling.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_eq_signaling.c&lang=ru#line-43)

  Источник: [softfloat.h:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-274) · [Адаптер LMX: number.lm2:13187](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13187) · [extF80_eq_signaling.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_eq_signaling.c&lang=ru#line-43)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_f2c93a4c8c3dc3b9).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80_isSignalingNaN`](../../docs/core_catalog/bindings/number.lm2#L13269)

  **Форма вызова [`extF80_isSignalingNaN`](../../docs/core_catalog/bindings/number.lm2#L13269):**

  ```lm2
  number\float\softfloat\extF80_isSignalingNaN(input_arg1)
  ```

  <a id="worked-capi_e7f3d13c0dab62a7"></a>
  **Пример на LMX · `extF80_isSignalingNaN`**

  Сохраним ответ `extF80_isSignalingNaN` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches := 0
  native_bool: flag := number\float\softfloat\extF80_isSignalingNaN(inputExtFloat80T1)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация C:** [extF80_isSignalingNaN.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_isSignalingNaN.c&lang=ru#line-43)

  Источник: [softfloat.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-277) · [Адаптер LMX: number.lm2:13264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13264) · [extF80_isSignalingNaN.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_isSignalingNaN.c&lang=ru#line-43)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_e7f3d13c0dab62a7).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80_le`](../../docs/core_catalog/bindings/number.lm2#L13206)

  **Форма вызова [`extF80_le`](../../docs/core_catalog/bindings/number.lm2#L13206):**

  ```lm2
  number\float\softfloat\extF80_le(input_arg1 input_arg2)
  ```

  **Реализация C:** [extF80_le.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_le.c&lang=ru#line-44)

  Источник: [softfloat.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-272) · [Адаптер LMX: number.lm2:13187](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13187) · [extF80_le.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_le.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_2fb942029a90981d).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80_le_quiet`](../../docs/core_catalog/bindings/number.lm2#L13212)

  **Форма вызова [`extF80_le_quiet`](../../docs/core_catalog/bindings/number.lm2#L13212):**

  ```lm2
  number\float\softfloat\extF80_le_quiet(input_arg1 input_arg2)
  ```

  **Реализация C:** [extF80_le_quiet.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_le_quiet.c&lang=ru#line-44)

  Источник: [softfloat.h:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-275) · [Адаптер LMX: number.lm2:13187](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13187) · [extF80_le_quiet.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_le_quiet.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_1bf2f94eeb71d1c3).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80_lt`](../../docs/core_catalog/bindings/number.lm2#L13218)

  **Форма вызова [`extF80_lt`](../../docs/core_catalog/bindings/number.lm2#L13218):**

  ```lm2
  number\float\softfloat\extF80_lt(input_arg1 input_arg2)
  ```

  **Реализация C:** [extF80_lt.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_lt.c&lang=ru#line-44)

  Источник: [softfloat.h:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-273) · [Адаптер LMX: number.lm2:13187](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13187) · [extF80_lt.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_lt.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_d67e2002221dfbe5).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80_lt_quiet`](../../docs/core_catalog/bindings/number.lm2#L13224)

  **Форма вызова [`extF80_lt_quiet`](../../docs/core_catalog/bindings/number.lm2#L13224):**

  ```lm2
  number\float\softfloat\extF80_lt_quiet(input_arg1 input_arg2)
  ```

  **Реализация C:** [extF80_lt_quiet.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_lt_quiet.c&lang=ru#line-44)

  Источник: [softfloat.h:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-276) · [Адаптер LMX: number.lm2:13187](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13187) · [extF80_lt_quiet.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_lt_quiet.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_938ef553ab52c13d).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

<a id="family-f128-2"></a>
### Формат binary128

**Аргументы:** `arg1`, `arg2` — Сравниваемые числа; `isSignalingNaN` получает только `arg1`. В `M`-формах оба операнда передаются адресами.

- [`number\float\f128M_eq`](../../docs/core_catalog/bindings/number.lm2#L15143)

  **Форма вызова [`f128M_eq`](../../docs/core_catalog/bindings/number.lm2#L15143):**

  ```lm2
  number\float\softfloat\f128M_eq(input_arg1 input_arg2)
  ```

  **Реализация C — варианты исходников:** [f128M_eq.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_eq.c&lang=ru#line-46) · [f128M_eq.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_eq.c&lang=ru#line-55)

  Источник: [softfloat.h:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-363) · [Адаптер LMX: number.lm2:15136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-15136) · [f128M_eq.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_eq.c&lang=ru#line-46)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_367e49654803618c).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128M_eq_signaling`](../../docs/core_catalog/bindings/number.lm2#L15149)

  **Форма вызова [`f128M_eq_signaling`](../../docs/core_catalog/bindings/number.lm2#L15149):**

  ```lm2
  number\float\softfloat\f128M_eq_signaling(input_arg1 input_arg2)
  ```

  **Реализация C — варианты исходников:** [f128M_eq_signaling.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_eq_signaling.c&lang=ru#line-46) · [f128M_eq_signaling.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_eq_signaling.c&lang=ru#line-55)

  Источник: [softfloat.h:366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-366) · [Адаптер LMX: number.lm2:15136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-15136) · [f128M_eq_signaling.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_eq_signaling.c&lang=ru#line-46)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_9ffe5a187fec92f8).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128M_isSignalingNaN`](../../docs/core_catalog/bindings/number.lm2#L15209)

  **Форма вызова [`f128M_isSignalingNaN`](../../docs/core_catalog/bindings/number.lm2#L15209):**

  ```lm2
  number\float\softfloat\f128M_isSignalingNaN(input_arg1)
  ```

  **Реализация C:** [f128M_isSignalingNaN.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2F8086-SSE%2Ff128M_isSignalingNaN.c&lang=ru#line-45)

  Источник: [softfloat.h:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-369) · [Адаптер LMX: number.lm2:15204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-15204) · [f128M_isSignalingNaN.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2F8086-SSE%2Ff128M_isSignalingNaN.c&lang=ru#line-45)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_5e30659d2e11738f).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128M_le`](../../docs/core_catalog/bindings/number.lm2#L15155)

  **Форма вызова [`f128M_le`](../../docs/core_catalog/bindings/number.lm2#L15155):**

  ```lm2
  number\float\softfloat\f128M_le(input_arg1 input_arg2)
  ```

  **Реализация C — варианты исходников:** [f128M_le.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_le.c&lang=ru#line-45) · [f128M_le.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_le.c&lang=ru#line-54)

  Источник: [softfloat.h:364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-364) · [Адаптер LMX: number.lm2:15136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-15136) · [f128M_le.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_le.c&lang=ru#line-45)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_16e05efc015b3bbf).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128M_le_quiet`](../../docs/core_catalog/bindings/number.lm2#L15161)

  **Форма вызова [`f128M_le_quiet`](../../docs/core_catalog/bindings/number.lm2#L15161):**

  ```lm2
  number\float\softfloat\f128M_le_quiet(input_arg1 input_arg2)
  ```

  **Реализация C — варианты исходников:** [f128M_le_quiet.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_le_quiet.c&lang=ru#line-46) · [f128M_le_quiet.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_le_quiet.c&lang=ru#line-55)

  Источник: [softfloat.h:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-367) · [Адаптер LMX: number.lm2:15136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-15136) · [f128M_le_quiet.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_le_quiet.c&lang=ru#line-46)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_78b28f0b8494876f).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128M_lt`](../../docs/core_catalog/bindings/number.lm2#L15167)

  **Форма вызова [`f128M_lt`](../../docs/core_catalog/bindings/number.lm2#L15167):**

  ```lm2
  number\float\softfloat\f128M_lt(input_arg1 input_arg2)
  ```

  **Реализация C — варианты исходников:** [f128M_lt.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_lt.c&lang=ru#line-45) · [f128M_lt.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_lt.c&lang=ru#line-54)

  Источник: [softfloat.h:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-365) · [Адаптер LMX: number.lm2:15136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-15136) · [f128M_lt.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_lt.c&lang=ru#line-45)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_75a53630764a7267).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128M_lt_quiet`](../../docs/core_catalog/bindings/number.lm2#L15173)

  **Форма вызова [`f128M_lt_quiet`](../../docs/core_catalog/bindings/number.lm2#L15173):**

  ```lm2
  number\float\softfloat\f128M_lt_quiet(input_arg1 input_arg2)
  ```

  **Реализация C — варианты исходников:** [f128M_lt_quiet.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_lt_quiet.c&lang=ru#line-46) · [f128M_lt_quiet.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_lt_quiet.c&lang=ru#line-55)

  Источник: [softfloat.h:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-368) · [Адаптер LMX: number.lm2:15136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-15136) · [f128M_lt_quiet.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_lt_quiet.c&lang=ru#line-46)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_1165404494c28f93).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128_eq`](../../docs/core_catalog/bindings/number.lm2#L13348)

  **Форма вызова [`f128_eq`](../../docs/core_catalog/bindings/number.lm2#L13348):**

  ```lm2
  number\float\softfloat\f128_eq(input_arg1 input_arg2)
  ```

  **Реализация C:** [f128_eq.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_eq.c&lang=ru#line-44)

  Источник: [softfloat.h:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-332) · [Адаптер LMX: number.lm2:13341](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13341) · [f128_eq.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_eq.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_21bab0c7a628db79).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128_eq_signaling`](../../docs/core_catalog/bindings/number.lm2#L13354)

  **Форма вызова [`f128_eq_signaling`](../../docs/core_catalog/bindings/number.lm2#L13354):**

  ```lm2
  number\float\softfloat\f128_eq_signaling(input_arg1 input_arg2)
  ```

  **Реализация C:** [f128_eq_signaling.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_eq_signaling.c&lang=ru#line-43)

  Источник: [softfloat.h:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-335) · [Адаптер LMX: number.lm2:13341](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13341) · [f128_eq_signaling.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_eq_signaling.c&lang=ru#line-43)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_a4eae39389ab0bdc).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128_isSignalingNaN`](../../docs/core_catalog/bindings/number.lm2#L13423)

  **Форма вызова [`f128_isSignalingNaN`](../../docs/core_catalog/bindings/number.lm2#L13423):**

  ```lm2
  number\float\softfloat\f128_isSignalingNaN(input_arg1)
  ```

  <a id="worked-capi_28cd63699e3b2710"></a>
  **Пример на LMX · `f128_isSignalingNaN`**

  Сохраним ответ `f128_isSignalingNaN` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches := 0
  native_bool: flag := number\float\softfloat\f128_isSignalingNaN(inputFloat128T1)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация C:** [f128_isSignalingNaN.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_isSignalingNaN.c&lang=ru#line-43)

  Источник: [softfloat.h:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-338) · [Адаптер LMX: number.lm2:13418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13418) · [f128_isSignalingNaN.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_isSignalingNaN.c&lang=ru#line-43)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_28cd63699e3b2710).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128_le`](../../docs/core_catalog/bindings/number.lm2#L13360)

  **Форма вызова [`f128_le`](../../docs/core_catalog/bindings/number.lm2#L13360):**

  ```lm2
  number\float\softfloat\f128_le(input_arg1 input_arg2)
  ```

  **Реализация C:** [f128_le.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_le.c&lang=ru#line-43)

  Источник: [softfloat.h:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-333) · [Адаптер LMX: number.lm2:13341](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13341) · [f128_le.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_le.c&lang=ru#line-43)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_e03647c6046b8b6b).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128_le_quiet`](../../docs/core_catalog/bindings/number.lm2#L13366)

  **Форма вызова [`f128_le_quiet`](../../docs/core_catalog/bindings/number.lm2#L13366):**

  ```lm2
  number\float\softfloat\f128_le_quiet(input_arg1 input_arg2)
  ```

  **Реализация C:** [f128_le_quiet.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_le_quiet.c&lang=ru#line-44)

  Источник: [softfloat.h:336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-336) · [Адаптер LMX: number.lm2:13341](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13341) · [f128_le_quiet.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_le_quiet.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_c034cf49c61de0ba).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128_lt`](../../docs/core_catalog/bindings/number.lm2#L13372)

  **Форма вызова [`f128_lt`](../../docs/core_catalog/bindings/number.lm2#L13372):**

  ```lm2
  number\float\softfloat\f128_lt(input_arg1 input_arg2)
  ```

  **Реализация C:** [f128_lt.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_lt.c&lang=ru#line-43)

  Источник: [softfloat.h:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-334) · [Адаптер LMX: number.lm2:13341](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13341) · [f128_lt.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_lt.c&lang=ru#line-43)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_f4a88891c2ff3da4).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128_lt_quiet`](../../docs/core_catalog/bindings/number.lm2#L13378)

  **Форма вызова [`f128_lt_quiet`](../../docs/core_catalog/bindings/number.lm2#L13378):**

  ```lm2
  number\float\softfloat\f128_lt_quiet(input_arg1 input_arg2)
  ```

  **Реализация C:** [f128_lt_quiet.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_lt_quiet.c&lang=ru#line-44)

  Источник: [softfloat.h:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-337) · [Адаптер LMX: number.lm2:13341](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13341) · [f128_lt_quiet.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_lt_quiet.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_1f57d8d5e6c976a2).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

<a id="family-f16-2"></a>
### 16-битные представления

**Аргументы:** `arg1`, `arg2` — Сравниваемые числа; `isSignalingNaN` получает только `arg1`. В `M`-формах оба операнда передаются адресами.

- [`number\float\f16_eq`](../../docs/core_catalog/bindings/number.lm2#L13502)

  **Форма вызова [`f16_eq`](../../docs/core_catalog/bindings/number.lm2#L13502):**

  ```lm2
  number\float\softfloat\f16_eq(input_arg1 input_arg2)
  ```

  **Реализация C:** [f16_eq.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_eq.c&lang=ru#line-44)

  Источник: [softfloat.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-164) · [Адаптер LMX: number.lm2:13495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13495) · [f16_eq.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_eq.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_1e5ece3dd9a6085b).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f16_eq_signaling`](../../docs/core_catalog/bindings/number.lm2#L13508)

  **Форма вызова [`f16_eq_signaling`](../../docs/core_catalog/bindings/number.lm2#L13508):**

  ```lm2
  number\float\softfloat\f16_eq_signaling(input_arg1 input_arg2)
  ```

  **Реализация C:** [f16_eq_signaling.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_eq_signaling.c&lang=ru#line-43)

  Источник: [softfloat.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-167) · [Адаптер LMX: number.lm2:13495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13495) · [f16_eq_signaling.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_eq_signaling.c&lang=ru#line-43)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_2cedf6ac2fef4200).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f16_isSignalingNaN`](../../docs/core_catalog/bindings/number.lm2#L13577)

  **Форма вызова [`f16_isSignalingNaN`](../../docs/core_catalog/bindings/number.lm2#L13577):**

  ```lm2
  number\float\softfloat\f16_isSignalingNaN(input_arg1)
  ```

  <a id="worked-capi_eeb4e8e65c25d83e"></a>
  **Пример на LMX · `f16_isSignalingNaN`**

  Сохраним ответ `f16_isSignalingNaN` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches := 0
  native_bool: flag := number\float\softfloat\f16_isSignalingNaN(inputFloat16T1)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация C:** [f16_isSignalingNaN.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_isSignalingNaN.c&lang=ru#line-43)

  Источник: [softfloat.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-170) · [Адаптер LMX: number.lm2:13572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13572) · [f16_isSignalingNaN.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_isSignalingNaN.c&lang=ru#line-43)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_eeb4e8e65c25d83e).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f16_le`](../../docs/core_catalog/bindings/number.lm2#L13514)

  **Форма вызова [`f16_le`](../../docs/core_catalog/bindings/number.lm2#L13514):**

  ```lm2
  number\float\softfloat\f16_le(input_arg1 input_arg2)
  ```

  **Реализация C:** [f16_le.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_le.c&lang=ru#line-43)

  Источник: [softfloat.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-165) · [Адаптер LMX: number.lm2:13495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13495) · [f16_le.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_le.c&lang=ru#line-43)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_53f4e66b4d14c5ec).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f16_le_quiet`](../../docs/core_catalog/bindings/number.lm2#L13520)

  **Форма вызова [`f16_le_quiet`](../../docs/core_catalog/bindings/number.lm2#L13520):**

  ```lm2
  number\float\softfloat\f16_le_quiet(input_arg1 input_arg2)
  ```

  **Реализация C:** [f16_le_quiet.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_le_quiet.c&lang=ru#line-44)

  Источник: [softfloat.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-168) · [Адаптер LMX: number.lm2:13495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13495) · [f16_le_quiet.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_le_quiet.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_c38367ae37aafbb7).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f16_lt`](../../docs/core_catalog/bindings/number.lm2#L13526)

  **Форма вызова [`f16_lt`](../../docs/core_catalog/bindings/number.lm2#L13526):**

  ```lm2
  number\float\softfloat\f16_lt(input_arg1 input_arg2)
  ```

  **Реализация C:** [f16_lt.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_lt.c&lang=ru#line-43)

  Источник: [softfloat.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-166) · [Адаптер LMX: number.lm2:13495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13495) · [f16_lt.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_lt.c&lang=ru#line-43)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_b33be2445b6e9bdc).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f16_lt_quiet`](../../docs/core_catalog/bindings/number.lm2#L13532)

  **Форма вызова [`f16_lt_quiet`](../../docs/core_catalog/bindings/number.lm2#L13532):**

  ```lm2
  number\float\softfloat\f16_lt_quiet(input_arg1 input_arg2)
  ```

  **Реализация C:** [f16_lt_quiet.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_lt_quiet.c&lang=ru#line-44)

  Источник: [softfloat.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-169) · [Адаптер LMX: number.lm2:13495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13495) · [f16_lt_quiet.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_lt_quiet.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_9a47e8520825d2af).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

<a id="family-f32-2"></a>
### Формат binary32

**Аргументы:** `arg1`, `arg2` — Сравниваемые числа; `isSignalingNaN` получает только `arg1`. В `M`-формах оба операнда передаются адресами.

- [`number\float\f32_eq`](../../docs/core_catalog/bindings/number.lm2#L13656)

  **Форма вызова [`f32_eq`](../../docs/core_catalog/bindings/number.lm2#L13656):**

  ```lm2
  number\float\softfloat\f32_eq(input_arg1 input_arg2)
  ```

  **Реализация C:** [f32_eq.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_eq.c&lang=ru#line-44)

  Источник: [softfloat.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-199) · [Адаптер LMX: number.lm2:13649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13649) · [f32_eq.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_eq.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_fd52152f1afd7d6e).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f32_eq_signaling`](../../docs/core_catalog/bindings/number.lm2#L13662)

  **Форма вызова [`f32_eq_signaling`](../../docs/core_catalog/bindings/number.lm2#L13662):**

  ```lm2
  number\float\softfloat\f32_eq_signaling(input_arg1 input_arg2)
  ```

  **Реализация C:** [f32_eq_signaling.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_eq_signaling.c&lang=ru#line-43)

  Источник: [softfloat.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-202) · [Адаптер LMX: number.lm2:13649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13649) · [f32_eq_signaling.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_eq_signaling.c&lang=ru#line-43)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_0de97c8e36c23621).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f32_isSignalingNaN`](../../docs/core_catalog/bindings/number.lm2#L13731)

  **Форма вызова [`f32_isSignalingNaN`](../../docs/core_catalog/bindings/number.lm2#L13731):**

  ```lm2
  number\float\softfloat\f32_isSignalingNaN(input_arg1)
  ```

  <a id="worked-capi_85f75ff6579b686d"></a>
  **Пример на LMX · `f32_isSignalingNaN`**

  Сохраним ответ `f32_isSignalingNaN` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches := 0
  native_bool: flag := number\float\softfloat\f32_isSignalingNaN(inputFloat32T1)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация C:** [f32_isSignalingNaN.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_isSignalingNaN.c&lang=ru#line-43)

  Источник: [softfloat.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-205) · [Адаптер LMX: number.lm2:13726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13726) · [f32_isSignalingNaN.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_isSignalingNaN.c&lang=ru#line-43)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_85f75ff6579b686d).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f32_le`](../../docs/core_catalog/bindings/number.lm2#L13668)

  **Форма вызова [`f32_le`](../../docs/core_catalog/bindings/number.lm2#L13668):**

  ```lm2
  number\float\softfloat\f32_le(input_arg1 input_arg2)
  ```

  **Реализация C:** [f32_le.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_le.c&lang=ru#line-43)

  Источник: [softfloat.h:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-200) · [Адаптер LMX: number.lm2:13649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13649) · [f32_le.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_le.c&lang=ru#line-43)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_7f0c90ad9c95c5e7).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f32_le_quiet`](../../docs/core_catalog/bindings/number.lm2#L13674)

  **Форма вызова [`f32_le_quiet`](../../docs/core_catalog/bindings/number.lm2#L13674):**

  ```lm2
  number\float\softfloat\f32_le_quiet(input_arg1 input_arg2)
  ```

  **Реализация C:** [f32_le_quiet.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_le_quiet.c&lang=ru#line-44)

  Источник: [softfloat.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-203) · [Адаптер LMX: number.lm2:13649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13649) · [f32_le_quiet.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_le_quiet.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_b381e09c412785d5).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f32_lt`](../../docs/core_catalog/bindings/number.lm2#L13680)

  **Форма вызова [`f32_lt`](../../docs/core_catalog/bindings/number.lm2#L13680):**

  ```lm2
  number\float\softfloat\f32_lt(input_arg1 input_arg2)
  ```

  **Реализация C:** [f32_lt.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_lt.c&lang=ru#line-43)

  Источник: [softfloat.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-201) · [Адаптер LMX: number.lm2:13649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13649) · [f32_lt.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_lt.c&lang=ru#line-43)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_514e1c00bc14146b).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f32_lt_quiet`](../../docs/core_catalog/bindings/number.lm2#L13686)

  **Форма вызова [`f32_lt_quiet`](../../docs/core_catalog/bindings/number.lm2#L13686):**

  ```lm2
  number\float\softfloat\f32_lt_quiet(input_arg1 input_arg2)
  ```

  **Реализация C:** [f32_lt_quiet.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_lt_quiet.c&lang=ru#line-44)

  Источник: [softfloat.h:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-204) · [Адаптер LMX: number.lm2:13649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13649) · [f32_lt_quiet.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_lt_quiet.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_afcb79a64d31dccf).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

<a id="example-capi_fd52152f1afd7d6e"></a>
#### Пример на LMX · `f32_eq`

Два числа `float32_t` хранят разные записи нуля, `0x00000000` и `0x80000000`. Сравним их как числа по правилам IEEE 754.

```lm2
SignedZeros:
    number\float\softfloat\float32_t: positive
    number\float\softfloat\float32_t: negative
    return: native_bool
    run:
        return: number\float\softfloat\f32_eq(positive negative)
```

Результат истинен. Знаковый бит различается, но оба значения равны нулю.

[`f32_eq`](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_fd52152f1afd7d6e) · [Исходные данные](../../docs/core_catalog/bindings/numeric_extra_softfloat.help.lm2#L51) · [Проверка вызова](../../docs/core_catalog/bindings/numeric_extra_softfloat.help.lm2#L65)

**Практические примеры**

- [Точное сложение и флаг округления IEEE 754](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#scenario-more_science_ieee_addition_flags)

<a id="family-f64-2"></a>
### Формат binary64

**Аргументы:** `arg1`, `arg2` — Сравниваемые числа; `isSignalingNaN` получает только `arg1`. В `M`-формах оба операнда передаются адресами.

- [`number\float\f64_eq`](../../docs/core_catalog/bindings/number.lm2#L13810)

  **Форма вызова [`f64_eq`](../../docs/core_catalog/bindings/number.lm2#L13810):**

  ```lm2
  number\float\softfloat\f64_eq(input_arg1 input_arg2)
  ```

  **Реализация C:** [f64_eq.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_eq.c&lang=ru#line-44)

  Источник: [softfloat.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-234) · [Адаптер LMX: number.lm2:13803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13803) · [f64_eq.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_eq.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_313bcb4f4ad97903).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f64_eq_signaling`](../../docs/core_catalog/bindings/number.lm2#L13816)

  **Форма вызова [`f64_eq_signaling`](../../docs/core_catalog/bindings/number.lm2#L13816):**

  ```lm2
  number\float\softfloat\f64_eq_signaling(input_arg1 input_arg2)
  ```

  **Реализация C:** [f64_eq_signaling.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_eq_signaling.c&lang=ru#line-43)

  Источник: [softfloat.h:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-237) · [Адаптер LMX: number.lm2:13803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13803) · [f64_eq_signaling.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_eq_signaling.c&lang=ru#line-43)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_74b0c44f609a993c).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f64_isSignalingNaN`](../../docs/core_catalog/bindings/number.lm2#L13885)

  **Форма вызова [`f64_isSignalingNaN`](../../docs/core_catalog/bindings/number.lm2#L13885):**

  ```lm2
  number\float\softfloat\f64_isSignalingNaN(input_arg1)
  ```

  <a id="worked-capi_4e35b65da2f7a2ec"></a>
  **Пример на LMX · `f64_isSignalingNaN`**

  Сохраним ответ `f64_isSignalingNaN` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches := 0
  native_bool: flag := number\float\softfloat\f64_isSignalingNaN(inputFloat64T1)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация C:** [f64_isSignalingNaN.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_isSignalingNaN.c&lang=ru#line-43)

  Источник: [softfloat.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-240) · [Адаптер LMX: number.lm2:13880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13880) · [f64_isSignalingNaN.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_isSignalingNaN.c&lang=ru#line-43)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_4e35b65da2f7a2ec).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f64_le`](../../docs/core_catalog/bindings/number.lm2#L13822)

  **Форма вызова [`f64_le`](../../docs/core_catalog/bindings/number.lm2#L13822):**

  ```lm2
  number\float\softfloat\f64_le(input_arg1 input_arg2)
  ```

  **Реализация C:** [f64_le.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_le.c&lang=ru#line-43)

  Источник: [softfloat.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-235) · [Адаптер LMX: number.lm2:13803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13803) · [f64_le.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_le.c&lang=ru#line-43)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_f724c59f96d68642).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f64_le_quiet`](../../docs/core_catalog/bindings/number.lm2#L13828)

  **Форма вызова [`f64_le_quiet`](../../docs/core_catalog/bindings/number.lm2#L13828):**

  ```lm2
  number\float\softfloat\f64_le_quiet(input_arg1 input_arg2)
  ```

  **Реализация C:** [f64_le_quiet.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_le_quiet.c&lang=ru#line-44)

  Источник: [softfloat.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-238) · [Адаптер LMX: number.lm2:13803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13803) · [f64_le_quiet.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_le_quiet.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_7989ee3a62904c78).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f64_lt`](../../docs/core_catalog/bindings/number.lm2#L13834)

  **Форма вызова [`f64_lt`](../../docs/core_catalog/bindings/number.lm2#L13834):**

  ```lm2
  number\float\softfloat\f64_lt(input_arg1 input_arg2)
  ```

  **Реализация C:** [f64_lt.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_lt.c&lang=ru#line-43)

  Источник: [softfloat.h:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-236) · [Адаптер LMX: number.lm2:13803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13803) · [f64_lt.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_lt.c&lang=ru#line-43)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_3fa1483a4dbf58de).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f64_lt_quiet`](../../docs/core_catalog/bindings/number.lm2#L13840)

  **Форма вызова [`f64_lt_quiet`](../../docs/core_catalog/bindings/number.lm2#L13840):**

  ```lm2
  number\float\softfloat\f64_lt_quiet(input_arg1 input_arg2)
  ```

  **Реализация C:** [f64_lt_quiet.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_lt_quiet.c&lang=ru#line-44)

  Источник: [softfloat.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-239) · [Адаптер LMX: number.lm2:13803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13803) · [f64_lt_quiet.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_lt_quiet.c&lang=ru#line-44)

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

- [`number\float\extF80M_add`](../../docs/core_catalog/bindings/number.lm2#L14700)

  **Форма вызова [`extF80M_add`](../../docs/core_catalog/bindings/number.lm2#L14700):**

  ```lm2
  number\float\softfloat\extF80M_add(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C — варианты исходников:** [extF80M_add.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_add.c&lang=ru#line-45) · [extF80M_add.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_add.c&lang=ru#line-86)

  Источник: [softfloat.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-294) · [Адаптер LMX: number.lm2:14692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14692) · [extF80M_add.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_add.c&lang=ru#line-45)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_94277bf8aba65950).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80M_div`](../../docs/core_catalog/bindings/number.lm2#L14707)

  **Форма вызова [`extF80M_div`](../../docs/core_catalog/bindings/number.lm2#L14707):**

  ```lm2
  number\float\softfloat\extF80M_div(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C — варианты исходников:** [extF80M_div.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_div.c&lang=ru#line-47) · [extF80M_div.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_div.c&lang=ru#line-58)

  Источник: [softfloat.h:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-297) · [Адаптер LMX: number.lm2:14692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14692) · [extF80M_div.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_div.c&lang=ru#line-47)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_db92bdb30b64849a).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80M_mul`](../../docs/core_catalog/bindings/number.lm2#L14714)

  **Форма вызова [`extF80M_mul`](../../docs/core_catalog/bindings/number.lm2#L14714):**

  ```lm2
  number\float\softfloat\extF80M_mul(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C — варианты исходников:** [extF80M_mul.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_mul.c&lang=ru#line-47) · [extF80M_mul.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_mul.c&lang=ru#line-58)

  Источник: [softfloat.h:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-296) · [Адаптер LMX: number.lm2:14692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14692) · [extF80M_mul.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_mul.c&lang=ru#line-47)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_56152a505740c0f5).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80M_rem`](../../docs/core_catalog/bindings/number.lm2#L14721)

  **Форма вызова [`extF80M_rem`](../../docs/core_catalog/bindings/number.lm2#L14721):**

  ```lm2
  number\float\softfloat\extF80M_rem(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C — варианты исходников:** [extF80M_rem.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_rem.c&lang=ru#line-47) · [extF80M_rem.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_rem.c&lang=ru#line-58)

  Источник: [softfloat.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-298) · [Адаптер LMX: number.lm2:14692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14692) · [extF80M_rem.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_rem.c&lang=ru#line-47)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_60d73e88105d0653).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80M_sub`](../../docs/core_catalog/bindings/number.lm2#L14728)

  **Форма вызова [`extF80M_sub`](../../docs/core_catalog/bindings/number.lm2#L14728):**

  ```lm2
  number\float\softfloat\extF80M_sub(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C — варианты исходников:** [extF80M_sub.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_sub.c&lang=ru#line-45) · [extF80M_sub.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_sub.c&lang=ru#line-86)

  Источник: [softfloat.h:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-295) · [Адаптер LMX: number.lm2:14692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14692) · [extF80M_sub.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_sub.c&lang=ru#line-45)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_f4e8658ddc100e61).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80_add`](../../docs/core_catalog/bindings/number.lm2#L13159)

  **Форма вызова [`extF80_add`](../../docs/core_catalog/bindings/number.lm2#L13159):**

  ```lm2
  number\float\softfloat\extF80_add(input_arg1 input_arg2)
  ```

  <a id="worked-capi_2c57de8a60a96b38"></a>
  **Пример на LMX · `extF80_add`**

  Соберём входные данные для `extF80_add` в одном описании метода.

  ```lm2
  ReadExtF80Add:
      number\float\softfloat\extFloat80_t: inputExtFloat80T1
      number\float\softfloat\extFloat80_t: inputExtFloat80T2
      return: number\float\softfloat\extFloat80_t
      run:
          return: number\float\softfloat\extF80_add(inputExtFloat80T1 inputExtFloat80T2)
  ```

  При вызове `run` получим значение типа `extFloat80_t`. Его можно передать следующему методу с таким же типом входа.

  **Реализация C:** [extF80_add.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_add.c&lang=ru#line-43)

  Источник: [softfloat.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-265) · [Адаптер LMX: number.lm2:13152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13152) · [extF80_add.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_add.c&lang=ru#line-43)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_2c57de8a60a96b38).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80_div`](../../docs/core_catalog/bindings/number.lm2#L13165)

  **Форма вызова [`extF80_div`](../../docs/core_catalog/bindings/number.lm2#L13165):**

  ```lm2
  number\float\softfloat\extF80_div(input_arg1 input_arg2)
  ```

  **Реализация C:** [extF80_div.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_div.c&lang=ru#line-44)

  Источник: [softfloat.h:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-268) · [Адаптер LMX: number.lm2:13152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13152) · [extF80_div.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_div.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_02c7fee9df80acbe).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80_mul`](../../docs/core_catalog/bindings/number.lm2#L13171)

  **Форма вызова [`extF80_mul`](../../docs/core_catalog/bindings/number.lm2#L13171):**

  ```lm2
  number\float\softfloat\extF80_mul(input_arg1 input_arg2)
  ```

  **Реализация C:** [extF80_mul.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_mul.c&lang=ru#line-44)

  Источник: [softfloat.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-267) · [Адаптер LMX: number.lm2:13152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13152) · [extF80_mul.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_mul.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_bbdda61bdb64d6aa).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80_rem`](../../docs/core_catalog/bindings/number.lm2#L13177)

  **Форма вызова [`extF80_rem`](../../docs/core_catalog/bindings/number.lm2#L13177):**

  ```lm2
  number\float\softfloat\extF80_rem(input_arg1 input_arg2)
  ```

  **Реализация C:** [extF80_rem.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_rem.c&lang=ru#line-44)

  Источник: [softfloat.h:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-269) · [Адаптер LMX: number.lm2:13152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13152) · [extF80_rem.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_rem.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_32b5b9b54c923e1c).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80_sub`](../../docs/core_catalog/bindings/number.lm2#L13183)

  **Форма вызова [`extF80_sub`](../../docs/core_catalog/bindings/number.lm2#L13183):**

  ```lm2
  number\float\softfloat\extF80_sub(input_arg1 input_arg2)
  ```

  **Реализация C:** [extF80_sub.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_sub.c&lang=ru#line-43)

  Источник: [softfloat.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-266) · [Адаптер LMX: number.lm2:13152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13152) · [extF80_sub.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_sub.c&lang=ru#line-43)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_e45a72ced8c7af0f).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

<a id="family-f128-3"></a>
### Формат binary128

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1`, `arg2` | Первый и второй операнды. В `M`-формах передаются адреса их представлений. |
| `arg3`, `arg4` | В обычном `mulAdd` `arg3` — третье слагаемое. В `M_add/sub/mul/div/rem` `arg3` — результат; в `M_mulAdd` третье значение — `arg3`, результат — `arg4`. |

- [`number\float\f128M_add`](../../docs/core_catalog/bindings/number.lm2#L14891)

  **Форма вызова [`f128M_add`](../../docs/core_catalog/bindings/number.lm2#L14891):**

  ```lm2
  number\float\softfloat\f128M_add(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C — варианты исходников:** [f128M_add.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_add.c&lang=ru#line-46) · [f128M_add.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_add.c&lang=ru#line-84)

  Источник: [softfloat.h:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-353) · [Адаптер LMX: number.lm2:14883](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14883) · [f128M_add.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_add.c&lang=ru#line-46)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_4a5d22ceae5fac7e).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128M_div`](../../docs/core_catalog/bindings/number.lm2#L14898)

  **Форма вызова [`f128M_div`](../../docs/core_catalog/bindings/number.lm2#L14898):**

  ```lm2
  number\float\softfloat\f128M_div(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C — варианты исходников:** [f128M_div.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_div.c&lang=ru#line-47) · [f128M_div.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_div.c&lang=ru#line-57)

  Источник: [softfloat.h:360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-360) · [Адаптер LMX: number.lm2:14883](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14883) · [f128M_div.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_div.c&lang=ru#line-47)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_27187426189e1c3d).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128M_mul`](../../docs/core_catalog/bindings/number.lm2#L14905)

  **Форма вызова [`f128M_mul`](../../docs/core_catalog/bindings/number.lm2#L14905):**

  ```lm2
  number\float\softfloat\f128M_mul(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C — варианты исходников:** [f128M_mul.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_mul.c&lang=ru#line-47) · [f128M_mul.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_mul.c&lang=ru#line-57)

  Источник: [softfloat.h:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-355) · [Адаптер LMX: number.lm2:14883](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14883) · [f128M_mul.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_mul.c&lang=ru#line-47)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_388180e5480360b7).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128M_mulAdd`](../../docs/core_catalog/bindings/number.lm2#L14878)

  **Форма вызова [`f128M_mulAdd`](../../docs/core_catalog/bindings/number.lm2#L14878):**

  ```lm2
  number\float\softfloat\f128M_mulAdd(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C — варианты исходников:** [f128M_mulAdd.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_mulAdd.c&lang=ru#line-45) · [f128M_mulAdd.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_mulAdd.c&lang=ru#line-73)

  Источник: [softfloat.h:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-357) · [Адаптер LMX: number.lm2:14868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14868) · [f128M_mulAdd.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_mulAdd.c&lang=ru#line-45)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_64d66187fe2ef2b8).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128M_rem`](../../docs/core_catalog/bindings/number.lm2#L14912)

  **Форма вызова [`f128M_rem`](../../docs/core_catalog/bindings/number.lm2#L14912):**

  ```lm2
  number\float\softfloat\f128M_rem(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C — варианты исходников:** [f128M_rem.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_rem.c&lang=ru#line-47) · [f128M_rem.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_rem.c&lang=ru#line-57)

  Источник: [softfloat.h:361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-361) · [Адаптер LMX: number.lm2:14883](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14883) · [f128M_rem.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_rem.c&lang=ru#line-47)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_cd5109b49ce58b90).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128M_sub`](../../docs/core_catalog/bindings/number.lm2#L14919)

  **Форма вызова [`f128M_sub`](../../docs/core_catalog/bindings/number.lm2#L14919):**

  ```lm2
  number\float\softfloat\f128M_sub(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C — варианты исходников:** [f128M_sub.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_sub.c&lang=ru#line-46) · [f128M_sub.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_sub.c&lang=ru#line-84)

  Источник: [softfloat.h:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-354) · [Адаптер LMX: number.lm2:14883](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14883) · [f128M_sub.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_sub.c&lang=ru#line-46)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_2e028c130dffa245).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128_add`](../../docs/core_catalog/bindings/number.lm2#L13300)

  **Форма вызова [`f128_add`](../../docs/core_catalog/bindings/number.lm2#L13300):**

  ```lm2
  number\float\softfloat\f128_add(input_arg1 input_arg2)
  ```

  <a id="worked-capi_e70e656bfc1fd2cc"></a>
  **Пример на LMX · `f128_add`**

  Соберём входные данные для `f128_add` в одном описании метода.

  ```lm2
  ReadF128Add:
      number\float\softfloat\float128_t: inputFloat128T1
      number\float\softfloat\float128_t: inputFloat128T2
      return: number\float\softfloat\float128_t
      run:
          return: number\float\softfloat\f128_add(inputFloat128T1 inputFloat128T2)
  ```

  При вызове `run` получим значение типа `float128_t`. Его можно передать следующему методу с таким же типом входа.

  **Реализация C:** [f128_add.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_add.c&lang=ru#line-43)

  Источник: [softfloat.h:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-325) · [Адаптер LMX: number.lm2:13293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13293) · [f128_add.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_add.c&lang=ru#line-43)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_e70e656bfc1fd2cc).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128_div`](../../docs/core_catalog/bindings/number.lm2#L13306)

  **Форма вызова [`f128_div`](../../docs/core_catalog/bindings/number.lm2#L13306):**

  ```lm2
  number\float\softfloat\f128_div(input_arg1 input_arg2)
  ```

  **Реализация C:** [f128_div.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_div.c&lang=ru#line-44)

  Источник: [softfloat.h:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-329) · [Адаптер LMX: number.lm2:13293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13293) · [f128_div.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_div.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_1157ef3729ce03f4).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128_mul`](../../docs/core_catalog/bindings/number.lm2#L13312)

  **Форма вызова [`f128_mul`](../../docs/core_catalog/bindings/number.lm2#L13312):**

  ```lm2
  number\float\softfloat\f128_mul(input_arg1 input_arg2)
  ```

  **Реализация C:** [f128_mul.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_mul.c&lang=ru#line-44)

  Источник: [softfloat.h:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-327) · [Адаптер LMX: number.lm2:13293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13293) · [f128_mul.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_mul.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_bf405d39bea7a8d2).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128_mulAdd`](../../docs/core_catalog/bindings/number.lm2#L13337)

  **Форма вызова [`f128_mulAdd`](../../docs/core_catalog/bindings/number.lm2#L13337):**

  ```lm2
  number\float\softfloat\f128_mulAdd(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [f128_mulAdd.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_mulAdd.c&lang=ru#line-42)

  Источник: [softfloat.h:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-328) · [Адаптер LMX: number.lm2:13328](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13328) · [f128_mulAdd.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_mulAdd.c&lang=ru#line-42)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_73c59907436a802e).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128_rem`](../../docs/core_catalog/bindings/number.lm2#L13318)

  **Форма вызова [`f128_rem`](../../docs/core_catalog/bindings/number.lm2#L13318):**

  ```lm2
  number\float\softfloat\f128_rem(input_arg1 input_arg2)
  ```

  **Реализация C:** [f128_rem.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_rem.c&lang=ru#line-44)

  Источник: [softfloat.h:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-330) · [Адаптер LMX: number.lm2:13293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13293) · [f128_rem.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_rem.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_38b5224be755b261).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128_sub`](../../docs/core_catalog/bindings/number.lm2#L13324)

  **Форма вызова [`f128_sub`](../../docs/core_catalog/bindings/number.lm2#L13324):**

  ```lm2
  number\float\softfloat\f128_sub(input_arg1 input_arg2)
  ```

  **Реализация C:** [f128_sub.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_sub.c&lang=ru#line-43)

  Источник: [softfloat.h:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-326) · [Адаптер LMX: number.lm2:13293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13293) · [f128_sub.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_sub.c&lang=ru#line-43)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_49b20d79936d47eb).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

<a id="family-f16-3"></a>
### 16-битные представления

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1`, `arg2` | Первый и второй операнды. В `M`-формах передаются адреса их представлений. |
| `arg3` | В обычном `mulAdd` `arg3` — третье слагаемое. В `M_add/sub/mul/div/rem` `arg3` — результат; в `M_mulAdd` третье значение — `arg3`, результат — `arg4`. |

- [`number\float\f16_add`](../../docs/core_catalog/bindings/number.lm2#L13454)

  **Форма вызова [`f16_add`](../../docs/core_catalog/bindings/number.lm2#L13454):**

  ```lm2
  number\float\softfloat\f16_add(input_arg1 input_arg2)
  ```

  <a id="worked-capi_5480714c999883ca"></a>
  **Пример на LMX · `f16_add`**

  Соберём входные данные для `f16_add` в одном описании метода.

  ```lm2
  ReadF16Add:
      number\float\softfloat\float16_t: inputFloat16T1
      number\float\softfloat\float16_t: inputFloat16T2
      return: number\float\softfloat\float16_t
      run:
          return: number\float\softfloat\f16_add(inputFloat16T1 inputFloat16T2)
  ```

  При вызове `run` получим значение типа `float16_t`. Его можно передать следующему методу с таким же типом входа.

  **Реализация C:** [f16_add.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_add.c&lang=ru#line-43)

  Источник: [softfloat.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-157) · [Адаптер LMX: number.lm2:13447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13447) · [f16_add.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_add.c&lang=ru#line-43)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_5480714c999883ca).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f16_div`](../../docs/core_catalog/bindings/number.lm2#L13460)

  **Форма вызова [`f16_div`](../../docs/core_catalog/bindings/number.lm2#L13460):**

  ```lm2
  number\float\softfloat\f16_div(input_arg1 input_arg2)
  ```

  **Реализация C:** [f16_div.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_div.c&lang=ru#line-47)

  Источник: [softfloat.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-161) · [Адаптер LMX: number.lm2:13447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13447) · [f16_div.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_div.c&lang=ru#line-47)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_5d3c905956ae4dcc).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f16_mul`](../../docs/core_catalog/bindings/number.lm2#L13466)

  **Форма вызова [`f16_mul`](../../docs/core_catalog/bindings/number.lm2#L13466):**

  ```lm2
  number\float\softfloat\f16_mul(input_arg1 input_arg2)
  ```

  **Реализация C:** [f16_mul.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_mul.c&lang=ru#line-44)

  Источник: [softfloat.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-159) · [Адаптер LMX: number.lm2:13447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13447) · [f16_mul.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_mul.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_840d3e110aae4c0b).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f16_mulAdd`](../../docs/core_catalog/bindings/number.lm2#L13491)

  **Форма вызова [`f16_mulAdd`](../../docs/core_catalog/bindings/number.lm2#L13491):**

  ```lm2
  number\float\softfloat\f16_mulAdd(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [f16_mulAdd.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_mulAdd.c&lang=ru#line-42)

  Источник: [softfloat.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-160) · [Адаптер LMX: number.lm2:13482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13482) · [f16_mulAdd.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_mulAdd.c&lang=ru#line-42)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_644e0c15c30540a4).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f16_rem`](../../docs/core_catalog/bindings/number.lm2#L13472)

  **Форма вызова [`f16_rem`](../../docs/core_catalog/bindings/number.lm2#L13472):**

  ```lm2
  number\float\softfloat\f16_rem(input_arg1 input_arg2)
  ```

  **Реализация C:** [f16_rem.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_rem.c&lang=ru#line-44)

  Источник: [softfloat.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-162) · [Адаптер LMX: number.lm2:13447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13447) · [f16_rem.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_rem.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_432477f7a1b7ed24).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f16_sub`](../../docs/core_catalog/bindings/number.lm2#L13478)

  **Форма вызова [`f16_sub`](../../docs/core_catalog/bindings/number.lm2#L13478):**

  ```lm2
  number\float\softfloat\f16_sub(input_arg1 input_arg2)
  ```

  **Реализация C:** [f16_sub.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_sub.c&lang=ru#line-43)

  Источник: [softfloat.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-158) · [Адаптер LMX: number.lm2:13447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13447) · [f16_sub.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_sub.c&lang=ru#line-43)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_eedc30f6086699d9).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

<a id="family-f32-3"></a>
### Формат binary32

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1`, `arg2` | Первый и второй операнды. В `M`-формах передаются адреса их представлений. |
| `arg3` | В обычном `mulAdd` `arg3` — третье слагаемое. В `M_add/sub/mul/div/rem` `arg3` — результат; в `M_mulAdd` третье значение — `arg3`, результат — `arg4`. |

- [`number\float\f32_add`](../../docs/core_catalog/bindings/number.lm2#L13608)

  **Форма вызова [`f32_add`](../../docs/core_catalog/bindings/number.lm2#L13608):**

  ```lm2
  number\float\softfloat\f32_add(input_arg1 input_arg2)
  ```

  <a id="worked-capi_1c243ee297004c7e"></a>
  **Пример на LMX · `f32_add`**

  Соберём входные данные для `f32_add` в одном описании метода.

  ```lm2
  ReadF32Add:
      number\float\softfloat\float32_t: inputFloat32T1
      number\float\softfloat\float32_t: inputFloat32T2
      return: number\float\softfloat\float32_t
      run:
          return: number\float\softfloat\f32_add(inputFloat32T1 inputFloat32T2)
  ```

  При вызове `run` получим значение типа `float32_t`. Его можно передать следующему методу с таким же типом входа.

  **Реализация C:** [f32_add.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_add.c&lang=ru#line-43)

  Источник: [softfloat.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-192) · [Адаптер LMX: number.lm2:13601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13601) · [f32_add.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_add.c&lang=ru#line-43)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_1c243ee297004c7e).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f32_div`](../../docs/core_catalog/bindings/number.lm2#L13614)

  **Форма вызова [`f32_div`](../../docs/core_catalog/bindings/number.lm2#L13614):**

  ```lm2
  number\float\softfloat\f32_div(input_arg1 input_arg2)
  ```

  **Реализация C:** [f32_div.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_div.c&lang=ru#line-44)

  Источник: [softfloat.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-196) · [Адаптер LMX: number.lm2:13601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13601) · [f32_div.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_div.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_906bc918952e7d7c).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f32_mul`](../../docs/core_catalog/bindings/number.lm2#L13620)

  **Форма вызова [`f32_mul`](../../docs/core_catalog/bindings/number.lm2#L13620):**

  ```lm2
  number\float\softfloat\f32_mul(input_arg1 input_arg2)
  ```

  **Реализация C:** [f32_mul.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_mul.c&lang=ru#line-44)

  Источник: [softfloat.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-194) · [Адаптер LMX: number.lm2:13601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13601) · [f32_mul.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_mul.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_6610eaaa4e6c7374).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f32_mulAdd`](../../docs/core_catalog/bindings/number.lm2#L13645)

  **Форма вызова [`f32_mulAdd`](../../docs/core_catalog/bindings/number.lm2#L13645):**

  ```lm2
  number\float\softfloat\f32_mulAdd(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [f32_mulAdd.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_mulAdd.c&lang=ru#line-42)

  Источник: [softfloat.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-195) · [Адаптер LMX: number.lm2:13636](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13636) · [f32_mulAdd.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_mulAdd.c&lang=ru#line-42)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_134c0c119f596a27).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f32_rem`](../../docs/core_catalog/bindings/number.lm2#L13626)

  **Форма вызова [`f32_rem`](../../docs/core_catalog/bindings/number.lm2#L13626):**

  ```lm2
  number\float\softfloat\f32_rem(input_arg1 input_arg2)
  ```

  **Реализация C:** [f32_rem.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_rem.c&lang=ru#line-44)

  Источник: [softfloat.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-197) · [Адаптер LMX: number.lm2:13601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13601) · [f32_rem.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_rem.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_38a8e6fe8acdfb48).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f32_sub`](../../docs/core_catalog/bindings/number.lm2#L13632)

  **Форма вызова [`f32_sub`](../../docs/core_catalog/bindings/number.lm2#L13632):**

  ```lm2
  number\float\softfloat\f32_sub(input_arg1 input_arg2)
  ```

  **Реализация C:** [f32_sub.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_sub.c&lang=ru#line-43)

  Источник: [softfloat.h:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-193) · [Адаптер LMX: number.lm2:13601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13601) · [f32_sub.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_sub.c&lang=ru#line-43)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_59569f001979613b).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

<a id="family-f64-3"></a>
### Формат binary64

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1`, `arg2` | Первый и второй операнды. В `M`-формах передаются адреса их представлений. |
| `arg3` | В обычном `mulAdd` `arg3` — третье слагаемое. В `M_add/sub/mul/div/rem` `arg3` — результат; в `M_mulAdd` третье значение — `arg3`, результат — `arg4`. |

- [`number\float\f64_add`](../../docs/core_catalog/bindings/number.lm2#L13762)

  **Форма вызова [`f64_add`](../../docs/core_catalog/bindings/number.lm2#L13762):**

  ```lm2
  number\float\softfloat\f64_add(input_arg1 input_arg2)
  ```

  <a id="worked-capi_6be15be8fda95332"></a>
  **Пример на LMX · `f64_add`**

  Соберём входные данные для `f64_add` в одном описании метода.

  ```lm2
  ReadF64Add:
      number\float\softfloat\float64_t: inputFloat64T1
      number\float\softfloat\float64_t: inputFloat64T2
      return: number\float\softfloat\float64_t
      run:
          return: number\float\softfloat\f64_add(inputFloat64T1 inputFloat64T2)
  ```

  При вызове `run` получим значение типа `float64_t`. Его можно передать следующему методу с таким же типом входа.

  **Реализация C:** [f64_add.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_add.c&lang=ru#line-43)

  Источник: [softfloat.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-227) · [Адаптер LMX: number.lm2:13755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13755) · [f64_add.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_add.c&lang=ru#line-43)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_6be15be8fda95332).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

  <a id="scenario-more_science_ieee_addition_flags"></a>
  **Точное сложение и флаг округления IEEE 754**

  Сложим 1.5 и 2.25 в программном формате binary64. Затем сложим 1 и 2⁻⁵³ при округлении к ближайшему чётному: это ровно середина между соседними числами.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/numeric_extra_softfloat.lm2"

  IeeeAdditionFlags:
      return: int
      run:
          uint_fast8_t: old_mode := SoftFloatNative\roundingMode()
          uint_fast8_t: old_flags := SoftFloatNative\exceptionFlags()
          SoftFloatNative\setRoundingMode(SoftFloatNative\roundToNearestEven())
          SoftFloatNative\setExceptionFlags(0)
          number\float\softfloat\float64_t: a
          number\float\softfloat\float64_t: b
          a\v := 0x3ff8000000000000
          b\v := 0x4002000000000000
          number\float\softfloat\float64_t: sum := number\float\f64_add(a b)
          Standard\assert(sum\v = 0x400e000000000000 && SoftFloatNative\exceptionFlags() = 0)
          a\v := 0x3ff0000000000000
          b\v := 0x3ca0000000000000
          sum := number\float\f64_add(a b)
          Standard\assert(sum\v = a\v && SoftFloatNative\exceptionFlags() = SoftFloatNative\inexactFlag())
          SoftFloatNative\setRoundingMode(old_mode)
          SoftFloatNative\setExceptionFlags(old_flags)
          Standard\puts("binary64: 1.5 + 2.25 = 3.75; 1 + 2^-53 rounds to 1 with Inexact")
          return: 0
  ```

  Первое сложение даёт 3.75 без исключений. Второе округляется к 1 и устанавливает флаг Inexact; прежние режим и флаги восстанавливаются.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_ieee_addition_flags.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_ieee_addition_flags.lm3&lang=ru&ref=main#line-1)

- [`number\float\f64_div`](../../docs/core_catalog/bindings/number.lm2#L13768)

  **Форма вызова [`f64_div`](../../docs/core_catalog/bindings/number.lm2#L13768):**

  ```lm2
  number\float\softfloat\f64_div(input_arg1 input_arg2)
  ```

  **Реализация C:** [f64_div.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_div.c&lang=ru#line-44)

  Источник: [softfloat.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-231) · [Адаптер LMX: number.lm2:13755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13755) · [f64_div.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_div.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_d4957181f28596f8).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f64_mul`](../../docs/core_catalog/bindings/number.lm2#L13774)

  **Форма вызова [`f64_mul`](../../docs/core_catalog/bindings/number.lm2#L13774):**

  ```lm2
  number\float\softfloat\f64_mul(input_arg1 input_arg2)
  ```

  **Реализация C:** [f64_mul.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_mul.c&lang=ru#line-44)

  Источник: [softfloat.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-229) · [Адаптер LMX: number.lm2:13755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13755) · [f64_mul.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_mul.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_9420b1b8c354b179).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f64_mulAdd`](../../docs/core_catalog/bindings/number.lm2#L13799)

  **Форма вызова [`f64_mulAdd`](../../docs/core_catalog/bindings/number.lm2#L13799):**

  ```lm2
  number\float\softfloat\f64_mulAdd(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [f64_mulAdd.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_mulAdd.c&lang=ru#line-42)

  Источник: [softfloat.h:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-230) · [Адаптер LMX: number.lm2:13790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13790) · [f64_mulAdd.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_mulAdd.c&lang=ru#line-42)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_d1e7aa96cf23a65d).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f64_rem`](../../docs/core_catalog/bindings/number.lm2#L13780)

  **Форма вызова [`f64_rem`](../../docs/core_catalog/bindings/number.lm2#L13780):**

  ```lm2
  number\float\softfloat\f64_rem(input_arg1 input_arg2)
  ```

  **Реализация C:** [f64_rem.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_rem.c&lang=ru#line-44)

  Источник: [softfloat.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-232) · [Адаптер LMX: number.lm2:13755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13755) · [f64_rem.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_rem.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_8aa8e33ed3f113fd).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f64_sub`](../../docs/core_catalog/bindings/number.lm2#L13786)

  **Форма вызова [`f64_sub`](../../docs/core_catalog/bindings/number.lm2#L13786):**

  ```lm2
  number\float\softfloat\f64_sub(input_arg1 input_arg2)
  ```

  **Реализация C:** [f64_sub.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_sub.c&lang=ru#line-43)

  Источник: [softfloat.h:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-228) · [Адаптер LMX: number.lm2:13755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13755) · [f64_sub.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_sub.c&lang=ru#line-43)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_1b5a96a2a6076c40).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

<a id="purpose-transcendental"></a>
## Степени, корни и специальные функции

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1` | Число, из которого вычисляется квадратный корень. |
| `arg2` | Выходное представление в `extF80M_sqrt` и `f128M_sqrt`; остальные формы возвращают число значением. |

- [`number\float\extF80M_sqrt`](../../docs/core_catalog/bindings/number.lm2#L14739)

  **Форма вызова [`extF80M_sqrt`](../../docs/core_catalog/bindings/number.lm2#L14739):**

  ```lm2
  number\float\softfloat\extF80M_sqrt(input_arg1 input_arg2)
  ```

  **Реализация C — варианты исходников:** [extF80M_sqrt.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_sqrt.c&lang=ru#line-46) · [extF80M_sqrt.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_sqrt.c&lang=ru#line-55)

  Источник: [softfloat.h:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-299) · [Адаптер LMX: number.lm2:14733](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14733) · [extF80M_sqrt.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_sqrt.c&lang=ru#line-46)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_6e187ecc809b35af).

  **По теме:** [DevDocs: sqrt (связанная операция C)](https://devdocs.io/c/numeric/math/sqrt) · [Википедия: Корень (математика)](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D0%B5%D0%BD%D1%8C_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\extF80_sqrt`](../../docs/core_catalog/bindings/number.lm2#L13148)

  **Форма вызова [`extF80_sqrt`](../../docs/core_catalog/bindings/number.lm2#L13148):**

  ```lm2
  number\float\softfloat\extF80_sqrt(input_arg1)
  ```

  **Реализация C:** [extF80_sqrt.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_sqrt.c&lang=ru#line-44)

  Источник: [softfloat.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-270) · [Адаптер LMX: number.lm2:13143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13143) · [extF80_sqrt.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_sqrt.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_60b84e9cfac9b587).

  **По теме:** [DevDocs: sqrt (связанная операция C)](https://devdocs.io/c/numeric/math/sqrt) · [Википедия: Корень (математика)](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D0%B5%D0%BD%D1%8C_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128M_sqrt`](../../docs/core_catalog/bindings/number.lm2#L14941)

  **Форма вызова [`f128M_sqrt`](../../docs/core_catalog/bindings/number.lm2#L14941):**

  ```lm2
  number\float\softfloat\f128M_sqrt(input_arg1 input_arg2)
  ```

  **Реализация C — варианты исходников:** [f128M_sqrt.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_sqrt.c&lang=ru#line-46) · [f128M_sqrt.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_sqrt.c&lang=ru#line-55)

  Источник: [softfloat.h:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-362) · [Адаптер LMX: number.lm2:14935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14935) · [f128M_sqrt.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_sqrt.c&lang=ru#line-46)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_c9458016fc81db43).

  **По теме:** [DevDocs: sqrt (связанная операция C)](https://devdocs.io/c/numeric/math/sqrt) · [Википедия: Корень (математика)](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D0%B5%D0%BD%D1%8C_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f128_sqrt`](../../docs/core_catalog/bindings/number.lm2#L13289)

  **Форма вызова [`f128_sqrt`](../../docs/core_catalog/bindings/number.lm2#L13289):**

  ```lm2
  number\float\softfloat\f128_sqrt(input_arg1)
  ```

  **Реализация C:** [f128_sqrt.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_sqrt.c&lang=ru#line-44)

  Источник: [softfloat.h:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-331) · [Адаптер LMX: number.lm2:13284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13284) · [f128_sqrt.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_sqrt.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_5ff6f7af24468277).

  **По теме:** [DevDocs: sqrt (связанная операция C)](https://devdocs.io/c/numeric/math/sqrt) · [Википедия: Корень (математика)](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D0%B5%D0%BD%D1%8C_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f16_sqrt`](../../docs/core_catalog/bindings/number.lm2#L13443)

  **Форма вызова [`f16_sqrt`](../../docs/core_catalog/bindings/number.lm2#L13443):**

  ```lm2
  number\float\softfloat\f16_sqrt(input_arg1)
  ```

  <a id="worked-capi_6c9d879d129b7849"></a>
  **Пример на LMX · `f16_sqrt`**

  Соберём входные данные для `f16_sqrt` в одном описании метода.

  ```lm2
  ReadF16Sqrt:
      number\float\softfloat\float16_t: inputFloat16T1
      return: number\float\softfloat\float16_t
      run:
          return: number\float\softfloat\f16_sqrt(inputFloat16T1)
  ```

  При вызове `run` получим значение типа `float16_t`. Его можно передать следующему методу с таким же типом входа.

  **Реализация C:** [f16_sqrt.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_sqrt.c&lang=ru#line-47)

  Источник: [softfloat.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-163) · [Адаптер LMX: number.lm2:13438](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13438) · [f16_sqrt.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_sqrt.c&lang=ru#line-47)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_6c9d879d129b7849).

  **По теме:** [DevDocs: sqrt (связанная операция C)](https://devdocs.io/c/numeric/math/sqrt) · [Википедия: Корень (математика)](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D0%B5%D0%BD%D1%8C_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f32_sqrt`](../../docs/core_catalog/bindings/number.lm2#L13597)

  **Форма вызова [`f32_sqrt`](../../docs/core_catalog/bindings/number.lm2#L13597):**

  ```lm2
  number\float\softfloat\f32_sqrt(input_arg1)
  ```

  **Реализация C:** [f32_sqrt.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_sqrt.c&lang=ru#line-44)

  Источник: [softfloat.h:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-198) · [Адаптер LMX: number.lm2:13592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13592) · [f32_sqrt.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_sqrt.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_da15f789be9e1d22).

  **По теме:** [DevDocs: sqrt (связанная операция C)](https://devdocs.io/c/numeric/math/sqrt) · [Википедия: Корень (математика)](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D0%B5%D0%BD%D1%8C_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

- [`number\float\f64_sqrt`](../../docs/core_catalog/bindings/number.lm2#L13751)

  **Форма вызова [`f64_sqrt`](../../docs/core_catalog/bindings/number.lm2#L13751):**

  ```lm2
  number\float\softfloat\f64_sqrt(input_arg1)
  ```

  **Реализация C:** [f64_sqrt.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_sqrt.c&lang=ru#line-44)

  Источник: [softfloat.h:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-233) · [Адаптер LMX: number.lm2:13746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13746) · [f64_sqrt.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_sqrt.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_f43747a304a4ec1f).

  **По теме:** [DevDocs: sqrt (связанная операция C)](https://devdocs.io/c/numeric/math/sqrt) · [Википедия: Корень (математика)](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D0%B5%D0%BD%D1%8C_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

<a id="purpose-context"></a>
## Контексты, память и диагностика

**Аргументы:** `arg1` — Битовая маска флагов IEEE 754, добавляемая к текущему состоянию SoftFloat.

- [`number\float\softfloat_raiseFlags`](../../docs/core_catalog/bindings/number.lm2#L15313)

  ---------------------------------------------------------------------------- | Вызывает исключения, указанные `flags'. Floating-point traps can be | defined here if desired. It is currently not possible for such a trap | to substitute a result value. If traps are not implemented, this routine | should be simply `softfloat_exceptionFlags |= flags;'. ----------------------------------------------------------------------------

  **Форма вызова [`softfloat_raiseFlags`](../../docs/core_catalog/bindings/number.lm2#L15313):**

  ```lm2
  number\float\softfloat\softfloat_raiseFlags(input_arg1)
  ```

  <a id="worked-capi_6c03e5dc42ae5b4e"></a>
  **Пример на LMX · `softfloat_raiseFlags`**

  Посчитаем вызовы `softfloat_raiseFlags` при обработке очередного элемента.

  ```lm2
  if: hasItem
      number\float\softfloat\softfloat_raiseFlags(inputUintFast8T1)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  **Реализация C:** [softfloat_raiseFlags.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2F8086-SSE%2Fsoftfloat_raiseFlags.c&lang=ru#line-46)

  Источник: [softfloat_raiseFlags.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2F8086-SSE%2Fsoftfloat_raiseFlags.c&lang=ru#line-40) · [softfloat.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-95) · [Адаптер LMX: number.lm2:15306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-15306)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_6c03e5dc42ae5b4e).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

[Все группы операторов](../operators.ru.md)
