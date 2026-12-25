# Числа с плавающей точкой

Числа с плавающей точкой — библиотеки Berkeley SoftFloat и FP16.

[Все группы операторов](../operators.ru.md)

**Adapter** — метод LMX, который передаёт аргументы функции внешней библиотеки. Таблицы используют имена её параметров. [Имена полей LMX, вызов и результат adapter](../operators.ru.md#adapter-use).

Группа: `number.float`.

Эти операции используют явно заданные двоичные форматы: binary16, binary32, binary64, расширенный 80-битный и binary128. Аргумент содержит код числа соответствующего формата. Преобразования `fp16_ieee` используют IEEE binary16, а `fp16_alt` — альтернативный 16-битный формат ARM.

| Библиотека | Справка | Adapters | Что делает |
| --- | --- | --- | --- |
| FP16 | [Справка](../../docs/core_catalog/bindings/numeric_extra_fp16.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/numeric_extra_fp16.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/number.lm2#L12910) | Преобразования половинной точности IEEE и альтернативного формата ARM. |
| Berkeley SoftFloat | [Справка](../../docs/core_catalog/bindings/numeric_extra_softfloat.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/number.lm2#L13012) | Программные операции IEEE над структурами с явными битовыми представлениями чисел. |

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

- [`number.float\extF80M_roundToInt`](../../docs/core_catalog/bindings/number.lm2#L14632)

  **Форма вызова [`extF80M_roundToInt`](../../docs/core_catalog/bindings/number.lm2#L14632):**

  ```lm2
  number.float\softfloat\extF80M_roundToInt(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C — варианты исходников:** [extF80M_roundToInt.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_roundToInt.c&lang=ru#line-47) · [extF80M_roundToInt.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_roundToInt.c&lang=ru#line-62)

  Источник: [softfloat.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-292) · [LMX adapter: number.lm2:14622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14622) · [extF80M_roundToInt.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_roundToInt.c&lang=ru#line-47)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_1002d6d4221d7474).

  <a id="reading-method-capi_1002d6d4221d7474"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\extF80M_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L14564)

  **Форма вызова [`extF80M_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L14564):**

  ```lm2
  number.float\softfloat\extF80M_to_f128M(input_arg1 input_arg2)
  ```

  **Реализация C — варианты исходников:** [extF80M_to_f128M.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_f128M.c&lang=ru#line-46) · [extF80M_to_f128M.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_f128M.c&lang=ru#line-55)

  Источник: [softfloat.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-290) · [LMX adapter: number.lm2:14558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14558) · [extF80M_to_f128M.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_f128M.c&lang=ru#line-46)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_0f856cf795768cc3).

  <a id="reading-method-capi_0f856cf795768cc3"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\extF80M_to_f16`](../../docs/core_catalog/bindings/number.lm2#L14914)

  **Форма вызова [`extF80M_to_f16`](../../docs/core_catalog/bindings/number.lm2#L14914):**

  ```lm2
  number.float\softfloat\extF80M_to_f16(input_arg1)
  ```

  **Реализация C — варианты исходников:** [extF80M_to_f16.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_f16.c&lang=ru#line-46) · [extF80M_to_f16.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_f16.c&lang=ru#line-55)

  Источник: [softfloat.h:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-287) · [LMX adapter: number.lm2:14909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14909) · [extF80M_to_f16.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_f16.c&lang=ru#line-46)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_fddd1b965fde99e8).

  <a id="reading-method-capi_fddd1b965fde99e8"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\extF80M_to_f32`](../../docs/core_catalog/bindings/number.lm2#L14923)

  **Форма вызова [`extF80M_to_f32`](../../docs/core_catalog/bindings/number.lm2#L14923):**

  ```lm2
  number.float\softfloat\extF80M_to_f32(input_arg1)
  ```

  **Реализация C — варианты исходников:** [extF80M_to_f32.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_f32.c&lang=ru#line-46) · [extF80M_to_f32.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_f32.c&lang=ru#line-55)

  Источник: [softfloat.h:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-288) · [LMX adapter: number.lm2:14918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14918) · [extF80M_to_f32.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_f32.c&lang=ru#line-46)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_f73e8cd9ef67150f).

  <a id="reading-method-capi_f73e8cd9ef67150f"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\extF80M_to_f64`](../../docs/core_catalog/bindings/number.lm2#L14932)

  **Форма вызова [`extF80M_to_f64`](../../docs/core_catalog/bindings/number.lm2#L14932):**

  ```lm2
  number.float\softfloat\extF80M_to_f64(input_arg1)
  ```

  **Реализация C — варианты исходников:** [extF80M_to_f64.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_f64.c&lang=ru#line-46) · [extF80M_to_f64.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_f64.c&lang=ru#line-55)

  Источник: [softfloat.h:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-289) · [LMX adapter: number.lm2:14927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14927) · [extF80M_to_f64.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_f64.c&lang=ru#line-46)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_f3a52bcc6461a1d6).

  <a id="reading-method-capi_f3a52bcc6461a1d6"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\extF80M_to_i32`](../../docs/core_catalog/bindings/number.lm2#L14578)

  **Форма вызова [`extF80M_to_i32`](../../docs/core_catalog/bindings/number.lm2#L14578):**

  ```lm2
  number.float\softfloat\extF80M_to_i32(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C — варианты исходников:** [extF80M_to_i32.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_i32.c&lang=ru#line-47) · [extF80M_to_i32.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_i32.c&lang=ru#line-58)

  Источник: [softfloat.h:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-281) · [LMX adapter: number.lm2:14569](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14569) · [extF80M_to_i32.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_i32.c&lang=ru#line-47)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_1f2b0b61dd1bb3d5).

  <a id="reading-method-capi_1f2b0b61dd1bb3d5"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\extF80M_to_i32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14469)

  **Форма вызова [`extF80M_to_i32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14469):**

  ```lm2
  number.float\softfloat\extF80M_to_i32_r_minMag(input_arg1 input_arg2)
  ```

  **Реализация C — варианты исходников:** [extF80M_to_i32_r_minMag.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_i32_r_minMag.c&lang=ru#line-46) · [extF80M_to_i32_r_minMag.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_i32_r_minMag.c&lang=ru#line-55)

  Источник: [softfloat.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-285) · [LMX adapter: number.lm2:14462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14462) · [extF80M_to_i32_r_minMag.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_i32_r_minMag.c&lang=ru#line-46)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_479160f805fe7565).

  <a id="reading-method-capi_479160f805fe7565"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\extF80M_to_i64`](../../docs/core_catalog/bindings/number.lm2#L14591)

  **Форма вызова [`extF80M_to_i64`](../../docs/core_catalog/bindings/number.lm2#L14591):**

  ```lm2
  number.float\softfloat\extF80M_to_i64(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C — варианты исходников:** [extF80M_to_i64.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_i64.c&lang=ru#line-47) · [extF80M_to_i64.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_i64.c&lang=ru#line-58)

  Источник: [softfloat.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-282) · [LMX adapter: number.lm2:14582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14582) · [extF80M_to_i64.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_i64.c&lang=ru#line-47)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_3494e5a8f4002ac5).

  <a id="reading-method-capi_3494e5a8f4002ac5"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\extF80M_to_i64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14480)

  **Форма вызова [`extF80M_to_i64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14480):**

  ```lm2
  number.float\softfloat\extF80M_to_i64_r_minMag(input_arg1 input_arg2)
  ```

  **Реализация C — варианты исходников:** [extF80M_to_i64_r_minMag.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_i64_r_minMag.c&lang=ru#line-46) · [extF80M_to_i64_r_minMag.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_i64_r_minMag.c&lang=ru#line-55)

  Источник: [softfloat.h:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-286) · [LMX adapter: number.lm2:14473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14473) · [extF80M_to_i64_r_minMag.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_i64_r_minMag.c&lang=ru#line-46)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_9fbbe1d1c470c333).

  <a id="reading-method-capi_9fbbe1d1c470c333"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\extF80M_to_ui32`](../../docs/core_catalog/bindings/number.lm2#L14604)

  **Форма вызова [`extF80M_to_ui32`](../../docs/core_catalog/bindings/number.lm2#L14604):**

  ```lm2
  number.float\softfloat\extF80M_to_ui32(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C — варианты исходников:** [extF80M_to_ui32.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_ui32.c&lang=ru#line-47) · [extF80M_to_ui32.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_ui32.c&lang=ru#line-58)

  Источник: [softfloat.h:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-279) · [LMX adapter: number.lm2:14595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14595) · [extF80M_to_ui32.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_ui32.c&lang=ru#line-47)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_dc14c34e1eedc9d0).

  <a id="reading-method-capi_dc14c34e1eedc9d0"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\extF80M_to_ui32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14491)

  **Форма вызова [`extF80M_to_ui32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14491):**

  ```lm2
  number.float\softfloat\extF80M_to_ui32_r_minMag(input_arg1 input_arg2)
  ```

  **Реализация C — варианты исходников:** [extF80M_to_ui32_r_minMag.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_ui32_r_minMag.c&lang=ru#line-46) · [extF80M_to_ui32_r_minMag.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_ui32_r_minMag.c&lang=ru#line-55)

  Источник: [softfloat.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-283) · [LMX adapter: number.lm2:14484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14484) · [extF80M_to_ui32_r_minMag.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_ui32_r_minMag.c&lang=ru#line-46)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_f3bdf9cfce9935cb).

  <a id="reading-method-capi_f3bdf9cfce9935cb"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\extF80M_to_ui64`](../../docs/core_catalog/bindings/number.lm2#L14617)

  **Форма вызова [`extF80M_to_ui64`](../../docs/core_catalog/bindings/number.lm2#L14617):**

  ```lm2
  number.float\softfloat\extF80M_to_ui64(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C — варианты исходников:** [extF80M_to_ui64.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_ui64.c&lang=ru#line-47) · [extF80M_to_ui64.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_ui64.c&lang=ru#line-58)

  Источник: [softfloat.h:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-280) · [LMX adapter: number.lm2:14608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14608) · [extF80M_to_ui64.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_ui64.c&lang=ru#line-47)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_f610bb96bf8609d0).

  <a id="reading-method-capi_f610bb96bf8609d0"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\extF80M_to_ui64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14502)

  **Форма вызова [`extF80M_to_ui64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14502):**

  ```lm2
  number.float\softfloat\extF80M_to_ui64_r_minMag(input_arg1 input_arg2)
  ```

  **Реализация C — варианты исходников:** [extF80M_to_ui64_r_minMag.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_ui64_r_minMag.c&lang=ru#line-46) · [extF80M_to_ui64_r_minMag.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_ui64_r_minMag.c&lang=ru#line-55)

  Источник: [softfloat.h:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-284) · [LMX adapter: number.lm2:14495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14495) · [extF80M_to_ui64_r_minMag.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_ui64_r_minMag.c&lang=ru#line-46)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_951a27482d72f6be).

  <a id="reading-method-capi_951a27482d72f6be"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\extF80_roundToInt`](../../docs/core_catalog/bindings/number.lm2#L13851)

  **Форма вызова [`extF80_roundToInt`](../../docs/core_catalog/bindings/number.lm2#L13851):**

  ```lm2
  number.float\softfloat\extF80_roundToInt(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [extF80_roundToInt.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_roundToInt.c&lang=ru#line-45)

  Источник: [softfloat.h:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-264) · [LMX adapter: number.lm2:13842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13842) · [extF80_roundToInt.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_roundToInt.c&lang=ru#line-45)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_9b12329295901522).

  <a id="reading-method-capi_9b12329295901522"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\extF80_to_f128`](../../docs/core_catalog/bindings/number.lm2#L13104)

  **Форма вызова [`extF80_to_f128`](../../docs/core_catalog/bindings/number.lm2#L13104):**

  ```lm2
  number.float\softfloat\extF80_to_f128(input_arg1)
  ```

  **Реализация C:** [extF80_to_f128.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_f128.c&lang=ru#line-44)

  Источник: [softfloat.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-263) · [LMX adapter: number.lm2:13099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13099) · [extF80_to_f128.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_f128.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_7e3c8db0562c27d1).

  <a id="reading-method-capi_7e3c8db0562c27d1"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\extF80_to_f16`](../../docs/core_catalog/bindings/number.lm2#L13113)

  **Форма вызова [`extF80_to_f16`](../../docs/core_catalog/bindings/number.lm2#L13113):**

  ```lm2
  number.float\softfloat\extF80_to_f16(input_arg1)
  ```

  <a id="worked-capi_ee6225fb6690d562"></a>
  **Пример на LMX · `extF80_to_f16`**

  Соберём входные данные для `extF80_to_f16` в одном описании метода.

  ```lm2
  ReadExtF80ToF16:
      inputExtFloat80T1 :number.float\softfloat\extFloat80_t
      return: number.float\softfloat\float16_t
      run:
          return: number.float\softfloat\extF80_to_f16(inputExtFloat80T1)
  ```

  При вызове `run` получим значение типа `float16_t`. Его можно передать следующему методу с таким же типом входа.

  **Реализация C:** [extF80_to_f16.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_f16.c&lang=ru#line-44)

  Источник: [softfloat.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-260) · [LMX adapter: number.lm2:13108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13108) · [extF80_to_f16.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_f16.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_ee6225fb6690d562).

  <a id="reading-method-capi_ee6225fb6690d562"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\extF80_to_f32`](../../docs/core_catalog/bindings/number.lm2#L13122)

  **Форма вызова [`extF80_to_f32`](../../docs/core_catalog/bindings/number.lm2#L13122):**

  ```lm2
  number.float\softfloat\extF80_to_f32(input_arg1)
  ```

  **Реализация C:** [extF80_to_f32.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_f32.c&lang=ru#line-44)

  Источник: [softfloat.h:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-261) · [LMX adapter: number.lm2:13117](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13117) · [extF80_to_f32.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_f32.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_74c51d8a56a4db89).

  <a id="reading-method-capi_74c51d8a56a4db89"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\extF80_to_f64`](../../docs/core_catalog/bindings/number.lm2#L13131)

  **Форма вызова [`extF80_to_f64`](../../docs/core_catalog/bindings/number.lm2#L13131):**

  ```lm2
  number.float\softfloat\extF80_to_f64(input_arg1)
  ```

  **Реализация C:** [extF80_to_f64.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_f64.c&lang=ru#line-44)

  Источник: [softfloat.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-262) · [LMX adapter: number.lm2:13126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13126) · [extF80_to_f64.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_f64.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_b34b4a89521e94b1).

  <a id="reading-method-capi_b34b4a89521e94b1"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\extF80_to_i32`](../../docs/core_catalog/bindings/number.lm2#L13864)

  **Форма вызова [`extF80_to_i32`](../../docs/core_catalog/bindings/number.lm2#L13864):**

  ```lm2
  number.float\softfloat\extF80_to_i32(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [extF80_to_i32.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_i32.c&lang=ru#line-45)

  Источник: [softfloat.h:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-254) · [LMX adapter: number.lm2:13855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13855) · [extF80_to_i32.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_i32.c&lang=ru#line-45)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_7e49cbd5044ea73e).

  <a id="reading-method-capi_7e49cbd5044ea73e"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\extF80_to_i32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L13804)

  **Форма вызова [`extF80_to_i32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L13804):**

  ```lm2
  number.float\softfloat\extF80_to_i32_r_minMag(input_arg1 input_arg2)
  ```

  **Реализация C:** [extF80_to_i32_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_i32_r_minMag.c&lang=ru#line-44)

  Источник: [softfloat.h:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-258) · [LMX adapter: number.lm2:13797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13797) · [extF80_to_i32_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_i32_r_minMag.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_9f9363ccebc9918d).

  <a id="reading-method-capi_9f9363ccebc9918d"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\extF80_to_i64`](../../docs/core_catalog/bindings/number.lm2#L13877)

  **Форма вызова [`extF80_to_i64`](../../docs/core_catalog/bindings/number.lm2#L13877):**

  ```lm2
  number.float\softfloat\extF80_to_i64(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [extF80_to_i64.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_i64.c&lang=ru#line-45)

  Источник: [softfloat.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-255) · [LMX adapter: number.lm2:13868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13868) · [extF80_to_i64.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_i64.c&lang=ru#line-45)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_4af99881e5570623).

  <a id="reading-method-capi_4af99881e5570623"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\extF80_to_i64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L13815)

  **Форма вызова [`extF80_to_i64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L13815):**

  ```lm2
  number.float\softfloat\extF80_to_i64_r_minMag(input_arg1 input_arg2)
  ```

  **Реализация C:** [extF80_to_i64_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_i64_r_minMag.c&lang=ru#line-44)

  Источник: [softfloat.h:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-259) · [LMX adapter: number.lm2:13808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13808) · [extF80_to_i64_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_i64_r_minMag.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_55a2c4313a72ae71).

  <a id="reading-method-capi_55a2c4313a72ae71"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\extF80_to_ui32`](../../docs/core_catalog/bindings/number.lm2#L13890)

  **Форма вызова [`extF80_to_ui32`](../../docs/core_catalog/bindings/number.lm2#L13890):**

  ```lm2
  number.float\softfloat\extF80_to_ui32(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [extF80_to_ui32.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_ui32.c&lang=ru#line-45)

  Источник: [softfloat.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-252) · [LMX adapter: number.lm2:13881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13881) · [extF80_to_ui32.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_ui32.c&lang=ru#line-45)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_7be9f46360556049).

  <a id="reading-method-capi_7be9f46360556049"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\extF80_to_ui32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L13826)

  **Форма вызова [`extF80_to_ui32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L13826):**

  ```lm2
  number.float\softfloat\extF80_to_ui32_r_minMag(input_arg1 input_arg2)
  ```

  **Реализация C:** [extF80_to_ui32_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_ui32_r_minMag.c&lang=ru#line-44)

  Источник: [softfloat.h:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-256) · [LMX adapter: number.lm2:13819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13819) · [extF80_to_ui32_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_ui32_r_minMag.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_9dcfba27417bd69a).

  <a id="reading-method-capi_9dcfba27417bd69a"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\extF80_to_ui64`](../../docs/core_catalog/bindings/number.lm2#L13903)

  **Форма вызова [`extF80_to_ui64`](../../docs/core_catalog/bindings/number.lm2#L13903):**

  ```lm2
  number.float\softfloat\extF80_to_ui64(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [extF80_to_ui64.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_ui64.c&lang=ru#line-45)

  Источник: [softfloat.h:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-253) · [LMX adapter: number.lm2:13894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13894) · [extF80_to_ui64.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_ui64.c&lang=ru#line-45)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_5c42ca9c97b4b34e).

  <a id="reading-method-capi_5c42ca9c97b4b34e"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\extF80_to_ui64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L13837)

  **Форма вызова [`extF80_to_ui64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L13837):**

  ```lm2
  number.float\softfloat\extF80_to_ui64_r_minMag(input_arg1 input_arg2)
  ```

  **Реализация C:** [extF80_to_ui64_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_ui64_r_minMag.c&lang=ru#line-44)

  Источник: [softfloat.h:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-257) · [LMX adapter: number.lm2:13830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13830) · [extF80_to_ui64_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_ui64_r_minMag.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_444b15c67f4f881e).

  <a id="reading-method-capi_444b15c67f4f881e"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

<a id="family-f128"></a>
### Формат binary128

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1` | Исходное число; в формах с `M` передаётся адрес 80-/128-битного представления. |
| `arg2`, `arg3` | Для `to_i*`, `to_ui*` и `roundToInt`: `arg2` — режим округления, `arg3` — `exact` (отмечать потерю точности). У `_r_minMag` режим фиксирован, `exact` передаётся как `arg2`. |
| `arg2`, `arg4` | Для `to_extF80M`/`to_f128M` `arg2` — выходное представление; у `M_roundToInt` результат записывается через `arg4`. |

- [`number.float\f128M_roundToInt`](../../docs/core_catalog/bindings/number.lm2#L14820)

  **Форма вызова [`f128M_roundToInt`](../../docs/core_catalog/bindings/number.lm2#L14820):**

  ```lm2
  number.float\softfloat\f128M_roundToInt(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C — варианты исходников:** [f128M_roundToInt.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_roundToInt.c&lang=ru#line-47) · [f128M_roundToInt.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_roundToInt.c&lang=ru#line-62)

  Источник: [softfloat.h:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-352) · [LMX adapter: number.lm2:14810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14810) · [f128M_roundToInt.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_roundToInt.c&lang=ru#line-47)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_cf3c9892d0592494).

  <a id="reading-method-capi_cf3c9892d0592494"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\f128M_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L14741)

  **Форма вызова [`f128M_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L14741):**

  ```lm2
  number.float\softfloat\f128M_to_extF80M(input_arg1 input_arg2)
  ```

  **Реализация C — варианты исходников:** [f128M_to_extF80M.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_extF80M.c&lang=ru#line-46) · [f128M_to_extF80M.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_extF80M.c&lang=ru#line-55)

  Источник: [softfloat.h:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-351) · [LMX adapter: number.lm2:14735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14735) · [f128M_to_extF80M.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_extF80M.c&lang=ru#line-46)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_e4dce6287b99599c).

  <a id="reading-method-capi_e4dce6287b99599c"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\f128M_to_f16`](../../docs/core_catalog/bindings/number.lm2#L14991)

  **Форма вызова [`f128M_to_f16`](../../docs/core_catalog/bindings/number.lm2#L14991):**

  ```lm2
  number.float\softfloat\f128M_to_f16(input_arg1)
  ```

  **Реализация C — варианты исходников:** [f128M_to_f16.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_f16.c&lang=ru#line-46) · [f128M_to_f16.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_f16.c&lang=ru#line-55)

  Источник: [softfloat.h:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-348) · [LMX adapter: number.lm2:14986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14986) · [f128M_to_f16.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_f16.c&lang=ru#line-46)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_fe112ec86e2f1854).

  <a id="reading-method-capi_fe112ec86e2f1854"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\f128M_to_f32`](../../docs/core_catalog/bindings/number.lm2#L15000)

  **Форма вызова [`f128M_to_f32`](../../docs/core_catalog/bindings/number.lm2#L15000):**

  ```lm2
  number.float\softfloat\f128M_to_f32(input_arg1)
  ```

  **Реализация C — варианты исходников:** [f128M_to_f32.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_f32.c&lang=ru#line-46) · [f128M_to_f32.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_f32.c&lang=ru#line-55)

  Источник: [softfloat.h:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-349) · [LMX adapter: number.lm2:14995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14995) · [f128M_to_f32.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_f32.c&lang=ru#line-46)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_63eb14305637199b).

  <a id="reading-method-capi_63eb14305637199b"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\f128M_to_f64`](../../docs/core_catalog/bindings/number.lm2#L15009)

  **Форма вызова [`f128M_to_f64`](../../docs/core_catalog/bindings/number.lm2#L15009):**

  ```lm2
  number.float\softfloat\f128M_to_f64(input_arg1)
  ```

  **Реализация C — варианты исходников:** [f128M_to_f64.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_f64.c&lang=ru#line-46) · [f128M_to_f64.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_f64.c&lang=ru#line-55)

  Источник: [softfloat.h:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-350) · [LMX adapter: number.lm2:15004](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-15004) · [f128M_to_f64.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_f64.c&lang=ru#line-46)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_615a7a184f1fcd3c).

  <a id="reading-method-capi_615a7a184f1fcd3c"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\f128M_to_i32`](../../docs/core_catalog/bindings/number.lm2#L14766)

  **Форма вызова [`f128M_to_i32`](../../docs/core_catalog/bindings/number.lm2#L14766):**

  ```lm2
  number.float\softfloat\f128M_to_i32(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C — варианты исходников:** [f128M_to_i32.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_i32.c&lang=ru#line-47) · [f128M_to_i32.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_i32.c&lang=ru#line-57)

  Источник: [softfloat.h:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-342) · [LMX adapter: number.lm2:14757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14757) · [f128M_to_i32.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_i32.c&lang=ru#line-47)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_b40a4221f0c1f748).

  <a id="reading-method-capi_b40a4221f0c1f748"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\f128M_to_i32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14644)

  **Форма вызова [`f128M_to_i32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14644):**

  ```lm2
  number.float\softfloat\f128M_to_i32_r_minMag(input_arg1 input_arg2)
  ```

  **Реализация C — варианты исходников:** [f128M_to_i32_r_minMag.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_i32_r_minMag.c&lang=ru#line-46) · [f128M_to_i32_r_minMag.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_i32_r_minMag.c&lang=ru#line-55)

  Источник: [softfloat.h:346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-346) · [LMX adapter: number.lm2:14637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14637) · [f128M_to_i32_r_minMag.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_i32_r_minMag.c&lang=ru#line-46)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_56869a0fb2313354).

  <a id="reading-method-capi_56869a0fb2313354"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\f128M_to_i64`](../../docs/core_catalog/bindings/number.lm2#L14779)

  **Форма вызова [`f128M_to_i64`](../../docs/core_catalog/bindings/number.lm2#L14779):**

  ```lm2
  number.float\softfloat\f128M_to_i64(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C — варианты исходников:** [f128M_to_i64.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_i64.c&lang=ru#line-47) · [f128M_to_i64.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_i64.c&lang=ru#line-57)

  Источник: [softfloat.h:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-343) · [LMX adapter: number.lm2:14770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14770) · [f128M_to_i64.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_i64.c&lang=ru#line-47)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_ea172e43efc039f4).

  <a id="reading-method-capi_ea172e43efc039f4"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\f128M_to_i64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14655)

  **Форма вызова [`f128M_to_i64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14655):**

  ```lm2
  number.float\softfloat\f128M_to_i64_r_minMag(input_arg1 input_arg2)
  ```

  **Реализация C — варианты исходников:** [f128M_to_i64_r_minMag.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_i64_r_minMag.c&lang=ru#line-46) · [f128M_to_i64_r_minMag.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_i64_r_minMag.c&lang=ru#line-55)

  Источник: [softfloat.h:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-347) · [LMX adapter: number.lm2:14648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14648) · [f128M_to_i64_r_minMag.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_i64_r_minMag.c&lang=ru#line-46)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_eeadbaa9f5e38b21).

  <a id="reading-method-capi_eeadbaa9f5e38b21"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\f128M_to_ui32`](../../docs/core_catalog/bindings/number.lm2#L14792)

  **Форма вызова [`f128M_to_ui32`](../../docs/core_catalog/bindings/number.lm2#L14792):**

  ```lm2
  number.float\softfloat\f128M_to_ui32(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C — варианты исходников:** [f128M_to_ui32.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_ui32.c&lang=ru#line-47) · [f128M_to_ui32.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_ui32.c&lang=ru#line-57)

  Источник: [softfloat.h:340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-340) · [LMX adapter: number.lm2:14783](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14783) · [f128M_to_ui32.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_ui32.c&lang=ru#line-47)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_114faffd429aa6bd).

  <a id="reading-method-capi_114faffd429aa6bd"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\f128M_to_ui32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14666)

  **Форма вызова [`f128M_to_ui32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14666):**

  ```lm2
  number.float\softfloat\f128M_to_ui32_r_minMag(input_arg1 input_arg2)
  ```

  **Реализация C — варианты исходников:** [f128M_to_ui32_r_minMag.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_ui32_r_minMag.c&lang=ru#line-46) · [f128M_to_ui32_r_minMag.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_ui32_r_minMag.c&lang=ru#line-55)

  Источник: [softfloat.h:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-344) · [LMX adapter: number.lm2:14659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14659) · [f128M_to_ui32_r_minMag.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_ui32_r_minMag.c&lang=ru#line-46)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_0de0a220ec2b84f8).

  <a id="reading-method-capi_0de0a220ec2b84f8"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\f128M_to_ui64`](../../docs/core_catalog/bindings/number.lm2#L14805)

  **Форма вызова [`f128M_to_ui64`](../../docs/core_catalog/bindings/number.lm2#L14805):**

  ```lm2
  number.float\softfloat\f128M_to_ui64(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C — варианты исходников:** [f128M_to_ui64.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_ui64.c&lang=ru#line-47) · [f128M_to_ui64.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_ui64.c&lang=ru#line-57)

  Источник: [softfloat.h:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-341) · [LMX adapter: number.lm2:14796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14796) · [f128M_to_ui64.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_ui64.c&lang=ru#line-47)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_9db65facb3c89e48).

  <a id="reading-method-capi_9db65facb3c89e48"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\f128M_to_ui64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14677)

  **Форма вызова [`f128M_to_ui64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14677):**

  ```lm2
  number.float\softfloat\f128M_to_ui64_r_minMag(input_arg1 input_arg2)
  ```

  **Реализация C — варианты исходников:** [f128M_to_ui64_r_minMag.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_ui64_r_minMag.c&lang=ru#line-46) · [f128M_to_ui64_r_minMag.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_ui64_r_minMag.c&lang=ru#line-55)

  Источник: [softfloat.h:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-345) · [LMX adapter: number.lm2:14670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14670) · [f128M_to_ui64_r_minMag.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_ui64_r_minMag.c&lang=ru#line-46)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_9fda389957813416).

  <a id="reading-method-capi_9fda389957813416"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\f128_roundToInt`](../../docs/core_catalog/bindings/number.lm2#L13962)

  **Форма вызова [`f128_roundToInt`](../../docs/core_catalog/bindings/number.lm2#L13962):**

  ```lm2
  number.float\softfloat\f128_roundToInt(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [f128_roundToInt.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_roundToInt.c&lang=ru#line-45)

  Источник: [softfloat.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-324) · [LMX adapter: number.lm2:13953](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13953) · [f128_roundToInt.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_roundToInt.c&lang=ru#line-45)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_c4b78dec8c708a76).

  <a id="reading-method-capi_c4b78dec8c708a76"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\f128_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L13244)

  **Форма вызова [`f128_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L13244):**

  ```lm2
  number.float\softfloat\f128_to_extF80(input_arg1)
  ```

  **Реализация C:** [f128_to_extF80.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_extF80.c&lang=ru#line-44)

  Источник: [softfloat.h:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-323) · [LMX adapter: number.lm2:13239](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13239) · [f128_to_extF80.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_extF80.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_75099c018224a30c).

  <a id="reading-method-capi_75099c018224a30c"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\f128_to_f16`](../../docs/core_catalog/bindings/number.lm2#L13253)

  **Форма вызова [`f128_to_f16`](../../docs/core_catalog/bindings/number.lm2#L13253):**

  ```lm2
  number.float\softfloat\f128_to_f16(input_arg1)
  ```

  <a id="worked-capi_1cba2a4a0bb6c817"></a>
  **Пример на LMX · `f128_to_f16`**

  Соберём входные данные для `f128_to_f16` в одном описании метода.

  ```lm2
  ReadF128ToF16:
      inputFloat128T1 :number.float\softfloat\float128_t
      return: number.float\softfloat\float16_t
      run:
          return: number.float\softfloat\f128_to_f16(inputFloat128T1)
  ```

  При вызове `run` получим значение типа `float16_t`. Его можно передать следующему методу с таким же типом входа.

  **Реализация C:** [f128_to_f16.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_f16.c&lang=ru#line-44)

  Источник: [softfloat.h:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-320) · [LMX adapter: number.lm2:13248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13248) · [f128_to_f16.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_f16.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_1cba2a4a0bb6c817).

  <a id="reading-method-capi_1cba2a4a0bb6c817"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\f128_to_f32`](../../docs/core_catalog/bindings/number.lm2#L13262)

  **Форма вызова [`f128_to_f32`](../../docs/core_catalog/bindings/number.lm2#L13262):**

  ```lm2
  number.float\softfloat\f128_to_f32(input_arg1)
  ```

  **Реализация C:** [f128_to_f32.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_f32.c&lang=ru#line-44)

  Источник: [softfloat.h:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-321) · [LMX adapter: number.lm2:13257](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13257) · [f128_to_f32.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_f32.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_538a348f4e11022f).

  <a id="reading-method-capi_538a348f4e11022f"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\f128_to_f64`](../../docs/core_catalog/bindings/number.lm2#L13271)

  **Форма вызова [`f128_to_f64`](../../docs/core_catalog/bindings/number.lm2#L13271):**

  ```lm2
  number.float\softfloat\f128_to_f64(input_arg1)
  ```

  **Реализация C:** [f128_to_f64.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_f64.c&lang=ru#line-44)

  Источник: [softfloat.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-322) · [LMX adapter: number.lm2:13266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13266) · [f128_to_f64.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_f64.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_1bca971257a2f4c7).

  <a id="reading-method-capi_1bca971257a2f4c7"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\f128_to_i32`](../../docs/core_catalog/bindings/number.lm2#L13975)

  **Форма вызова [`f128_to_i32`](../../docs/core_catalog/bindings/number.lm2#L13975):**

  ```lm2
  number.float\softfloat\f128_to_i32(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [f128_to_i32.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_i32.c&lang=ru#line-44)

  Источник: [softfloat.h:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-314) · [LMX adapter: number.lm2:13966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13966) · [f128_to_i32.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_i32.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_c26d786613038bba).

  <a id="reading-method-capi_c26d786613038bba"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\f128_to_i32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L13915)

  **Форма вызова [`f128_to_i32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L13915):**

  ```lm2
  number.float\softfloat\f128_to_i32_r_minMag(input_arg1 input_arg2)
  ```

  **Реализация C:** [f128_to_i32_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_i32_r_minMag.c&lang=ru#line-44)

  Источник: [softfloat.h:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-318) · [LMX adapter: number.lm2:13908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13908) · [f128_to_i32_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_i32_r_minMag.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_82c6dfae1e837a3b).

  <a id="reading-method-capi_82c6dfae1e837a3b"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\f128_to_i64`](../../docs/core_catalog/bindings/number.lm2#L13988)

  **Форма вызова [`f128_to_i64`](../../docs/core_catalog/bindings/number.lm2#L13988):**

  ```lm2
  number.float\softfloat\f128_to_i64(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [f128_to_i64.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_i64.c&lang=ru#line-44)

  Источник: [softfloat.h:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-315) · [LMX adapter: number.lm2:13979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13979) · [f128_to_i64.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_i64.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_c51bbf6ac76cfb0d).

  <a id="reading-method-capi_c51bbf6ac76cfb0d"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\f128_to_i64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L13926)

  **Форма вызова [`f128_to_i64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L13926):**

  ```lm2
  number.float\softfloat\f128_to_i64_r_minMag(input_arg1 input_arg2)
  ```

  **Реализация C:** [f128_to_i64_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_i64_r_minMag.c&lang=ru#line-44)

  Источник: [softfloat.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-319) · [LMX adapter: number.lm2:13919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13919) · [f128_to_i64_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_i64_r_minMag.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_03015f5808cacba7).

  <a id="reading-method-capi_03015f5808cacba7"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\f128_to_ui32`](../../docs/core_catalog/bindings/number.lm2#L14001)

  **Форма вызова [`f128_to_ui32`](../../docs/core_catalog/bindings/number.lm2#L14001):**

  ```lm2
  number.float\softfloat\f128_to_ui32(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [f128_to_ui32.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_ui32.c&lang=ru#line-45)

  Источник: [softfloat.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-312) · [LMX adapter: number.lm2:13992](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13992) · [f128_to_ui32.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_ui32.c&lang=ru#line-45)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_be678feda884549a).

  <a id="reading-method-capi_be678feda884549a"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\f128_to_ui32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L13937)

  **Форма вызова [`f128_to_ui32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L13937):**

  ```lm2
  number.float\softfloat\f128_to_ui32_r_minMag(input_arg1 input_arg2)
  ```

  **Реализация C:** [f128_to_ui32_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_ui32_r_minMag.c&lang=ru#line-44)

  Источник: [softfloat.h:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-316) · [LMX adapter: number.lm2:13930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13930) · [f128_to_ui32_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_ui32_r_minMag.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_ff7fd6ecdfdfdff5).

  <a id="reading-method-capi_ff7fd6ecdfdfdff5"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\f128_to_ui64`](../../docs/core_catalog/bindings/number.lm2#L14014)

  **Форма вызова [`f128_to_ui64`](../../docs/core_catalog/bindings/number.lm2#L14014):**

  ```lm2
  number.float\softfloat\f128_to_ui64(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [f128_to_ui64.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_ui64.c&lang=ru#line-45)

  Источник: [softfloat.h:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-313) · [LMX adapter: number.lm2:14005](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14005) · [f128_to_ui64.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_ui64.c&lang=ru#line-45)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_eeeabac9cea86602).

  <a id="reading-method-capi_eeeabac9cea86602"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\f128_to_ui64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L13948)

  **Форма вызова [`f128_to_ui64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L13948):**

  ```lm2
  number.float\softfloat\f128_to_ui64_r_minMag(input_arg1 input_arg2)
  ```

  **Реализация C:** [f128_to_ui64_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_ui64_r_minMag.c&lang=ru#line-44)

  Источник: [softfloat.h:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-317) · [LMX adapter: number.lm2:13941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13941) · [f128_to_ui64_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_ui64_r_minMag.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_166b74eb3ea18aa4).

  <a id="reading-method-capi_166b74eb3ea18aa4"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

<a id="family-f16"></a>
### 16-битные представления

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1` | Исходное число; в формах с `M` передаётся адрес 80-/128-битного представления. |
| `arg2`, `arg3` | Для `to_i*`, `to_ui*` и `roundToInt`: `arg2` — режим округления, `arg3` — `exact` (отмечать потерю точности). У `_r_minMag` режим фиксирован, `exact` передаётся как `arg2`. |
| `arg2` | Для `to_extF80M`/`to_f128M` `arg2` — выходное представление; у `M_roundToInt` результат записывается через `arg4`. |
| `h`, `f`, `encoded`, `value` | У fp16 вход — 16-битный код либо значение float32. Семейства `ieee` и `alt` используют свои 16-битные форматы. |

- [`number.float\f16_roundToInt`](../../docs/core_catalog/bindings/number.lm2#L14095)

  **Форма вызова [`f16_roundToInt`](../../docs/core_catalog/bindings/number.lm2#L14095):**

  ```lm2
  number.float\softfloat\f16_roundToInt(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [f16_roundToInt.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_roundToInt.c&lang=ru#line-44)

  Источник: [softfloat.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-156) · [LMX adapter: number.lm2:14086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14086) · [f16_roundToInt.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_roundToInt.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_febe3b1bfaf41f4f).

  <a id="reading-method-capi_febe3b1bfaf41f4f"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\f16_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L13384)

  **Форма вызова [`f16_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L13384):**

  ```lm2
  number.float\softfloat\f16_to_extF80(input_arg1)
  ```

  **Реализация C:** [f16_to_extF80.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_extF80.c&lang=ru#line-44)

  Источник: [softfloat.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-151) · [LMX adapter: number.lm2:13379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13379) · [f16_to_extF80.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_extF80.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_dfc4ff11c45061d1).

  <a id="reading-method-capi_dfc4ff11c45061d1"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\f16_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L14070)

  **Форма вызова [`f16_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L14070):**

  ```lm2
  number.float\softfloat\f16_to_extF80M(input_arg1 input_arg2)
  ```

  **Реализация C — варианты исходников:** [f16_to_extF80M.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_extF80M.c&lang=ru#line-46) · [f16_to_extF80M.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_extF80M.c&lang=ru#line-55)

  Источник: [softfloat.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-154) · [LMX adapter: number.lm2:14064](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14064) · [f16_to_extF80M.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_extF80M.c&lang=ru#line-46)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_6f7e94b216025de0).

  <a id="reading-method-capi_6f7e94b216025de0"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\f16_to_f128`](../../docs/core_catalog/bindings/number.lm2#L13393)

  **Форма вызова [`f16_to_f128`](../../docs/core_catalog/bindings/number.lm2#L13393):**

  ```lm2
  number.float\softfloat\f16_to_f128(input_arg1)
  ```

  **Реализация C:** [f16_to_f128.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_f128.c&lang=ru#line-44)

  Источник: [softfloat.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-152) · [LMX adapter: number.lm2:13388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13388) · [f16_to_f128.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_f128.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_3aed9e2361e75396).

  <a id="reading-method-capi_3aed9e2361e75396"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\f16_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L14081)

  **Форма вызова [`f16_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L14081):**

  ```lm2
  number.float\softfloat\f16_to_f128M(input_arg1 input_arg2)
  ```

  **Реализация C — варианты исходников:** [f16_to_f128M.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_f128M.c&lang=ru#line-46) · [f16_to_f128M.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_f128M.c&lang=ru#line-55)

  Источник: [softfloat.h:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-155) · [LMX adapter: number.lm2:14075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14075) · [f16_to_f128M.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_f128M.c&lang=ru#line-46)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_addf765250d37a86).

  <a id="reading-method-capi_addf765250d37a86"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\f16_to_f32`](../../docs/core_catalog/bindings/number.lm2#L13402)

  **Форма вызова [`f16_to_f32`](../../docs/core_catalog/bindings/number.lm2#L13402):**

  ```lm2
  number.float\softfloat\f16_to_f32(input_arg1)
  ```

  **Реализация C:** [f16_to_f32.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_f32.c&lang=ru#line-44)

  Источник: [softfloat.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-148) · [LMX adapter: number.lm2:13397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13397) · [f16_to_f32.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_f32.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_37a8588cd062157d).

  <a id="reading-method-capi_37a8588cd062157d"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\f16_to_f64`](../../docs/core_catalog/bindings/number.lm2#L13411)

  **Форма вызова [`f16_to_f64`](../../docs/core_catalog/bindings/number.lm2#L13411):**

  ```lm2
  number.float\softfloat\f16_to_f64(input_arg1)
  ```

  **Реализация C:** [f16_to_f64.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_f64.c&lang=ru#line-44)

  Источник: [softfloat.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-149) · [LMX adapter: number.lm2:13406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13406) · [f16_to_f64.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_f64.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_5cf6d280930e7ffd).

  <a id="reading-method-capi_5cf6d280930e7ffd"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\f16_to_i32`](../../docs/core_catalog/bindings/number.lm2#L14108)

  **Форма вызова [`f16_to_i32`](../../docs/core_catalog/bindings/number.lm2#L14108):**

  ```lm2
  number.float\softfloat\f16_to_i32(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [f16_to_i32.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_i32.c&lang=ru#line-44)

  Источник: [softfloat.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-142) · [LMX adapter: number.lm2:14099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14099) · [f16_to_i32.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_i32.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_e47e41f55af57379).

  <a id="reading-method-capi_e47e41f55af57379"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\f16_to_i32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14026)

  **Форма вызова [`f16_to_i32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14026):**

  ```lm2
  number.float\softfloat\f16_to_i32_r_minMag(input_arg1 input_arg2)
  ```

  **Реализация C:** [f16_to_i32_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_i32_r_minMag.c&lang=ru#line-44)

  Источник: [softfloat.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-146) · [LMX adapter: number.lm2:14019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14019) · [f16_to_i32_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_i32_r_minMag.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_aafbfef62f72b831).

  <a id="reading-method-capi_aafbfef62f72b831"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\f16_to_i64`](../../docs/core_catalog/bindings/number.lm2#L14121)

  **Форма вызова [`f16_to_i64`](../../docs/core_catalog/bindings/number.lm2#L14121):**

  ```lm2
  number.float\softfloat\f16_to_i64(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [f16_to_i64.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_i64.c&lang=ru#line-44)

  Источник: [softfloat.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-143) · [LMX adapter: number.lm2:14112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14112) · [f16_to_i64.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_i64.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_652e1bb744d6692f).

  <a id="reading-method-capi_652e1bb744d6692f"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\f16_to_i64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14037)

  **Форма вызова [`f16_to_i64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14037):**

  ```lm2
  number.float\softfloat\f16_to_i64_r_minMag(input_arg1 input_arg2)
  ```

  **Реализация C:** [f16_to_i64_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_i64_r_minMag.c&lang=ru#line-44)

  Источник: [softfloat.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-147) · [LMX adapter: number.lm2:14030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14030) · [f16_to_i64_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_i64_r_minMag.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_eec5038a3ae861d2).

  <a id="reading-method-capi_eec5038a3ae861d2"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\f16_to_ui32`](../../docs/core_catalog/bindings/number.lm2#L14134)

  **Форма вызова [`f16_to_ui32`](../../docs/core_catalog/bindings/number.lm2#L14134):**

  ```lm2
  number.float\softfloat\f16_to_ui32(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [f16_to_ui32.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_ui32.c&lang=ru#line-44)

  Источник: [softfloat.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-140) · [LMX adapter: number.lm2:14125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14125) · [f16_to_ui32.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_ui32.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_1a798365d89d4c60).

  <a id="reading-method-capi_1a798365d89d4c60"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\f16_to_ui32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14048)

  **Форма вызова [`f16_to_ui32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14048):**

  ```lm2
  number.float\softfloat\f16_to_ui32_r_minMag(input_arg1 input_arg2)
  ```

  **Реализация C:** [f16_to_ui32_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_ui32_r_minMag.c&lang=ru#line-44)

  Источник: [softfloat.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-144) · [LMX adapter: number.lm2:14041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14041) · [f16_to_ui32_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_ui32_r_minMag.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_18fc02fb3415981c).

  <a id="reading-method-capi_18fc02fb3415981c"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\f16_to_ui64`](../../docs/core_catalog/bindings/number.lm2#L14147)

  **Форма вызова [`f16_to_ui64`](../../docs/core_catalog/bindings/number.lm2#L14147):**

  ```lm2
  number.float\softfloat\f16_to_ui64(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [f16_to_ui64.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_ui64.c&lang=ru#line-44)

  Источник: [softfloat.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-141) · [LMX adapter: number.lm2:14138](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14138) · [f16_to_ui64.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_ui64.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_056677fc1f126126).

  <a id="reading-method-capi_056677fc1f126126"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\f16_to_ui64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14059)

  **Форма вызова [`f16_to_ui64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14059):**

  ```lm2
  number.float\softfloat\f16_to_ui64_r_minMag(input_arg1 input_arg2)
  ```

  **Реализация C:** [f16_to_ui64_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_ui64_r_minMag.c&lang=ru#line-44)

  Источник: [softfloat.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-145) · [LMX adapter: number.lm2:14052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14052) · [f16_to_ui64_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_ui64_r_minMag.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_7a84325ff4a13c28).

  <a id="reading-method-capi_7a84325ff4a13c28"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\fp16_alt_from_fp32_value`](../../docs/core_catalog/bindings/number.lm2#L12921)

  Преобразуйте битовое число с плавающей запятой 32 в format single precision IEEE в битовое число с плавающей запятой 16 в альтернативном format половинной точности ARM в битовом представлении.

  **Форма вызова [`fp16_alt_from_fp32_value`](../../docs/core_catalog/bindings/number.lm2#L12921):**

  ```lm2
  number.float\fp16\fp16_alt_from_fp32_value(input_f)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Реализация основана на операциях с плавающей запятой, подобных IEEE (без предположений о режиме округления и без операций с денормализованными числами), и битовых преобразованиях между integer переменными и переменными с плавающей запятой.

  </details>

  **Реализация в заголовке:** [fp16.h:494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=ru#line-494) · [LMX adapter: number.lm2:12914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12914)

  Источник: [fp16.h:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=ru#line-487) · [LMX adapter: number.lm2:12914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12914) · [fp16.h:494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=ru#line-494) · [LMX adapter: number.lm2:12914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12914)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_fp16.ru.md#method-capi_787b339a01eaeb12).

  <a id="reading-method-capi_787b339a01eaeb12"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\fp16_alt_to_fp32_bits`](../../docs/core_catalog/bindings/number.lm2#L12987)

  Преобразование битового числа с плавающей запятой 16 в альтернативном format половинной точности ARM в битовом представлении в битное число с плавающей запятой 32 в format single precision IEEE в битовом представлении.

  **Форма вызова [`fp16_alt_to_fp32_bits`](../../docs/core_catalog/bindings/number.lm2#L12987):**

  ```lm2
  number.float\fp16\fp16_alt_to_fp32_bits(input_h)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: реализация не использует никаких операций с плавающей запятой.

  </details>

  **Реализация в заголовке:** [fp16.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=ru#line-319) · [LMX adapter: number.lm2:12980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12980)

  Источник: [fp16.h:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=ru#line-313) · [LMX adapter: number.lm2:12980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12980) · [fp16.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=ru#line-319) · [LMX adapter: number.lm2:12980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12980)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_fp16.ru.md#method-capi_e9c66d559c0d3541).

  <a id="reading-method-capi_e9c66d559c0d3541"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\fp16_alt_to_fp32_value`](../../docs/core_catalog/bindings/number.lm2#L12969)

  Преобразуйте битовое число с плавающей запятой 16 в альтернативном format половинной точности ARM в битовом представлении в битовое число с плавающей запятой 32 в format single precision IEEE.

  **Форма вызова [`fp16_alt_to_fp32_value`](../../docs/core_catalog/bindings/number.lm2#L12969):**

  ```lm2
  number.float\fp16\fp16_alt_to_fp32_value(input_h)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Реализация основана на операциях с плавающей запятой, подобных IEEE (без предположений о режиме округления и без операций с денормализованными числами), и битовых преобразованиях между integer переменными и переменными с плавающей запятой.

  </details>

  **Реализация в заголовке:** [fp16.h:392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=ru#line-392) · [LMX adapter: number.lm2:12962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12962)

  Источник: [fp16.h:385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=ru#line-385) · [LMX adapter: number.lm2:12962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12962) · [fp16.h:392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=ru#line-392) · [LMX adapter: number.lm2:12962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12962)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_fp16.ru.md#method-capi_d4fe9dfd00889900).

  <a id="reading-method-capi_d4fe9dfd00889900"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\fp16_ieee_from_fp32_value`](../../docs/core_catalog/bindings/number.lm2#L12928)

  Преобразование битового числа с плавающей запятой 32 в format single precision IEEE в битовое число с плавающей запятой 16 в format половинной точности IEEE в битовом представлении.

  **Форма вызова [`fp16_ieee_from_fp32_value`](../../docs/core_catalog/bindings/number.lm2#L12928):**

  ```lm2
  number.float\fp16\fp16_ieee_from_fp32_value(input_f)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Реализация основана на операциях с плавающей запятой, подобных IEEE (без предположений о режиме округления и без операций с денормализованными числами), и битовых преобразованиях между integer переменными и переменными с плавающей запятой.

  </details>

  **Реализация в заголовке:** [fp16.h:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=ru#line-256) · [LMX adapter: number.lm2:12914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12914)

  Источник: [fp16.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=ru#line-249) · [LMX adapter: number.lm2:12914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12914) · [fp16.h:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=ru#line-256) · [LMX adapter: number.lm2:12914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12914)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_fp16.ru.md#method-capi_e913ebfed223b8ee).

  <a id="reading-method-capi_e913ebfed223b8ee"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

  <a id="scenario-more_science_half_precision_storage"></a>
  **Хранение отсчёта в половинной точности**

  Упакуем отсчёт 1.5 в 16-битный формат IEEE 754 binary16 и восстановим его в float. Это значение представимо точно в обоих форматах.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/number.lm2"

  HalfPrecisionStorage:
      return: int
      run:
          stored :uint16_t number.float\fp16_ieee_from_fp32_value(1.5)
          restored :float number.float\fp16_ieee_to_fp32_value(stored)
          standard.assert(stored = 0x3E00)
          standard.assert(restored = 1.5)
          standard.puts("binary16 = 0x3E00; restored = 1.5")
          return: 0
  ```

  Код binary16 равен 0x3E00, восстановленный отсчёт — 1.5. Проверки показывают и представление в памяти, и отсутствие потери для выбранного входа.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_half_precision_storage.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_half_precision_storage.lm3&lang=ru&ref=main#line-1)

- [`number.float\fp16_ieee_to_fp32_bits`](../../docs/core_catalog/bindings/number.lm2#L12994)

  Преобразуйте битовое число с плавающей запятой 16 в format половинной точности IEEE в битовом представлении в битовое число с плавающей запятой 32 в format single precision IEEE в битовом представлении.

  **Форма вызова [`fp16_ieee_to_fp32_bits`](../../docs/core_catalog/bindings/number.lm2#L12994):**

  ```lm2
  number.float\fp16\fp16_ieee_to_fp32_bits(input_h)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: реализация не использует никаких операций с плавающей запятой.

  </details>

  **Реализация в заголовке:** [fp16.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=ru#line-33) · [LMX adapter: number.lm2:12980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12980)

  Источник: [fp16.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=ru#line-27) · [LMX adapter: number.lm2:12980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12980) · [fp16.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=ru#line-33) · [LMX adapter: number.lm2:12980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12980)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_fp16.ru.md#method-capi_28c5f578890d1dbf).

  <a id="reading-method-capi_28c5f578890d1dbf"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\fp16_ieee_to_fp32_value`](../../docs/core_catalog/bindings/number.lm2#L12976)

  Преобразуйте битовое число с плавающей запятой 16 в format половинной точности IEEE в битовом представлении в число с плавающей запятой 32 в format single precision IEEE.

  **Форма вызова [`fp16_ieee_to_fp32_value`](../../docs/core_catalog/bindings/number.lm2#L12976):**

  ```lm2
  number.float\fp16\fp16_ieee_to_fp32_value(input_h)
  ```

  <a id="worked-capi_489e42148ed8b5b6"></a>
  **Пример на LMX · `fp16_ieee_to_fp32_value`**

  Значение пикселя хранится в 16-битном формате IEEE 754. Прочитаем его как обычное число float.

  ```lm2
  bits :uint16_t 0x3800
  intensity :float number.float\fp16\fp16_ieee_to_fp32_value(bits)
  ```

  Код 0x3800 обозначает 0,5. Это половина единичной интенсивности.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Реализация основана на операциях с плавающей запятой, подобных IEEE (без предположений о режиме округления и без операций с денормализованными числами), и битовых преобразованиях между integer переменными и переменными с плавающей запятой.

  </details>

  **Реализация в заголовке:** [fp16.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=ru#line-115) · [LMX adapter: number.lm2:12962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12962)

  Источник: [fp16.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=ru#line-108) · [LMX adapter: number.lm2:12962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12962) · [fp16.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=ru#line-115) · [LMX adapter: number.lm2:12962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12962)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_fp16.ru.md#method-capi_489e42148ed8b5b6).

  <a id="reading-method-capi_489e42148ed8b5b6"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\lmx_fp16_alt_from_float`](../../docs/core_catalog/bindings/number.lm2#L12937)

  **Форма вызова [`lmx_fp16_alt_from_float`](../../docs/core_catalog/bindings/number.lm2#L12937):**

  ```lm2
  number.float\fp16\lmx_fp16_alt_from_float(input_value)
  ```

  **Реализация C:** [lmx_fp16.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnumeric_extra%2Fsrc%2Flmx_fp16.c&lang=ru#line-6)

  Источник: [lmx_fp16.h:8](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnumeric_extra%2Finclude%2Flmx_fp16.h&lang=ru#line-8) · [LMX adapter: number.lm2:12932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12932)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_fp16.ru.md#method-capi_116ba00baa7b24a7).

  <a id="reading-method-capi_116ba00baa7b24a7"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\lmx_fp16_alt_to_float`](../../docs/core_catalog/bindings/number.lm2#L12952)

  **Форма вызова [`lmx_fp16_alt_to_float`](../../docs/core_catalog/bindings/number.lm2#L12952):**

  ```lm2
  number.float\fp16\lmx_fp16_alt_to_float(input_encoded)
  ```

  **Реализация C:** [lmx_fp16.c:5](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnumeric_extra%2Fsrc%2Flmx_fp16.c&lang=ru#line-5)

  Источник: [lmx_fp16.h:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnumeric_extra%2Finclude%2Flmx_fp16.h&lang=ru#line-7) · [LMX adapter: number.lm2:12947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12947)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_fp16.ru.md#method-capi_21e753e6992e30af).

  <a id="reading-method-capi_21e753e6992e30af"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\lmx_fp16_ieee_from_float`](../../docs/core_catalog/bindings/number.lm2#L12942)

  **Форма вызова [`lmx_fp16_ieee_from_float`](../../docs/core_catalog/bindings/number.lm2#L12942):**

  ```lm2
  number.float\fp16\lmx_fp16_ieee_from_float(input_value)
  ```

  **Реализация C:** [lmx_fp16.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnumeric_extra%2Fsrc%2Flmx_fp16.c&lang=ru#line-4)

  Источник: [lmx_fp16.h:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnumeric_extra%2Finclude%2Flmx_fp16.h&lang=ru#line-6) · [LMX adapter: number.lm2:12932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12932)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_fp16.ru.md#method-capi_13a34a69631f0371).

  <a id="reading-method-capi_13a34a69631f0371"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\lmx_fp16_ieee_to_float`](../../docs/core_catalog/bindings/number.lm2#L12958)

  Явные скалярные записи C только для заголовка FP16; родная половина ABI не нужна.

  **Форма вызова [`lmx_fp16_ieee_to_float`](../../docs/core_catalog/bindings/number.lm2#L12958):**

  ```lm2
  number.float\fp16\lmx_fp16_ieee_to_float(input_encoded)
  ```

  **Реализация C:** [lmx_fp16.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnumeric_extra%2Fsrc%2Flmx_fp16.c&lang=ru#line-3)

  Источник: [lmx_fp16.h:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnumeric_extra%2Finclude%2Flmx_fp16.h&lang=ru#line-4) · [LMX adapter: number.lm2:12947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12947) · [lmx_fp16.h:5](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnumeric_extra%2Finclude%2Flmx_fp16.h&lang=ru#line-5) · [LMX adapter: number.lm2:12947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12947)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_fp16.ru.md#method-capi_e39a35e284e54833).

  <a id="reading-method-capi_e39a35e284e54833"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

<a id="example-capi_e39a35e284e54833"></a>
#### Пример на LMX · `lmx_fp16_ieee_to_float`

В файле число записано в 16-битном формате IEEE binary16. Прочитаем битовую комбинацию `0x3E00` и преобразуем в `float`.

```lm2
DecodeHalf:
    return: float
    run:
        bits :uint16_t 0x3E00
        return: number.float\fp16\lmx_fp16_ieee_to_float(bits)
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

- [`number.float\f32_roundToInt`](../../docs/core_catalog/bindings/number.lm2#L14228)

  **Форма вызова [`f32_roundToInt`](../../docs/core_catalog/bindings/number.lm2#L14228):**

  ```lm2
  number.float\softfloat\f32_roundToInt(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [f32_roundToInt.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_roundToInt.c&lang=ru#line-44)

  Источник: [softfloat.h:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-191) · [LMX adapter: number.lm2:14219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14219) · [f32_roundToInt.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_roundToInt.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_4994121b4e3246b2).

  <a id="reading-method-capi_4994121b4e3246b2"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\f32_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L13524)

  **Форма вызова [`f32_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L13524):**

  ```lm2
  number.float\softfloat\f32_to_extF80(input_arg1)
  ```

  **Реализация C:** [f32_to_extF80.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_extF80.c&lang=ru#line-44)

  Источник: [softfloat.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-186) · [LMX adapter: number.lm2:13519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13519) · [f32_to_extF80.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_extF80.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_849c49e7bb0fc719).

  <a id="reading-method-capi_849c49e7bb0fc719"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\f32_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L14203)

  **Форма вызова [`f32_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L14203):**

  ```lm2
  number.float\softfloat\f32_to_extF80M(input_arg1 input_arg2)
  ```

  **Реализация C — варианты исходников:** [f32_to_extF80M.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_extF80M.c&lang=ru#line-46) · [f32_to_extF80M.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_extF80M.c&lang=ru#line-55)

  Источник: [softfloat.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-189) · [LMX adapter: number.lm2:14197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14197) · [f32_to_extF80M.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_extF80M.c&lang=ru#line-46)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_66e23123cc04b97a).

  <a id="reading-method-capi_66e23123cc04b97a"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\f32_to_f128`](../../docs/core_catalog/bindings/number.lm2#L13533)

  **Форма вызова [`f32_to_f128`](../../docs/core_catalog/bindings/number.lm2#L13533):**

  ```lm2
  number.float\softfloat\f32_to_f128(input_arg1)
  ```

  **Реализация C:** [f32_to_f128.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_f128.c&lang=ru#line-44)

  Источник: [softfloat.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-187) · [LMX adapter: number.lm2:13528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13528) · [f32_to_f128.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_f128.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_3e1627ba868a04fc).

  <a id="reading-method-capi_3e1627ba868a04fc"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\f32_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L14214)

  **Форма вызова [`f32_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L14214):**

  ```lm2
  number.float\softfloat\f32_to_f128M(input_arg1 input_arg2)
  ```

  **Реализация C — варианты исходников:** [f32_to_f128M.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_f128M.c&lang=ru#line-46) · [f32_to_f128M.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_f128M.c&lang=ru#line-55)

  Источник: [softfloat.h:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-190) · [LMX adapter: number.lm2:14208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14208) · [f32_to_f128M.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_f128M.c&lang=ru#line-46)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_89df8c77abc0ff83).

  <a id="reading-method-capi_89df8c77abc0ff83"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\f32_to_f16`](../../docs/core_catalog/bindings/number.lm2#L13542)

  **Форма вызова [`f32_to_f16`](../../docs/core_catalog/bindings/number.lm2#L13542):**

  ```lm2
  number.float\softfloat\f32_to_f16(input_arg1)
  ```

  <a id="worked-capi_28aad585384401b0"></a>
  **Пример на LMX · `f32_to_f16`**

  Соберём входные данные для `f32_to_f16` в одном описании метода.

  ```lm2
  ReadF32ToF16:
      inputFloat32T1 :number.float\softfloat\float32_t
      return: number.float\softfloat\float16_t
      run:
          return: number.float\softfloat\f32_to_f16(inputFloat32T1)
  ```

  При вызове `run` получим значение типа `float16_t`. Его можно передать следующему методу с таким же типом входа.

  **Реализация C:** [f32_to_f16.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_f16.c&lang=ru#line-44)

  Источник: [softfloat.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-183) · [LMX adapter: number.lm2:13537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13537) · [f32_to_f16.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_f16.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_28aad585384401b0).

  <a id="reading-method-capi_28aad585384401b0"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\f32_to_f64`](../../docs/core_catalog/bindings/number.lm2#L13551)

  **Форма вызова [`f32_to_f64`](../../docs/core_catalog/bindings/number.lm2#L13551):**

  ```lm2
  number.float\softfloat\f32_to_f64(input_arg1)
  ```

  **Реализация C:** [f32_to_f64.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_f64.c&lang=ru#line-44)

  Источник: [softfloat.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-184) · [LMX adapter: number.lm2:13546](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13546) · [f32_to_f64.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_f64.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_7db3420859b1d046).

  <a id="reading-method-capi_7db3420859b1d046"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\f32_to_i32`](../../docs/core_catalog/bindings/number.lm2#L14241)

  **Форма вызова [`f32_to_i32`](../../docs/core_catalog/bindings/number.lm2#L14241):**

  ```lm2
  number.float\softfloat\f32_to_i32(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [f32_to_i32.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_i32.c&lang=ru#line-44)

  Источник: [softfloat.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-177) · [LMX adapter: number.lm2:14232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14232) · [f32_to_i32.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_i32.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_0b828faba2b87286).

  <a id="reading-method-capi_0b828faba2b87286"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\f32_to_i32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14159)

  **Форма вызова [`f32_to_i32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14159):**

  ```lm2
  number.float\softfloat\f32_to_i32_r_minMag(input_arg1 input_arg2)
  ```

  **Реализация C:** [f32_to_i32_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_i32_r_minMag.c&lang=ru#line-44)

  Источник: [softfloat.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-181) · [LMX adapter: number.lm2:14152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14152) · [f32_to_i32_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_i32_r_minMag.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_63eb69b936060ee4).

  <a id="reading-method-capi_63eb69b936060ee4"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\f32_to_i64`](../../docs/core_catalog/bindings/number.lm2#L14254)

  **Форма вызова [`f32_to_i64`](../../docs/core_catalog/bindings/number.lm2#L14254):**

  ```lm2
  number.float\softfloat\f32_to_i64(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [f32_to_i64.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_i64.c&lang=ru#line-44)

  Источник: [softfloat.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-178) · [LMX adapter: number.lm2:14245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14245) · [f32_to_i64.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_i64.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_ddb89d6aa8b44a28).

  <a id="reading-method-capi_ddb89d6aa8b44a28"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\f32_to_i64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14170)

  **Форма вызова [`f32_to_i64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14170):**

  ```lm2
  number.float\softfloat\f32_to_i64_r_minMag(input_arg1 input_arg2)
  ```

  **Реализация C:** [f32_to_i64_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_i64_r_minMag.c&lang=ru#line-44)

  Источник: [softfloat.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-182) · [LMX adapter: number.lm2:14163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14163) · [f32_to_i64_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_i64_r_minMag.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_3f52f440eb3a21f2).

  <a id="reading-method-capi_3f52f440eb3a21f2"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\f32_to_ui32`](../../docs/core_catalog/bindings/number.lm2#L14267)

  **Форма вызова [`f32_to_ui32`](../../docs/core_catalog/bindings/number.lm2#L14267):**

  ```lm2
  number.float\softfloat\f32_to_ui32(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [f32_to_ui32.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_ui32.c&lang=ru#line-44)

  Источник: [softfloat.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-175) · [LMX adapter: number.lm2:14258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14258) · [f32_to_ui32.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_ui32.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_2028477b5d6154df).

  <a id="reading-method-capi_2028477b5d6154df"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\f32_to_ui32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14181)

  **Форма вызова [`f32_to_ui32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14181):**

  ```lm2
  number.float\softfloat\f32_to_ui32_r_minMag(input_arg1 input_arg2)
  ```

  **Реализация C:** [f32_to_ui32_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_ui32_r_minMag.c&lang=ru#line-44)

  Источник: [softfloat.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-179) · [LMX adapter: number.lm2:14174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14174) · [f32_to_ui32_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_ui32_r_minMag.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_98a289244468c645).

  <a id="reading-method-capi_98a289244468c645"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\f32_to_ui64`](../../docs/core_catalog/bindings/number.lm2#L14280)

  **Форма вызова [`f32_to_ui64`](../../docs/core_catalog/bindings/number.lm2#L14280):**

  ```lm2
  number.float\softfloat\f32_to_ui64(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [f32_to_ui64.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_ui64.c&lang=ru#line-44)

  Источник: [softfloat.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-176) · [LMX adapter: number.lm2:14271](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14271) · [f32_to_ui64.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_ui64.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_d8aa5f118dccb1ad).

  <a id="reading-method-capi_d8aa5f118dccb1ad"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\f32_to_ui64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14192)

  **Форма вызова [`f32_to_ui64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14192):**

  ```lm2
  number.float\softfloat\f32_to_ui64_r_minMag(input_arg1 input_arg2)
  ```

  **Реализация C:** [f32_to_ui64_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_ui64_r_minMag.c&lang=ru#line-44)

  Источник: [softfloat.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-180) · [LMX adapter: number.lm2:14185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14185) · [f32_to_ui64_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_ui64_r_minMag.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_236609e67e664ff8).

  <a id="reading-method-capi_236609e67e664ff8"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

<a id="family-f64"></a>
### Формат binary64

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1` | Исходное число; в формах с `M` передаётся адрес 80-/128-битного представления. |
| `arg2`, `arg3` | Для `to_i*`, `to_ui*` и `roundToInt`: `arg2` — режим округления, `arg3` — `exact` (отмечать потерю точности). У `_r_minMag` режим фиксирован, `exact` передаётся как `arg2`. |
| `arg2` | Для `to_extF80M`/`to_f128M` `arg2` — выходное представление; у `M_roundToInt` результат записывается через `arg4`. |

- [`number.float\f64_roundToInt`](../../docs/core_catalog/bindings/number.lm2#L14361)

  **Форма вызова [`f64_roundToInt`](../../docs/core_catalog/bindings/number.lm2#L14361):**

  ```lm2
  number.float\softfloat\f64_roundToInt(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [f64_roundToInt.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_roundToInt.c&lang=ru#line-44)

  Источник: [softfloat.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-226) · [LMX adapter: number.lm2:14352](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14352) · [f64_roundToInt.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_roundToInt.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_4819eb8bf0337227).

  <a id="reading-method-capi_4819eb8bf0337227"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\f64_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L13664)

  **Форма вызова [`f64_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L13664):**

  ```lm2
  number.float\softfloat\f64_to_extF80(input_arg1)
  ```

  **Реализация C:** [f64_to_extF80.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_extF80.c&lang=ru#line-44)

  Источник: [softfloat.h:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-221) · [LMX adapter: number.lm2:13659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13659) · [f64_to_extF80.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_extF80.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_38eafd6b6a8d08af).

  <a id="reading-method-capi_38eafd6b6a8d08af"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\f64_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L14336)

  **Форма вызова [`f64_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L14336):**

  ```lm2
  number.float\softfloat\f64_to_extF80M(input_arg1 input_arg2)
  ```

  **Реализация C — варианты исходников:** [f64_to_extF80M.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_extF80M.c&lang=ru#line-46) · [f64_to_extF80M.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_extF80M.c&lang=ru#line-55)

  Источник: [softfloat.h:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-224) · [LMX adapter: number.lm2:14330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14330) · [f64_to_extF80M.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_extF80M.c&lang=ru#line-46)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_aca2746ce08ddcac).

  <a id="reading-method-capi_aca2746ce08ddcac"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\f64_to_f128`](../../docs/core_catalog/bindings/number.lm2#L13673)

  **Форма вызова [`f64_to_f128`](../../docs/core_catalog/bindings/number.lm2#L13673):**

  ```lm2
  number.float\softfloat\f64_to_f128(input_arg1)
  ```

  **Реализация C:** [f64_to_f128.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_f128.c&lang=ru#line-44)

  Источник: [softfloat.h:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-222) · [LMX adapter: number.lm2:13668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13668) · [f64_to_f128.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_f128.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_ea491535809c2176).

  <a id="reading-method-capi_ea491535809c2176"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\f64_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L14347)

  **Форма вызова [`f64_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L14347):**

  ```lm2
  number.float\softfloat\f64_to_f128M(input_arg1 input_arg2)
  ```

  **Реализация C — варианты исходников:** [f64_to_f128M.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_f128M.c&lang=ru#line-46) · [f64_to_f128M.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_f128M.c&lang=ru#line-55)

  Источник: [softfloat.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-225) · [LMX adapter: number.lm2:14341](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14341) · [f64_to_f128M.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_f128M.c&lang=ru#line-46)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_3350cba54d40e24a).

  <a id="reading-method-capi_3350cba54d40e24a"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\f64_to_f16`](../../docs/core_catalog/bindings/number.lm2#L13682)

  **Форма вызова [`f64_to_f16`](../../docs/core_catalog/bindings/number.lm2#L13682):**

  ```lm2
  number.float\softfloat\f64_to_f16(input_arg1)
  ```

  <a id="worked-capi_daba76c8b437021a"></a>
  **Пример на LMX · `f64_to_f16`**

  Соберём входные данные для `f64_to_f16` в одном описании метода.

  ```lm2
  ReadF64ToF16:
      inputFloat64T1 :number.float\softfloat\float64_t
      return: number.float\softfloat\float16_t
      run:
          return: number.float\softfloat\f64_to_f16(inputFloat64T1)
  ```

  При вызове `run` получим значение типа `float16_t`. Его можно передать следующему методу с таким же типом входа.

  **Реализация C:** [f64_to_f16.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_f16.c&lang=ru#line-44)

  Источник: [softfloat.h:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-218) · [LMX adapter: number.lm2:13677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13677) · [f64_to_f16.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_f16.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_daba76c8b437021a).

  <a id="reading-method-capi_daba76c8b437021a"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\f64_to_f32`](../../docs/core_catalog/bindings/number.lm2#L13691)

  **Форма вызова [`f64_to_f32`](../../docs/core_catalog/bindings/number.lm2#L13691):**

  ```lm2
  number.float\softfloat\f64_to_f32(input_arg1)
  ```

  **Реализация C:** [f64_to_f32.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_f32.c&lang=ru#line-44)

  Источник: [softfloat.h:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-219) · [LMX adapter: number.lm2:13686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13686) · [f64_to_f32.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_f32.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_2469eaac1af29340).

  <a id="reading-method-capi_2469eaac1af29340"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\f64_to_i32`](../../docs/core_catalog/bindings/number.lm2#L14374)

  **Форма вызова [`f64_to_i32`](../../docs/core_catalog/bindings/number.lm2#L14374):**

  ```lm2
  number.float\softfloat\f64_to_i32(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [f64_to_i32.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_i32.c&lang=ru#line-44)

  Источник: [softfloat.h:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-212) · [LMX adapter: number.lm2:14365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14365) · [f64_to_i32.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_i32.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_b39fc24050b99e8f).

  <a id="reading-method-capi_b39fc24050b99e8f"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\f64_to_i32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14292)

  **Форма вызова [`f64_to_i32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14292):**

  ```lm2
  number.float\softfloat\f64_to_i32_r_minMag(input_arg1 input_arg2)
  ```

  **Реализация C:** [f64_to_i32_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_i32_r_minMag.c&lang=ru#line-44)

  Источник: [softfloat.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-216) · [LMX adapter: number.lm2:14285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14285) · [f64_to_i32_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_i32_r_minMag.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_4c7ece6c702a4992).

  <a id="reading-method-capi_4c7ece6c702a4992"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\f64_to_i64`](../../docs/core_catalog/bindings/number.lm2#L14387)

  **Форма вызова [`f64_to_i64`](../../docs/core_catalog/bindings/number.lm2#L14387):**

  ```lm2
  number.float\softfloat\f64_to_i64(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [f64_to_i64.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_i64.c&lang=ru#line-44)

  Источник: [softfloat.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-213) · [LMX adapter: number.lm2:14378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14378) · [f64_to_i64.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_i64.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_54311251a136ed87).

  <a id="reading-method-capi_54311251a136ed87"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\f64_to_i64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14303)

  **Форма вызова [`f64_to_i64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14303):**

  ```lm2
  number.float\softfloat\f64_to_i64_r_minMag(input_arg1 input_arg2)
  ```

  **Реализация C:** [f64_to_i64_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_i64_r_minMag.c&lang=ru#line-44)

  Источник: [softfloat.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-217) · [LMX adapter: number.lm2:14296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14296) · [f64_to_i64_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_i64_r_minMag.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_0970eaa65dfa1645).

  <a id="reading-method-capi_0970eaa65dfa1645"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\f64_to_ui32`](../../docs/core_catalog/bindings/number.lm2#L14400)

  **Форма вызова [`f64_to_ui32`](../../docs/core_catalog/bindings/number.lm2#L14400):**

  ```lm2
  number.float\softfloat\f64_to_ui32(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [f64_to_ui32.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_ui32.c&lang=ru#line-44)

  Источник: [softfloat.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-210) · [LMX adapter: number.lm2:14391](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14391) · [f64_to_ui32.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_ui32.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_47df121659794e20).

  <a id="reading-method-capi_47df121659794e20"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\f64_to_ui32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14314)

  **Форма вызова [`f64_to_ui32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14314):**

  ```lm2
  number.float\softfloat\f64_to_ui32_r_minMag(input_arg1 input_arg2)
  ```

  **Реализация C:** [f64_to_ui32_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_ui32_r_minMag.c&lang=ru#line-44)

  Источник: [softfloat.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-214) · [LMX adapter: number.lm2:14307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14307) · [f64_to_ui32_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_ui32_r_minMag.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_bb35110b97238306).

  <a id="reading-method-capi_bb35110b97238306"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\f64_to_ui64`](../../docs/core_catalog/bindings/number.lm2#L14413)

  **Форма вызова [`f64_to_ui64`](../../docs/core_catalog/bindings/number.lm2#L14413):**

  ```lm2
  number.float\softfloat\f64_to_ui64(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [f64_to_ui64.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_ui64.c&lang=ru#line-44)

  Источник: [softfloat.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-211) · [LMX adapter: number.lm2:14404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14404) · [f64_to_ui64.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_ui64.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_3dff10b9188e7a36).

  <a id="reading-method-capi_3dff10b9188e7a36"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\f64_to_ui64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14325)

  **Форма вызова [`f64_to_ui64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L14325):**

  ```lm2
  number.float\softfloat\f64_to_ui64_r_minMag(input_arg1 input_arg2)
  ```

  **Реализация C:** [f64_to_ui64_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_ui64_r_minMag.c&lang=ru#line-44)

  Источник: [softfloat.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-215) · [LMX adapter: number.lm2:14318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14318) · [f64_to_ui64_r_minMag.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_ui64_r_minMag.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_7a3ff5f38ab3dadf).

  <a id="reading-method-capi_7a3ff5f38ab3dadf"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

<a id="family-integers"></a>
### Целые числа

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1` | Целое входное значение соответствующей знаковости и разрядности. |
| `arg2` | В `to_extF80M`/`to_f128M` — место для выходного представления; прочие формы возвращают число значением. |

- [`number.float\i32_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L13710)

  **Форма вызова [`i32_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L13710):**

  ```lm2
  number.float\softfloat\i32_to_extF80(input_arg1)
  ```

  **Реализация C:** [i32_to_extF80.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_extF80.c&lang=ru#line-43)

  Источник: [softfloat.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-122) · [LMX adapter: number.lm2:13705](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13705) · [i32_to_extF80.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_extF80.c&lang=ru#line-43)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_10b19992bd17699f).

  <a id="reading-method-capi_10b19992bd17699f"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\i32_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L14424)

  **Форма вызова [`i32_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L14424):**

  ```lm2
  number.float\softfloat\i32_to_extF80M(input_arg1 input_arg2)
  ```

  **Реализация C — варианты исходников:** [i32_to_extF80M.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_extF80M.c&lang=ru#line-44) · [i32_to_extF80M.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_extF80M.c&lang=ru#line-53)

  Источник: [softfloat.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-125) · [LMX adapter: number.lm2:14418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14418) · [i32_to_extF80M.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_extF80M.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_fcb4719d2ce6005d).

  <a id="reading-method-capi_fcb4719d2ce6005d"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\i32_to_f128`](../../docs/core_catalog/bindings/number.lm2#L13719)

  **Форма вызова [`i32_to_f128`](../../docs/core_catalog/bindings/number.lm2#L13719):**

  ```lm2
  number.float\softfloat\i32_to_f128(input_arg1)
  ```

  **Реализация C:** [i32_to_f128.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_f128.c&lang=ru#line-42)

  Источник: [softfloat.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-123) · [LMX adapter: number.lm2:13714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13714) · [i32_to_f128.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_f128.c&lang=ru#line-42)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_5af0a93eec380674).

  <a id="reading-method-capi_5af0a93eec380674"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\i32_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L14435)

  **Форма вызова [`i32_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L14435):**

  ```lm2
  number.float\softfloat\i32_to_f128M(input_arg1 input_arg2)
  ```

  **Реализация C — варианты исходников:** [i32_to_f128M.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_f128M.c&lang=ru#line-44) · [i32_to_f128M.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_f128M.c&lang=ru#line-53)

  Источник: [softfloat.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-126) · [LMX adapter: number.lm2:14429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14429) · [i32_to_f128M.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_f128M.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_df25cf787b40def7).

  <a id="reading-method-capi_df25cf787b40def7"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\i32_to_f16`](../../docs/core_catalog/bindings/number.lm2#L13728)

  **Форма вызова [`i32_to_f16`](../../docs/core_catalog/bindings/number.lm2#L13728):**

  ```lm2
  number.float\softfloat\i32_to_f16(input_arg1)
  ```

  <a id="worked-capi_22bda176c9691dbc"></a>
  **Пример на LMX · `i32_to_f16`**

  Соберём входные данные для `i32_to_f16` в одном описании метода.

  ```lm2
  ReadI32ToF16:
      inputInt32T1 :int32_t
      return: number.float\softfloat\float16_t
      run:
          return: number.float\softfloat\i32_to_f16(inputInt32T1)
  ```

  При вызове `run` получим значение типа `float16_t`. Его можно передать следующему методу с таким же типом входа.

  **Реализация C:** [i32_to_f16.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_f16.c&lang=ru#line-43)

  Источник: [softfloat.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-118) · [LMX adapter: number.lm2:13723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13723) · [i32_to_f16.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_f16.c&lang=ru#line-43)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_22bda176c9691dbc).

  <a id="reading-method-capi_22bda176c9691dbc"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\i32_to_f32`](../../docs/core_catalog/bindings/number.lm2#L13737)

  **Форма вызова [`i32_to_f32`](../../docs/core_catalog/bindings/number.lm2#L13737):**

  ```lm2
  number.float\softfloat\i32_to_f32(input_arg1)
  ```

  **Реализация C:** [i32_to_f32.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_f32.c&lang=ru#line-43)

  Источник: [softfloat.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-119) · [LMX adapter: number.lm2:13732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13732) · [i32_to_f32.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_f32.c&lang=ru#line-43)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_5ed3a4857704fb89).

  <a id="reading-method-capi_5ed3a4857704fb89"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\i32_to_f64`](../../docs/core_catalog/bindings/number.lm2#L13746)

  **Форма вызова [`i32_to_f64`](../../docs/core_catalog/bindings/number.lm2#L13746):**

  ```lm2
  number.float\softfloat\i32_to_f64(input_arg1)
  ```

  **Реализация C:** [i32_to_f64.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_f64.c&lang=ru#line-43)

  Источник: [softfloat.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-120) · [LMX adapter: number.lm2:13741](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13741) · [i32_to_f64.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_f64.c&lang=ru#line-43)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_1a08f820bca338b0).

  <a id="reading-method-capi_1a08f820bca338b0"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\i64_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L13756)

  **Форма вызова [`i64_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L13756):**

  ```lm2
  number.float\softfloat\i64_to_extF80(input_arg1)
  ```

  **Реализация C:** [i64_to_extF80.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_extF80.c&lang=ru#line-43)

  Источник: [softfloat.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-131) · [LMX adapter: number.lm2:13751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13751) · [i64_to_extF80.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_extF80.c&lang=ru#line-43)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_f78e2183c87fc9ea).

  <a id="reading-method-capi_f78e2183c87fc9ea"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\i64_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L14446)

  **Форма вызова [`i64_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L14446):**

  ```lm2
  number.float\softfloat\i64_to_extF80M(input_arg1 input_arg2)
  ```

  **Реализация C — варианты исходников:** [i64_to_extF80M.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_extF80M.c&lang=ru#line-44) · [i64_to_extF80M.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_extF80M.c&lang=ru#line-53)

  Источник: [softfloat.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-134) · [LMX adapter: number.lm2:14440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14440) · [i64_to_extF80M.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_extF80M.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_5863428645b2266f).

  <a id="reading-method-capi_5863428645b2266f"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\i64_to_f128`](../../docs/core_catalog/bindings/number.lm2#L13765)

  **Форма вызова [`i64_to_f128`](../../docs/core_catalog/bindings/number.lm2#L13765):**

  ```lm2
  number.float\softfloat\i64_to_f128(input_arg1)
  ```

  **Реализация C:** [i64_to_f128.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_f128.c&lang=ru#line-42)

  Источник: [softfloat.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-132) · [LMX adapter: number.lm2:13760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13760) · [i64_to_f128.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_f128.c&lang=ru#line-42)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_7c4d4013721787be).

  <a id="reading-method-capi_7c4d4013721787be"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\i64_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L14457)

  **Форма вызова [`i64_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L14457):**

  ```lm2
  number.float\softfloat\i64_to_f128M(input_arg1 input_arg2)
  ```

  **Реализация C — варианты исходников:** [i64_to_f128M.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_f128M.c&lang=ru#line-44) · [i64_to_f128M.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_f128M.c&lang=ru#line-53)

  Источник: [softfloat.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-135) · [LMX adapter: number.lm2:14451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14451) · [i64_to_f128M.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_f128M.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_42151f4d9d1e3575).

  <a id="reading-method-capi_42151f4d9d1e3575"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\i64_to_f16`](../../docs/core_catalog/bindings/number.lm2#L13774)

  **Форма вызова [`i64_to_f16`](../../docs/core_catalog/bindings/number.lm2#L13774):**

  ```lm2
  number.float\softfloat\i64_to_f16(input_arg1)
  ```

  **Реализация C:** [i64_to_f16.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_f16.c&lang=ru#line-43)

  Источник: [softfloat.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-127) · [LMX adapter: number.lm2:13769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13769) · [i64_to_f16.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_f16.c&lang=ru#line-43)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_032dcfbe10dfe46c).

  <a id="reading-method-capi_032dcfbe10dfe46c"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\i64_to_f32`](../../docs/core_catalog/bindings/number.lm2#L13783)

  **Форма вызова [`i64_to_f32`](../../docs/core_catalog/bindings/number.lm2#L13783):**

  ```lm2
  number.float\softfloat\i64_to_f32(input_arg1)
  ```

  **Реализация C:** [i64_to_f32.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_f32.c&lang=ru#line-43)

  Источник: [softfloat.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-128) · [LMX adapter: number.lm2:13778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13778) · [i64_to_f32.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_f32.c&lang=ru#line-43)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_081060c4cf847de7).

  <a id="reading-method-capi_081060c4cf847de7"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\i64_to_f64`](../../docs/core_catalog/bindings/number.lm2#L13792)

  **Форма вызова [`i64_to_f64`](../../docs/core_catalog/bindings/number.lm2#L13792):**

  ```lm2
  number.float\softfloat\i64_to_f64(input_arg1)
  ```

  **Реализация C:** [i64_to_f64.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_f64.c&lang=ru#line-43)

  Источник: [softfloat.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-129) · [LMX adapter: number.lm2:13787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13787) · [i64_to_f64.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_f64.c&lang=ru#line-43)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_1a54e23e7563eaa6).

  <a id="reading-method-capi_1a54e23e7563eaa6"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\ui32_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L15028)

  **Форма вызова [`ui32_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L15028):**

  ```lm2
  number.float\softfloat\ui32_to_extF80(input_arg1)
  ```

  **Реализация C:** [ui32_to_extF80.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_extF80.c&lang=ru#line-42)

  Источник: [softfloat.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-104) · [LMX adapter: number.lm2:15023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-15023) · [ui32_to_extF80.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_extF80.c&lang=ru#line-42)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_722ab3432edc31dc).

  <a id="reading-method-capi_722ab3432edc31dc"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\ui32_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L14831)

  **Форма вызова [`ui32_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L14831):**

  ```lm2
  number.float\softfloat\ui32_to_extF80M(input_arg1 input_arg2)
  ```

  **Реализация C — варианты исходников:** [ui32_to_extF80M.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_extF80M.c&lang=ru#line-44) · [ui32_to_extF80M.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_extF80M.c&lang=ru#line-53)

  Источник: [softfloat.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-107) · [LMX adapter: number.lm2:14825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14825) · [ui32_to_extF80M.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_extF80M.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_282ff5ae017532f1).

  <a id="reading-method-capi_282ff5ae017532f1"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\ui32_to_f128`](../../docs/core_catalog/bindings/number.lm2#L15037)

  **Форма вызова [`ui32_to_f128`](../../docs/core_catalog/bindings/number.lm2#L15037):**

  ```lm2
  number.float\softfloat\ui32_to_f128(input_arg1)
  ```

  **Реализация C:** [ui32_to_f128.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_f128.c&lang=ru#line-42)

  Источник: [softfloat.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-105) · [LMX adapter: number.lm2:15032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-15032) · [ui32_to_f128.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_f128.c&lang=ru#line-42)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_b2a4324e0d66d0a3).

  <a id="reading-method-capi_b2a4324e0d66d0a3"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\ui32_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L14842)

  **Форма вызова [`ui32_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L14842):**

  ```lm2
  number.float\softfloat\ui32_to_f128M(input_arg1 input_arg2)
  ```

  **Реализация C — варианты исходников:** [ui32_to_f128M.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_f128M.c&lang=ru#line-44) · [ui32_to_f128M.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_f128M.c&lang=ru#line-53)

  Источник: [softfloat.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-108) · [LMX adapter: number.lm2:14836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14836) · [ui32_to_f128M.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_f128M.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_ee11b7af19d433fd).

  <a id="reading-method-capi_ee11b7af19d433fd"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\ui32_to_f16`](../../docs/core_catalog/bindings/number.lm2#L15046)

  **Форма вызова [`ui32_to_f16`](../../docs/core_catalog/bindings/number.lm2#L15046):**

  ```lm2
  number.float\softfloat\ui32_to_f16(input_arg1)
  ```

  **Реализация C:** [ui32_to_f16.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_f16.c&lang=ru#line-42)

  Источник: [softfloat.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-100) · [LMX adapter: number.lm2:15041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-15041) · [ui32_to_f16.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_f16.c&lang=ru#line-42)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_8bfbdb6e8f845964).

  <a id="reading-method-capi_8bfbdb6e8f845964"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\ui32_to_f32`](../../docs/core_catalog/bindings/number.lm2#L15055)

  **Форма вызова [`ui32_to_f32`](../../docs/core_catalog/bindings/number.lm2#L15055):**

  ```lm2
  number.float\softfloat\ui32_to_f32(input_arg1)
  ```

  **Реализация C:** [ui32_to_f32.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_f32.c&lang=ru#line-42)

  Источник: [softfloat.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-101) · [LMX adapter: number.lm2:15050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-15050) · [ui32_to_f32.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_f32.c&lang=ru#line-42)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_99742a7a9cfc8820).

  <a id="reading-method-capi_99742a7a9cfc8820"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\ui32_to_f64`](../../docs/core_catalog/bindings/number.lm2#L15064)

  **Форма вызова [`ui32_to_f64`](../../docs/core_catalog/bindings/number.lm2#L15064):**

  ```lm2
  number.float\softfloat\ui32_to_f64(input_arg1)
  ```

  **Реализация C:** [ui32_to_f64.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_f64.c&lang=ru#line-42)

  Источник: [softfloat.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-102) · [LMX adapter: number.lm2:15059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-15059) · [ui32_to_f64.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_f64.c&lang=ru#line-42)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_52f05f046b9e3296).

  <a id="reading-method-capi_52f05f046b9e3296"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\ui64_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L15074)

  **Форма вызова [`ui64_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L15074):**

  ```lm2
  number.float\softfloat\ui64_to_extF80(input_arg1)
  ```

  **Реализация C:** [ui64_to_extF80.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_extF80.c&lang=ru#line-42)

  Источник: [softfloat.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-113) · [LMX adapter: number.lm2:15069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-15069) · [ui64_to_extF80.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_extF80.c&lang=ru#line-42)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_e8bdc436e2c60340).

  <a id="reading-method-capi_e8bdc436e2c60340"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\ui64_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L14853)

  **Форма вызова [`ui64_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L14853):**

  ```lm2
  number.float\softfloat\ui64_to_extF80M(input_arg1 input_arg2)
  ```

  **Реализация C — варианты исходников:** [ui64_to_extF80M.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_extF80M.c&lang=ru#line-44) · [ui64_to_extF80M.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_extF80M.c&lang=ru#line-53)

  Источник: [softfloat.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-116) · [LMX adapter: number.lm2:14847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14847) · [ui64_to_extF80M.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_extF80M.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_2f3df2b04b59a405).

  <a id="reading-method-capi_2f3df2b04b59a405"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\ui64_to_f128`](../../docs/core_catalog/bindings/number.lm2#L15083)

  **Форма вызова [`ui64_to_f128`](../../docs/core_catalog/bindings/number.lm2#L15083):**

  ```lm2
  number.float\softfloat\ui64_to_f128(input_arg1)
  ```

  **Реализация C:** [ui64_to_f128.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_f128.c&lang=ru#line-42)

  Источник: [softfloat.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-114) · [LMX adapter: number.lm2:15078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-15078) · [ui64_to_f128.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_f128.c&lang=ru#line-42)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_e31075d1ac295b39).

  <a id="reading-method-capi_e31075d1ac295b39"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\ui64_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L14864)

  **Форма вызова [`ui64_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L14864):**

  ```lm2
  number.float\softfloat\ui64_to_f128M(input_arg1 input_arg2)
  ```

  **Реализация C — варианты исходников:** [ui64_to_f128M.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_f128M.c&lang=ru#line-44) · [ui64_to_f128M.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_f128M.c&lang=ru#line-53)

  Источник: [softfloat.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-117) · [LMX adapter: number.lm2:14858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14858) · [ui64_to_f128M.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_f128M.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_b5e816686d88197b).

  <a id="reading-method-capi_b5e816686d88197b"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\ui64_to_f16`](../../docs/core_catalog/bindings/number.lm2#L15092)

  **Форма вызова [`ui64_to_f16`](../../docs/core_catalog/bindings/number.lm2#L15092):**

  ```lm2
  number.float\softfloat\ui64_to_f16(input_arg1)
  ```

  **Реализация C:** [ui64_to_f16.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_f16.c&lang=ru#line-42)

  Источник: [softfloat.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-109) · [LMX adapter: number.lm2:15087](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-15087) · [ui64_to_f16.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_f16.c&lang=ru#line-42)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_2eae39082113d72b).

  <a id="reading-method-capi_2eae39082113d72b"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\ui64_to_f32`](../../docs/core_catalog/bindings/number.lm2#L15101)

  **Форма вызова [`ui64_to_f32`](../../docs/core_catalog/bindings/number.lm2#L15101):**

  ```lm2
  number.float\softfloat\ui64_to_f32(input_arg1)
  ```

  **Реализация C:** [ui64_to_f32.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_f32.c&lang=ru#line-42)

  Источник: [softfloat.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-110) · [LMX adapter: number.lm2:15096](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-15096) · [ui64_to_f32.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_f32.c&lang=ru#line-42)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_06912acde5b8bfcf).

  <a id="reading-method-capi_06912acde5b8bfcf"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\ui64_to_f64`](../../docs/core_catalog/bindings/number.lm2#L15110)

  **Форма вызова [`ui64_to_f64`](../../docs/core_catalog/bindings/number.lm2#L15110):**

  ```lm2
  number.float\softfloat\ui64_to_f64(input_arg1)
  ```

  **Реализация C:** [ui64_to_f64.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_f64.c&lang=ru#line-42)

  Источник: [softfloat.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-111) · [LMX adapter: number.lm2:15105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-15105) · [ui64_to_f64.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_f64.c&lang=ru#line-42)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_3257adc27c9c1541).

  <a id="reading-method-capi_3257adc27c9c1541"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

<a id="purpose-comparison"></a>
## Сравнение и классификация чисел


<a id="family-f80-2"></a>
### Расширенный 80-битный формат

**Аргументы:** `arg1`, `arg2` — Сравниваемые числа; `isSignalingNaN` получает только `arg1`. В `M`-формах оба операнда передаются адресами.

- [`number.float\extF80M_eq`](../../docs/core_catalog/bindings/number.lm2#L14875)

  **Форма вызова [`extF80M_eq`](../../docs/core_catalog/bindings/number.lm2#L14875):**

  ```lm2
  number.float\softfloat\extF80M_eq(input_arg1 input_arg2)
  ```

  **Реализация C — варианты исходников:** [extF80M_eq.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_eq.c&lang=ru#line-46) · [extF80M_eq.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_eq.c&lang=ru#line-55)

  Источник: [softfloat.h:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-300) · [LMX adapter: number.lm2:14869](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14869) · [extF80M_eq.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_eq.c&lang=ru#line-46)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_9c10f0333a91d9a1).

  <a id="reading-method-capi_9c10f0333a91d9a1"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\extF80M_eq_signaling`](../../docs/core_catalog/bindings/number.lm2#L14881)

  **Форма вызова [`extF80M_eq_signaling`](../../docs/core_catalog/bindings/number.lm2#L14881):**

  ```lm2
  number.float\softfloat\extF80M_eq_signaling(input_arg1 input_arg2)
  ```

  **Реализация C — варианты исходников:** [extF80M_eq_signaling.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_eq_signaling.c&lang=ru#line-45) · [extF80M_eq_signaling.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_eq_signaling.c&lang=ru#line-54)

  Источник: [softfloat.h:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-303) · [LMX adapter: number.lm2:14869](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14869) · [extF80M_eq_signaling.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_eq_signaling.c&lang=ru#line-45)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_e22a675c48404dea).

  <a id="reading-method-capi_e22a675c48404dea"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\extF80M_isSignalingNaN`](../../docs/core_catalog/bindings/number.lm2#L14941)

  **Форма вызова [`extF80M_isSignalingNaN`](../../docs/core_catalog/bindings/number.lm2#L14941):**

  ```lm2
  number.float\softfloat\extF80M_isSignalingNaN(input_arg1)
  ```

  **Реализация C:** [extF80M_isSignalingNaN.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2F8086-SSE%2FextF80M_isSignalingNaN.c&lang=ru#line-44)

  Источник: [softfloat.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-306) · [LMX adapter: number.lm2:14936](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14936) · [extF80M_isSignalingNaN.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2F8086-SSE%2FextF80M_isSignalingNaN.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_53f0887eb8142be3).

  <a id="reading-method-capi_53f0887eb8142be3"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\extF80M_le`](../../docs/core_catalog/bindings/number.lm2#L14887)

  **Форма вызова [`extF80M_le`](../../docs/core_catalog/bindings/number.lm2#L14887):**

  ```lm2
  number.float\softfloat\extF80M_le(input_arg1 input_arg2)
  ```

  **Реализация C — варианты исходников:** [extF80M_le.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_le.c&lang=ru#line-45) · [extF80M_le.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_le.c&lang=ru#line-54)

  Источник: [softfloat.h:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-301) · [LMX adapter: number.lm2:14869](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14869) · [extF80M_le.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_le.c&lang=ru#line-45)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_4cb8d3c3b0a5f3cd).

  <a id="reading-method-capi_4cb8d3c3b0a5f3cd"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\extF80M_le_quiet`](../../docs/core_catalog/bindings/number.lm2#L14893)

  **Форма вызова [`extF80M_le_quiet`](../../docs/core_catalog/bindings/number.lm2#L14893):**

  ```lm2
  number.float\softfloat\extF80M_le_quiet(input_arg1 input_arg2)
  ```

  **Реализация C — варианты исходников:** [extF80M_le_quiet.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_le_quiet.c&lang=ru#line-46) · [extF80M_le_quiet.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_le_quiet.c&lang=ru#line-55)

  Источник: [softfloat.h:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-304) · [LMX adapter: number.lm2:14869](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14869) · [extF80M_le_quiet.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_le_quiet.c&lang=ru#line-46)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_ca16ee433bf305b2).

  <a id="reading-method-capi_ca16ee433bf305b2"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\extF80M_lt`](../../docs/core_catalog/bindings/number.lm2#L14899)

  **Форма вызова [`extF80M_lt`](../../docs/core_catalog/bindings/number.lm2#L14899):**

  ```lm2
  number.float\softfloat\extF80M_lt(input_arg1 input_arg2)
  ```

  **Реализация C — варианты исходников:** [extF80M_lt.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_lt.c&lang=ru#line-45) · [extF80M_lt.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_lt.c&lang=ru#line-54)

  Источник: [softfloat.h:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-302) · [LMX adapter: number.lm2:14869](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14869) · [extF80M_lt.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_lt.c&lang=ru#line-45)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_a69c627293310b0b).

  <a id="reading-method-capi_a69c627293310b0b"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\extF80M_lt_quiet`](../../docs/core_catalog/bindings/number.lm2#L14905)

  **Форма вызова [`extF80M_lt_quiet`](../../docs/core_catalog/bindings/number.lm2#L14905):**

  ```lm2
  number.float\softfloat\extF80M_lt_quiet(input_arg1 input_arg2)
  ```

  **Реализация C — варианты исходников:** [extF80M_lt_quiet.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_lt_quiet.c&lang=ru#line-46) · [extF80M_lt_quiet.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_lt_quiet.c&lang=ru#line-55)

  Источник: [softfloat.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-305) · [LMX adapter: number.lm2:14869](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14869) · [extF80M_lt_quiet.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_lt_quiet.c&lang=ru#line-46)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_1e24a37a703d0176).

  <a id="reading-method-capi_1e24a37a703d0176"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\extF80_eq`](../../docs/core_catalog/bindings/number.lm2#L13065)

  **Форма вызова [`extF80_eq`](../../docs/core_catalog/bindings/number.lm2#L13065):**

  ```lm2
  number.float\softfloat\extF80_eq(input_arg1 input_arg2)
  ```

  **Реализация C:** [extF80_eq.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_eq.c&lang=ru#line-44)

  Источник: [softfloat.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-271) · [LMX adapter: number.lm2:13059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13059) · [extF80_eq.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_eq.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_4927f978f652b68d).

  <a id="reading-method-capi_4927f978f652b68d"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\extF80_eq_signaling`](../../docs/core_catalog/bindings/number.lm2#L13071)

  **Форма вызова [`extF80_eq_signaling`](../../docs/core_catalog/bindings/number.lm2#L13071):**

  ```lm2
  number.float\softfloat\extF80_eq_signaling(input_arg1 input_arg2)
  ```

  **Реализация C:** [extF80_eq_signaling.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_eq_signaling.c&lang=ru#line-43)

  Источник: [softfloat.h:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-274) · [LMX adapter: number.lm2:13059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13059) · [extF80_eq_signaling.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_eq_signaling.c&lang=ru#line-43)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_f2c93a4c8c3dc3b9).

  <a id="reading-method-capi_f2c93a4c8c3dc3b9"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\extF80_isSignalingNaN`](../../docs/core_catalog/bindings/number.lm2#L13140)

  **Форма вызова [`extF80_isSignalingNaN`](../../docs/core_catalog/bindings/number.lm2#L13140):**

  ```lm2
  number.float\softfloat\extF80_isSignalingNaN(input_arg1)
  ```

  <a id="worked-capi_e7f3d13c0dab62a7"></a>
  **Пример на LMX · `extF80_isSignalingNaN`**

  Сохраним ответ `extF80_isSignalingNaN` и отметим его в счётчике истинных ответов.

  ```lm2
  matches :int 0
  flag :native_bool number.float\softfloat\extF80_isSignalingNaN(inputExtFloat80T1)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация C:** [extF80_isSignalingNaN.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_isSignalingNaN.c&lang=ru#line-43)

  Источник: [softfloat.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-277) · [LMX adapter: number.lm2:13135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13135) · [extF80_isSignalingNaN.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_isSignalingNaN.c&lang=ru#line-43)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_e7f3d13c0dab62a7).

  <a id="reading-method-capi_e7f3d13c0dab62a7"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\extF80_le`](../../docs/core_catalog/bindings/number.lm2#L13077)

  **Форма вызова [`extF80_le`](../../docs/core_catalog/bindings/number.lm2#L13077):**

  ```lm2
  number.float\softfloat\extF80_le(input_arg1 input_arg2)
  ```

  **Реализация C:** [extF80_le.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_le.c&lang=ru#line-44)

  Источник: [softfloat.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-272) · [LMX adapter: number.lm2:13059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13059) · [extF80_le.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_le.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_2fb942029a90981d).

  <a id="reading-method-capi_2fb942029a90981d"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\extF80_le_quiet`](../../docs/core_catalog/bindings/number.lm2#L13083)

  **Форма вызова [`extF80_le_quiet`](../../docs/core_catalog/bindings/number.lm2#L13083):**

  ```lm2
  number.float\softfloat\extF80_le_quiet(input_arg1 input_arg2)
  ```

  **Реализация C:** [extF80_le_quiet.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_le_quiet.c&lang=ru#line-44)

  Источник: [softfloat.h:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-275) · [LMX adapter: number.lm2:13059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13059) · [extF80_le_quiet.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_le_quiet.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_1bf2f94eeb71d1c3).

  <a id="reading-method-capi_1bf2f94eeb71d1c3"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\extF80_lt`](../../docs/core_catalog/bindings/number.lm2#L13089)

  **Форма вызова [`extF80_lt`](../../docs/core_catalog/bindings/number.lm2#L13089):**

  ```lm2
  number.float\softfloat\extF80_lt(input_arg1 input_arg2)
  ```

  **Реализация C:** [extF80_lt.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_lt.c&lang=ru#line-44)

  Источник: [softfloat.h:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-273) · [LMX adapter: number.lm2:13059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13059) · [extF80_lt.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_lt.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_d67e2002221dfbe5).

  <a id="reading-method-capi_d67e2002221dfbe5"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\extF80_lt_quiet`](../../docs/core_catalog/bindings/number.lm2#L13095)

  **Форма вызова [`extF80_lt_quiet`](../../docs/core_catalog/bindings/number.lm2#L13095):**

  ```lm2
  number.float\softfloat\extF80_lt_quiet(input_arg1 input_arg2)
  ```

  **Реализация C:** [extF80_lt_quiet.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_lt_quiet.c&lang=ru#line-44)

  Источник: [softfloat.h:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-276) · [LMX adapter: number.lm2:13059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13059) · [extF80_lt_quiet.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_lt_quiet.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_938ef553ab52c13d).

  <a id="reading-method-capi_938ef553ab52c13d"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

<a id="family-f128-2"></a>
### Формат binary128

**Аргументы:** `arg1`, `arg2` — Сравниваемые числа; `isSignalingNaN` получает только `arg1`. В `M`-формах оба операнда передаются адресами.

- [`number.float\f128M_eq`](../../docs/core_catalog/bindings/number.lm2#L14952)

  **Форма вызова [`f128M_eq`](../../docs/core_catalog/bindings/number.lm2#L14952):**

  ```lm2
  number.float\softfloat\f128M_eq(input_arg1 input_arg2)
  ```

  **Реализация C — варианты исходников:** [f128M_eq.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_eq.c&lang=ru#line-46) · [f128M_eq.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_eq.c&lang=ru#line-55)

  Источник: [softfloat.h:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-363) · [LMX adapter: number.lm2:14946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14946) · [f128M_eq.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_eq.c&lang=ru#line-46)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_367e49654803618c).

  <a id="reading-method-capi_367e49654803618c"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\f128M_eq_signaling`](../../docs/core_catalog/bindings/number.lm2#L14958)

  **Форма вызова [`f128M_eq_signaling`](../../docs/core_catalog/bindings/number.lm2#L14958):**

  ```lm2
  number.float\softfloat\f128M_eq_signaling(input_arg1 input_arg2)
  ```

  **Реализация C — варианты исходников:** [f128M_eq_signaling.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_eq_signaling.c&lang=ru#line-46) · [f128M_eq_signaling.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_eq_signaling.c&lang=ru#line-55)

  Источник: [softfloat.h:366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-366) · [LMX adapter: number.lm2:14946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14946) · [f128M_eq_signaling.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_eq_signaling.c&lang=ru#line-46)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_9ffe5a187fec92f8).

  <a id="reading-method-capi_9ffe5a187fec92f8"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\f128M_isSignalingNaN`](../../docs/core_catalog/bindings/number.lm2#L15018)

  **Форма вызова [`f128M_isSignalingNaN`](../../docs/core_catalog/bindings/number.lm2#L15018):**

  ```lm2
  number.float\softfloat\f128M_isSignalingNaN(input_arg1)
  ```

  **Реализация C:** [f128M_isSignalingNaN.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2F8086-SSE%2Ff128M_isSignalingNaN.c&lang=ru#line-45)

  Источник: [softfloat.h:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-369) · [LMX adapter: number.lm2:15013](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-15013) · [f128M_isSignalingNaN.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2F8086-SSE%2Ff128M_isSignalingNaN.c&lang=ru#line-45)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_5e30659d2e11738f).

  <a id="reading-method-capi_5e30659d2e11738f"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\f128M_le`](../../docs/core_catalog/bindings/number.lm2#L14964)

  **Форма вызова [`f128M_le`](../../docs/core_catalog/bindings/number.lm2#L14964):**

  ```lm2
  number.float\softfloat\f128M_le(input_arg1 input_arg2)
  ```

  **Реализация C — варианты исходников:** [f128M_le.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_le.c&lang=ru#line-45) · [f128M_le.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_le.c&lang=ru#line-54)

  Источник: [softfloat.h:364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-364) · [LMX adapter: number.lm2:14946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14946) · [f128M_le.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_le.c&lang=ru#line-45)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_16e05efc015b3bbf).

  <a id="reading-method-capi_16e05efc015b3bbf"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\f128M_le_quiet`](../../docs/core_catalog/bindings/number.lm2#L14970)

  **Форма вызова [`f128M_le_quiet`](../../docs/core_catalog/bindings/number.lm2#L14970):**

  ```lm2
  number.float\softfloat\f128M_le_quiet(input_arg1 input_arg2)
  ```

  **Реализация C — варианты исходников:** [f128M_le_quiet.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_le_quiet.c&lang=ru#line-46) · [f128M_le_quiet.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_le_quiet.c&lang=ru#line-55)

  Источник: [softfloat.h:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-367) · [LMX adapter: number.lm2:14946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14946) · [f128M_le_quiet.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_le_quiet.c&lang=ru#line-46)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_78b28f0b8494876f).

  <a id="reading-method-capi_78b28f0b8494876f"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\f128M_lt`](../../docs/core_catalog/bindings/number.lm2#L14976)

  **Форма вызова [`f128M_lt`](../../docs/core_catalog/bindings/number.lm2#L14976):**

  ```lm2
  number.float\softfloat\f128M_lt(input_arg1 input_arg2)
  ```

  **Реализация C — варианты исходников:** [f128M_lt.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_lt.c&lang=ru#line-45) · [f128M_lt.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_lt.c&lang=ru#line-54)

  Источник: [softfloat.h:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-365) · [LMX adapter: number.lm2:14946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14946) · [f128M_lt.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_lt.c&lang=ru#line-45)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_75a53630764a7267).

  <a id="reading-method-capi_75a53630764a7267"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\f128M_lt_quiet`](../../docs/core_catalog/bindings/number.lm2#L14982)

  **Форма вызова [`f128M_lt_quiet`](../../docs/core_catalog/bindings/number.lm2#L14982):**

  ```lm2
  number.float\softfloat\f128M_lt_quiet(input_arg1 input_arg2)
  ```

  **Реализация C — варианты исходников:** [f128M_lt_quiet.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_lt_quiet.c&lang=ru#line-46) · [f128M_lt_quiet.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_lt_quiet.c&lang=ru#line-55)

  Источник: [softfloat.h:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-368) · [LMX adapter: number.lm2:14946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14946) · [f128M_lt_quiet.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_lt_quiet.c&lang=ru#line-46)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_1165404494c28f93).

  <a id="reading-method-capi_1165404494c28f93"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\f128_eq`](../../docs/core_catalog/bindings/number.lm2#L13205)

  **Форма вызова [`f128_eq`](../../docs/core_catalog/bindings/number.lm2#L13205):**

  ```lm2
  number.float\softfloat\f128_eq(input_arg1 input_arg2)
  ```

  **Реализация C:** [f128_eq.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_eq.c&lang=ru#line-44)

  Источник: [softfloat.h:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-332) · [LMX adapter: number.lm2:13199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13199) · [f128_eq.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_eq.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_21bab0c7a628db79).

  <a id="reading-method-capi_21bab0c7a628db79"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\f128_eq_signaling`](../../docs/core_catalog/bindings/number.lm2#L13211)

  **Форма вызова [`f128_eq_signaling`](../../docs/core_catalog/bindings/number.lm2#L13211):**

  ```lm2
  number.float\softfloat\f128_eq_signaling(input_arg1 input_arg2)
  ```

  **Реализация C:** [f128_eq_signaling.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_eq_signaling.c&lang=ru#line-43)

  Источник: [softfloat.h:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-335) · [LMX adapter: number.lm2:13199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13199) · [f128_eq_signaling.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_eq_signaling.c&lang=ru#line-43)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_a4eae39389ab0bdc).

  <a id="reading-method-capi_a4eae39389ab0bdc"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\f128_isSignalingNaN`](../../docs/core_catalog/bindings/number.lm2#L13280)

  **Форма вызова [`f128_isSignalingNaN`](../../docs/core_catalog/bindings/number.lm2#L13280):**

  ```lm2
  number.float\softfloat\f128_isSignalingNaN(input_arg1)
  ```

  <a id="worked-capi_28cd63699e3b2710"></a>
  **Пример на LMX · `f128_isSignalingNaN`**

  Сохраним ответ `f128_isSignalingNaN` и отметим его в счётчике истинных ответов.

  ```lm2
  matches :int 0
  flag :native_bool number.float\softfloat\f128_isSignalingNaN(inputFloat128T1)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация C:** [f128_isSignalingNaN.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_isSignalingNaN.c&lang=ru#line-43)

  Источник: [softfloat.h:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-338) · [LMX adapter: number.lm2:13275](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13275) · [f128_isSignalingNaN.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_isSignalingNaN.c&lang=ru#line-43)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_28cd63699e3b2710).

  <a id="reading-method-capi_28cd63699e3b2710"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\f128_le`](../../docs/core_catalog/bindings/number.lm2#L13217)

  **Форма вызова [`f128_le`](../../docs/core_catalog/bindings/number.lm2#L13217):**

  ```lm2
  number.float\softfloat\f128_le(input_arg1 input_arg2)
  ```

  **Реализация C:** [f128_le.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_le.c&lang=ru#line-43)

  Источник: [softfloat.h:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-333) · [LMX adapter: number.lm2:13199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13199) · [f128_le.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_le.c&lang=ru#line-43)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_e03647c6046b8b6b).

  <a id="reading-method-capi_e03647c6046b8b6b"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\f128_le_quiet`](../../docs/core_catalog/bindings/number.lm2#L13223)

  **Форма вызова [`f128_le_quiet`](../../docs/core_catalog/bindings/number.lm2#L13223):**

  ```lm2
  number.float\softfloat\f128_le_quiet(input_arg1 input_arg2)
  ```

  **Реализация C:** [f128_le_quiet.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_le_quiet.c&lang=ru#line-44)

  Источник: [softfloat.h:336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-336) · [LMX adapter: number.lm2:13199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13199) · [f128_le_quiet.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_le_quiet.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_c034cf49c61de0ba).

  <a id="reading-method-capi_c034cf49c61de0ba"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\f128_lt`](../../docs/core_catalog/bindings/number.lm2#L13229)

  **Форма вызова [`f128_lt`](../../docs/core_catalog/bindings/number.lm2#L13229):**

  ```lm2
  number.float\softfloat\f128_lt(input_arg1 input_arg2)
  ```

  **Реализация C:** [f128_lt.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_lt.c&lang=ru#line-43)

  Источник: [softfloat.h:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-334) · [LMX adapter: number.lm2:13199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13199) · [f128_lt.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_lt.c&lang=ru#line-43)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_f4a88891c2ff3da4).

  <a id="reading-method-capi_f4a88891c2ff3da4"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\f128_lt_quiet`](../../docs/core_catalog/bindings/number.lm2#L13235)

  **Форма вызова [`f128_lt_quiet`](../../docs/core_catalog/bindings/number.lm2#L13235):**

  ```lm2
  number.float\softfloat\f128_lt_quiet(input_arg1 input_arg2)
  ```

  **Реализация C:** [f128_lt_quiet.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_lt_quiet.c&lang=ru#line-44)

  Источник: [softfloat.h:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-337) · [LMX adapter: number.lm2:13199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13199) · [f128_lt_quiet.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_lt_quiet.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_1f57d8d5e6c976a2).

  <a id="reading-method-capi_1f57d8d5e6c976a2"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

<a id="family-f16-2"></a>
### 16-битные представления

**Аргументы:** `arg1`, `arg2` — Сравниваемые числа; `isSignalingNaN` получает только `arg1`. В `M`-формах оба операнда передаются адресами.

- [`number.float\f16_eq`](../../docs/core_catalog/bindings/number.lm2#L13345)

  **Форма вызова [`f16_eq`](../../docs/core_catalog/bindings/number.lm2#L13345):**

  ```lm2
  number.float\softfloat\f16_eq(input_arg1 input_arg2)
  ```

  **Реализация C:** [f16_eq.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_eq.c&lang=ru#line-44)

  Источник: [softfloat.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-164) · [LMX adapter: number.lm2:13339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13339) · [f16_eq.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_eq.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_1e5ece3dd9a6085b).

  <a id="reading-method-capi_1e5ece3dd9a6085b"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\f16_eq_signaling`](../../docs/core_catalog/bindings/number.lm2#L13351)

  **Форма вызова [`f16_eq_signaling`](../../docs/core_catalog/bindings/number.lm2#L13351):**

  ```lm2
  number.float\softfloat\f16_eq_signaling(input_arg1 input_arg2)
  ```

  **Реализация C:** [f16_eq_signaling.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_eq_signaling.c&lang=ru#line-43)

  Источник: [softfloat.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-167) · [LMX adapter: number.lm2:13339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13339) · [f16_eq_signaling.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_eq_signaling.c&lang=ru#line-43)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_2cedf6ac2fef4200).

  <a id="reading-method-capi_2cedf6ac2fef4200"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\f16_isSignalingNaN`](../../docs/core_catalog/bindings/number.lm2#L13420)

  **Форма вызова [`f16_isSignalingNaN`](../../docs/core_catalog/bindings/number.lm2#L13420):**

  ```lm2
  number.float\softfloat\f16_isSignalingNaN(input_arg1)
  ```

  <a id="worked-capi_eeb4e8e65c25d83e"></a>
  **Пример на LMX · `f16_isSignalingNaN`**

  Сохраним ответ `f16_isSignalingNaN` и отметим его в счётчике истинных ответов.

  ```lm2
  matches :int 0
  flag :native_bool number.float\softfloat\f16_isSignalingNaN(inputFloat16T1)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация C:** [f16_isSignalingNaN.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_isSignalingNaN.c&lang=ru#line-43)

  Источник: [softfloat.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-170) · [LMX adapter: number.lm2:13415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13415) · [f16_isSignalingNaN.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_isSignalingNaN.c&lang=ru#line-43)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_eeb4e8e65c25d83e).

  <a id="reading-method-capi_eeb4e8e65c25d83e"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\f16_le`](../../docs/core_catalog/bindings/number.lm2#L13357)

  **Форма вызова [`f16_le`](../../docs/core_catalog/bindings/number.lm2#L13357):**

  ```lm2
  number.float\softfloat\f16_le(input_arg1 input_arg2)
  ```

  **Реализация C:** [f16_le.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_le.c&lang=ru#line-43)

  Источник: [softfloat.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-165) · [LMX adapter: number.lm2:13339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13339) · [f16_le.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_le.c&lang=ru#line-43)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_53f4e66b4d14c5ec).

  <a id="reading-method-capi_53f4e66b4d14c5ec"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\f16_le_quiet`](../../docs/core_catalog/bindings/number.lm2#L13363)

  **Форма вызова [`f16_le_quiet`](../../docs/core_catalog/bindings/number.lm2#L13363):**

  ```lm2
  number.float\softfloat\f16_le_quiet(input_arg1 input_arg2)
  ```

  **Реализация C:** [f16_le_quiet.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_le_quiet.c&lang=ru#line-44)

  Источник: [softfloat.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-168) · [LMX adapter: number.lm2:13339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13339) · [f16_le_quiet.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_le_quiet.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_c38367ae37aafbb7).

  <a id="reading-method-capi_c38367ae37aafbb7"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\f16_lt`](../../docs/core_catalog/bindings/number.lm2#L13369)

  **Форма вызова [`f16_lt`](../../docs/core_catalog/bindings/number.lm2#L13369):**

  ```lm2
  number.float\softfloat\f16_lt(input_arg1 input_arg2)
  ```

  **Реализация C:** [f16_lt.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_lt.c&lang=ru#line-43)

  Источник: [softfloat.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-166) · [LMX adapter: number.lm2:13339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13339) · [f16_lt.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_lt.c&lang=ru#line-43)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_b33be2445b6e9bdc).

  <a id="reading-method-capi_b33be2445b6e9bdc"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\f16_lt_quiet`](../../docs/core_catalog/bindings/number.lm2#L13375)

  **Форма вызова [`f16_lt_quiet`](../../docs/core_catalog/bindings/number.lm2#L13375):**

  ```lm2
  number.float\softfloat\f16_lt_quiet(input_arg1 input_arg2)
  ```

  **Реализация C:** [f16_lt_quiet.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_lt_quiet.c&lang=ru#line-44)

  Источник: [softfloat.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-169) · [LMX adapter: number.lm2:13339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13339) · [f16_lt_quiet.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_lt_quiet.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_9a47e8520825d2af).

  <a id="reading-method-capi_9a47e8520825d2af"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

<a id="family-f32-2"></a>
### Формат binary32

**Аргументы:** `arg1`, `arg2` — Сравниваемые числа; `isSignalingNaN` получает только `arg1`. В `M`-формах оба операнда передаются адресами.

- [`number.float\f32_eq`](../../docs/core_catalog/bindings/number.lm2#L13485)

  **Форма вызова [`f32_eq`](../../docs/core_catalog/bindings/number.lm2#L13485):**

  ```lm2
  number.float\softfloat\f32_eq(input_arg1 input_arg2)
  ```

  **Реализация C:** [f32_eq.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_eq.c&lang=ru#line-44)

  Источник: [softfloat.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-199) · [LMX adapter: number.lm2:13479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13479) · [f32_eq.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_eq.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_fd52152f1afd7d6e).

  <a id="reading-method-capi_fd52152f1afd7d6e"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\f32_eq_signaling`](../../docs/core_catalog/bindings/number.lm2#L13491)

  **Форма вызова [`f32_eq_signaling`](../../docs/core_catalog/bindings/number.lm2#L13491):**

  ```lm2
  number.float\softfloat\f32_eq_signaling(input_arg1 input_arg2)
  ```

  **Реализация C:** [f32_eq_signaling.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_eq_signaling.c&lang=ru#line-43)

  Источник: [softfloat.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-202) · [LMX adapter: number.lm2:13479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13479) · [f32_eq_signaling.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_eq_signaling.c&lang=ru#line-43)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_0de97c8e36c23621).

  <a id="reading-method-capi_0de97c8e36c23621"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\f32_isSignalingNaN`](../../docs/core_catalog/bindings/number.lm2#L13560)

  **Форма вызова [`f32_isSignalingNaN`](../../docs/core_catalog/bindings/number.lm2#L13560):**

  ```lm2
  number.float\softfloat\f32_isSignalingNaN(input_arg1)
  ```

  <a id="worked-capi_85f75ff6579b686d"></a>
  **Пример на LMX · `f32_isSignalingNaN`**

  Сохраним ответ `f32_isSignalingNaN` и отметим его в счётчике истинных ответов.

  ```lm2
  matches :int 0
  flag :native_bool number.float\softfloat\f32_isSignalingNaN(inputFloat32T1)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация C:** [f32_isSignalingNaN.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_isSignalingNaN.c&lang=ru#line-43)

  Источник: [softfloat.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-205) · [LMX adapter: number.lm2:13555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13555) · [f32_isSignalingNaN.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_isSignalingNaN.c&lang=ru#line-43)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_85f75ff6579b686d).

  <a id="reading-method-capi_85f75ff6579b686d"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\f32_le`](../../docs/core_catalog/bindings/number.lm2#L13497)

  **Форма вызова [`f32_le`](../../docs/core_catalog/bindings/number.lm2#L13497):**

  ```lm2
  number.float\softfloat\f32_le(input_arg1 input_arg2)
  ```

  **Реализация C:** [f32_le.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_le.c&lang=ru#line-43)

  Источник: [softfloat.h:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-200) · [LMX adapter: number.lm2:13479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13479) · [f32_le.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_le.c&lang=ru#line-43)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_7f0c90ad9c95c5e7).

  <a id="reading-method-capi_7f0c90ad9c95c5e7"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\f32_le_quiet`](../../docs/core_catalog/bindings/number.lm2#L13503)

  **Форма вызова [`f32_le_quiet`](../../docs/core_catalog/bindings/number.lm2#L13503):**

  ```lm2
  number.float\softfloat\f32_le_quiet(input_arg1 input_arg2)
  ```

  **Реализация C:** [f32_le_quiet.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_le_quiet.c&lang=ru#line-44)

  Источник: [softfloat.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-203) · [LMX adapter: number.lm2:13479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13479) · [f32_le_quiet.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_le_quiet.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_b381e09c412785d5).

  <a id="reading-method-capi_b381e09c412785d5"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\f32_lt`](../../docs/core_catalog/bindings/number.lm2#L13509)

  **Форма вызова [`f32_lt`](../../docs/core_catalog/bindings/number.lm2#L13509):**

  ```lm2
  number.float\softfloat\f32_lt(input_arg1 input_arg2)
  ```

  **Реализация C:** [f32_lt.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_lt.c&lang=ru#line-43)

  Источник: [softfloat.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-201) · [LMX adapter: number.lm2:13479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13479) · [f32_lt.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_lt.c&lang=ru#line-43)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_514e1c00bc14146b).

  <a id="reading-method-capi_514e1c00bc14146b"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\f32_lt_quiet`](../../docs/core_catalog/bindings/number.lm2#L13515)

  **Форма вызова [`f32_lt_quiet`](../../docs/core_catalog/bindings/number.lm2#L13515):**

  ```lm2
  number.float\softfloat\f32_lt_quiet(input_arg1 input_arg2)
  ```

  **Реализация C:** [f32_lt_quiet.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_lt_quiet.c&lang=ru#line-44)

  Источник: [softfloat.h:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-204) · [LMX adapter: number.lm2:13479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13479) · [f32_lt_quiet.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_lt_quiet.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_afcb79a64d31dccf).

  <a id="reading-method-capi_afcb79a64d31dccf"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

<a id="example-capi_fd52152f1afd7d6e"></a>
#### Пример на LMX · `f32_eq`

Два числа `float32_t` хранят разные записи нуля, `0x00000000` и `0x80000000`. Сравним их как числа по правилам IEEE 754.

```lm2
SignedZeros:
    positive :number.float\softfloat\float32_t
    negative :number.float\softfloat\float32_t
    return: native_bool
    run:
        return: number.float\softfloat\f32_eq(positive negative)
```

Результат истинен. Знаковый бит различается, но оба значения равны нулю.

[`f32_eq`](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_fd52152f1afd7d6e) · [Исходные данные](../../docs/core_catalog/bindings/numeric_extra_softfloat.help.lm2#L50) · [Проверка вызова](../../docs/core_catalog/bindings/numeric_extra_softfloat.help.lm2#L63)

**Практические примеры**

- [Точное сложение и флаг округления IEEE 754](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#scenario-more_science_ieee_addition_flags)

<a id="family-f64-2"></a>
### Формат binary64

**Аргументы:** `arg1`, `arg2` — Сравниваемые числа; `isSignalingNaN` получает только `arg1`. В `M`-формах оба операнда передаются адресами.

- [`number.float\f64_eq`](../../docs/core_catalog/bindings/number.lm2#L13625)

  **Форма вызова [`f64_eq`](../../docs/core_catalog/bindings/number.lm2#L13625):**

  ```lm2
  number.float\softfloat\f64_eq(input_arg1 input_arg2)
  ```

  **Реализация C:** [f64_eq.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_eq.c&lang=ru#line-44)

  Источник: [softfloat.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-234) · [LMX adapter: number.lm2:13619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13619) · [f64_eq.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_eq.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_313bcb4f4ad97903).

  <a id="reading-method-capi_313bcb4f4ad97903"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\f64_eq_signaling`](../../docs/core_catalog/bindings/number.lm2#L13631)

  **Форма вызова [`f64_eq_signaling`](../../docs/core_catalog/bindings/number.lm2#L13631):**

  ```lm2
  number.float\softfloat\f64_eq_signaling(input_arg1 input_arg2)
  ```

  **Реализация C:** [f64_eq_signaling.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_eq_signaling.c&lang=ru#line-43)

  Источник: [softfloat.h:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-237) · [LMX adapter: number.lm2:13619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13619) · [f64_eq_signaling.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_eq_signaling.c&lang=ru#line-43)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_74b0c44f609a993c).

  <a id="reading-method-capi_74b0c44f609a993c"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\f64_isSignalingNaN`](../../docs/core_catalog/bindings/number.lm2#L13700)

  **Форма вызова [`f64_isSignalingNaN`](../../docs/core_catalog/bindings/number.lm2#L13700):**

  ```lm2
  number.float\softfloat\f64_isSignalingNaN(input_arg1)
  ```

  <a id="worked-capi_4e35b65da2f7a2ec"></a>
  **Пример на LMX · `f64_isSignalingNaN`**

  Сохраним ответ `f64_isSignalingNaN` и отметим его в счётчике истинных ответов.

  ```lm2
  matches :int 0
  flag :native_bool number.float\softfloat\f64_isSignalingNaN(inputFloat64T1)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация C:** [f64_isSignalingNaN.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_isSignalingNaN.c&lang=ru#line-43)

  Источник: [softfloat.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-240) · [LMX adapter: number.lm2:13695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13695) · [f64_isSignalingNaN.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_isSignalingNaN.c&lang=ru#line-43)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_4e35b65da2f7a2ec).

  <a id="reading-method-capi_4e35b65da2f7a2ec"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\f64_le`](../../docs/core_catalog/bindings/number.lm2#L13637)

  **Форма вызова [`f64_le`](../../docs/core_catalog/bindings/number.lm2#L13637):**

  ```lm2
  number.float\softfloat\f64_le(input_arg1 input_arg2)
  ```

  **Реализация C:** [f64_le.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_le.c&lang=ru#line-43)

  Источник: [softfloat.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-235) · [LMX adapter: number.lm2:13619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13619) · [f64_le.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_le.c&lang=ru#line-43)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_f724c59f96d68642).

  <a id="reading-method-capi_f724c59f96d68642"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\f64_le_quiet`](../../docs/core_catalog/bindings/number.lm2#L13643)

  **Форма вызова [`f64_le_quiet`](../../docs/core_catalog/bindings/number.lm2#L13643):**

  ```lm2
  number.float\softfloat\f64_le_quiet(input_arg1 input_arg2)
  ```

  **Реализация C:** [f64_le_quiet.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_le_quiet.c&lang=ru#line-44)

  Источник: [softfloat.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-238) · [LMX adapter: number.lm2:13619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13619) · [f64_le_quiet.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_le_quiet.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_7989ee3a62904c78).

  <a id="reading-method-capi_7989ee3a62904c78"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\f64_lt`](../../docs/core_catalog/bindings/number.lm2#L13649)

  **Форма вызова [`f64_lt`](../../docs/core_catalog/bindings/number.lm2#L13649):**

  ```lm2
  number.float\softfloat\f64_lt(input_arg1 input_arg2)
  ```

  **Реализация C:** [f64_lt.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_lt.c&lang=ru#line-43)

  Источник: [softfloat.h:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-236) · [LMX adapter: number.lm2:13619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13619) · [f64_lt.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_lt.c&lang=ru#line-43)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_3fa1483a4dbf58de).

  <a id="reading-method-capi_3fa1483a4dbf58de"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\f64_lt_quiet`](../../docs/core_catalog/bindings/number.lm2#L13655)

  **Форма вызова [`f64_lt_quiet`](../../docs/core_catalog/bindings/number.lm2#L13655):**

  ```lm2
  number.float\softfloat\f64_lt_quiet(input_arg1 input_arg2)
  ```

  **Реализация C:** [f64_lt_quiet.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_lt_quiet.c&lang=ru#line-44)

  Источник: [softfloat.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-239) · [LMX adapter: number.lm2:13619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13619) · [f64_lt_quiet.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_lt_quiet.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_8e42d57607521465).

  <a id="reading-method-capi_8e42d57607521465"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

<a id="purpose-arithmetic"></a>
## Арифметика

Режим округления и флаги исключений SoftFloat относятся к программной арифметике. После вычисления флаги показывают, например, неточный результат, переполнение или деление на ноль.


<a id="family-f80-3"></a>
### Расширенный 80-битный формат

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1`, `arg2` | Первый и второй операнды. В `M`-формах передаются адреса их представлений. |
| `arg3` | В обычном `mulAdd` `arg3` — третье слагаемое. В `M_add/sub/mul/div/rem` `arg3` — результат; в `M_mulAdd` третье значение — `arg3`, результат — `arg4`. |

- [`number.float\extF80M_add`](../../docs/core_catalog/bindings/number.lm2#L14514)

  **Форма вызова [`extF80M_add`](../../docs/core_catalog/bindings/number.lm2#L14514):**

  ```lm2
  number.float\softfloat\extF80M_add(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C — варианты исходников:** [extF80M_add.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_add.c&lang=ru#line-45) · [extF80M_add.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_add.c&lang=ru#line-86)

  Источник: [softfloat.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-294) · [LMX adapter: number.lm2:14507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14507) · [extF80M_add.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_add.c&lang=ru#line-45)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_94277bf8aba65950).

  <a id="reading-method-capi_94277bf8aba65950"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\extF80M_div`](../../docs/core_catalog/bindings/number.lm2#L14521)

  **Форма вызова [`extF80M_div`](../../docs/core_catalog/bindings/number.lm2#L14521):**

  ```lm2
  number.float\softfloat\extF80M_div(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C — варианты исходников:** [extF80M_div.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_div.c&lang=ru#line-47) · [extF80M_div.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_div.c&lang=ru#line-58)

  Источник: [softfloat.h:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-297) · [LMX adapter: number.lm2:14507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14507) · [extF80M_div.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_div.c&lang=ru#line-47)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_db92bdb30b64849a).

  <a id="reading-method-capi_db92bdb30b64849a"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\extF80M_mul`](../../docs/core_catalog/bindings/number.lm2#L14528)

  **Форма вызова [`extF80M_mul`](../../docs/core_catalog/bindings/number.lm2#L14528):**

  ```lm2
  number.float\softfloat\extF80M_mul(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C — варианты исходников:** [extF80M_mul.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_mul.c&lang=ru#line-47) · [extF80M_mul.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_mul.c&lang=ru#line-58)

  Источник: [softfloat.h:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-296) · [LMX adapter: number.lm2:14507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14507) · [extF80M_mul.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_mul.c&lang=ru#line-47)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_56152a505740c0f5).

  <a id="reading-method-capi_56152a505740c0f5"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\extF80M_rem`](../../docs/core_catalog/bindings/number.lm2#L14535)

  **Форма вызова [`extF80M_rem`](../../docs/core_catalog/bindings/number.lm2#L14535):**

  ```lm2
  number.float\softfloat\extF80M_rem(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C — варианты исходников:** [extF80M_rem.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_rem.c&lang=ru#line-47) · [extF80M_rem.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_rem.c&lang=ru#line-58)

  Источник: [softfloat.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-298) · [LMX adapter: number.lm2:14507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14507) · [extF80M_rem.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_rem.c&lang=ru#line-47)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_60d73e88105d0653).

  <a id="reading-method-capi_60d73e88105d0653"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\extF80M_sub`](../../docs/core_catalog/bindings/number.lm2#L14542)

  **Форма вызова [`extF80M_sub`](../../docs/core_catalog/bindings/number.lm2#L14542):**

  ```lm2
  number.float\softfloat\extF80M_sub(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C — варианты исходников:** [extF80M_sub.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_sub.c&lang=ru#line-45) · [extF80M_sub.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_sub.c&lang=ru#line-86)

  Источник: [softfloat.h:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-295) · [LMX adapter: number.lm2:14507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14507) · [extF80M_sub.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_sub.c&lang=ru#line-45)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_f4e8658ddc100e61).

  <a id="reading-method-capi_f4e8658ddc100e61"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\extF80_add`](../../docs/core_catalog/bindings/number.lm2#L13031)

  **Форма вызова [`extF80_add`](../../docs/core_catalog/bindings/number.lm2#L13031):**

  ```lm2
  number.float\softfloat\extF80_add(input_arg1 input_arg2)
  ```

  <a id="worked-capi_2c57de8a60a96b38"></a>
  **Пример на LMX · `extF80_add`**

  Соберём входные данные для `extF80_add` в одном описании метода.

  ```lm2
  ReadExtF80Add:
      inputExtFloat80T1 :number.float\softfloat\extFloat80_t
      inputExtFloat80T2 :number.float\softfloat\extFloat80_t
      return: number.float\softfloat\extFloat80_t
      run:
          return: number.float\softfloat\extF80_add(inputExtFloat80T1 inputExtFloat80T2)
  ```

  При вызове `run` получим значение типа `extFloat80_t`. Его можно передать следующему методу с таким же типом входа.

  **Реализация C:** [extF80_add.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_add.c&lang=ru#line-43)

  Источник: [softfloat.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-265) · [LMX adapter: number.lm2:13025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13025) · [extF80_add.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_add.c&lang=ru#line-43)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_2c57de8a60a96b38).

  <a id="reading-method-capi_2c57de8a60a96b38"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\extF80_div`](../../docs/core_catalog/bindings/number.lm2#L13037)

  **Форма вызова [`extF80_div`](../../docs/core_catalog/bindings/number.lm2#L13037):**

  ```lm2
  number.float\softfloat\extF80_div(input_arg1 input_arg2)
  ```

  **Реализация C:** [extF80_div.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_div.c&lang=ru#line-44)

  Источник: [softfloat.h:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-268) · [LMX adapter: number.lm2:13025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13025) · [extF80_div.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_div.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_02c7fee9df80acbe).

  <a id="reading-method-capi_02c7fee9df80acbe"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\extF80_mul`](../../docs/core_catalog/bindings/number.lm2#L13043)

  **Форма вызова [`extF80_mul`](../../docs/core_catalog/bindings/number.lm2#L13043):**

  ```lm2
  number.float\softfloat\extF80_mul(input_arg1 input_arg2)
  ```

  **Реализация C:** [extF80_mul.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_mul.c&lang=ru#line-44)

  Источник: [softfloat.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-267) · [LMX adapter: number.lm2:13025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13025) · [extF80_mul.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_mul.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_bbdda61bdb64d6aa).

  <a id="reading-method-capi_bbdda61bdb64d6aa"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\extF80_rem`](../../docs/core_catalog/bindings/number.lm2#L13049)

  **Форма вызова [`extF80_rem`](../../docs/core_catalog/bindings/number.lm2#L13049):**

  ```lm2
  number.float\softfloat\extF80_rem(input_arg1 input_arg2)
  ```

  **Реализация C:** [extF80_rem.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_rem.c&lang=ru#line-44)

  Источник: [softfloat.h:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-269) · [LMX adapter: number.lm2:13025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13025) · [extF80_rem.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_rem.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_32b5b9b54c923e1c).

  <a id="reading-method-capi_32b5b9b54c923e1c"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\extF80_sub`](../../docs/core_catalog/bindings/number.lm2#L13055)

  **Форма вызова [`extF80_sub`](../../docs/core_catalog/bindings/number.lm2#L13055):**

  ```lm2
  number.float\softfloat\extF80_sub(input_arg1 input_arg2)
  ```

  **Реализация C:** [extF80_sub.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_sub.c&lang=ru#line-43)

  Источник: [softfloat.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-266) · [LMX adapter: number.lm2:13025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13025) · [extF80_sub.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_sub.c&lang=ru#line-43)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_e45a72ced8c7af0f).

  <a id="reading-method-capi_e45a72ced8c7af0f"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

<a id="family-f128-3"></a>
### Формат binary128

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1`, `arg2` | Первый и второй операнды. В `M`-формах передаются адреса их представлений. |
| `arg3`, `arg4` | В обычном `mulAdd` `arg3` — третье слагаемое. В `M_add/sub/mul/div/rem` `arg3` — результат; в `M_mulAdd` третье значение — `arg3`, результат — `arg4`. |

- [`number.float\f128M_add`](../../docs/core_catalog/bindings/number.lm2#L14702)

  **Форма вызова [`f128M_add`](../../docs/core_catalog/bindings/number.lm2#L14702):**

  ```lm2
  number.float\softfloat\f128M_add(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C — варианты исходников:** [f128M_add.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_add.c&lang=ru#line-46) · [f128M_add.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_add.c&lang=ru#line-84)

  Источник: [softfloat.h:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-353) · [LMX adapter: number.lm2:14695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14695) · [f128M_add.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_add.c&lang=ru#line-46)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_4a5d22ceae5fac7e).

  <a id="reading-method-capi_4a5d22ceae5fac7e"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\f128M_div`](../../docs/core_catalog/bindings/number.lm2#L14709)

  **Форма вызова [`f128M_div`](../../docs/core_catalog/bindings/number.lm2#L14709):**

  ```lm2
  number.float\softfloat\f128M_div(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C — варианты исходников:** [f128M_div.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_div.c&lang=ru#line-47) · [f128M_div.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_div.c&lang=ru#line-57)

  Источник: [softfloat.h:360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-360) · [LMX adapter: number.lm2:14695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14695) · [f128M_div.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_div.c&lang=ru#line-47)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_27187426189e1c3d).

  <a id="reading-method-capi_27187426189e1c3d"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\f128M_mul`](../../docs/core_catalog/bindings/number.lm2#L14716)

  **Форма вызова [`f128M_mul`](../../docs/core_catalog/bindings/number.lm2#L14716):**

  ```lm2
  number.float\softfloat\f128M_mul(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C — варианты исходников:** [f128M_mul.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_mul.c&lang=ru#line-47) · [f128M_mul.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_mul.c&lang=ru#line-57)

  Источник: [softfloat.h:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-355) · [LMX adapter: number.lm2:14695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14695) · [f128M_mul.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_mul.c&lang=ru#line-47)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_388180e5480360b7).

  <a id="reading-method-capi_388180e5480360b7"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\f128M_mulAdd`](../../docs/core_catalog/bindings/number.lm2#L14690)

  **Форма вызова [`f128M_mulAdd`](../../docs/core_catalog/bindings/number.lm2#L14690):**

  ```lm2
  number.float\softfloat\f128M_mulAdd(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C — варианты исходников:** [f128M_mulAdd.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_mulAdd.c&lang=ru#line-45) · [f128M_mulAdd.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_mulAdd.c&lang=ru#line-73)

  Источник: [softfloat.h:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-357) · [LMX adapter: number.lm2:14682](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14682) · [f128M_mulAdd.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_mulAdd.c&lang=ru#line-45)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_64d66187fe2ef2b8).

  <a id="reading-method-capi_64d66187fe2ef2b8"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\f128M_rem`](../../docs/core_catalog/bindings/number.lm2#L14723)

  **Форма вызова [`f128M_rem`](../../docs/core_catalog/bindings/number.lm2#L14723):**

  ```lm2
  number.float\softfloat\f128M_rem(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C — варианты исходников:** [f128M_rem.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_rem.c&lang=ru#line-47) · [f128M_rem.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_rem.c&lang=ru#line-57)

  Источник: [softfloat.h:361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-361) · [LMX adapter: number.lm2:14695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14695) · [f128M_rem.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_rem.c&lang=ru#line-47)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_cd5109b49ce58b90).

  <a id="reading-method-capi_cd5109b49ce58b90"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\f128M_sub`](../../docs/core_catalog/bindings/number.lm2#L14730)

  **Форма вызова [`f128M_sub`](../../docs/core_catalog/bindings/number.lm2#L14730):**

  ```lm2
  number.float\softfloat\f128M_sub(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C — варианты исходников:** [f128M_sub.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_sub.c&lang=ru#line-46) · [f128M_sub.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_sub.c&lang=ru#line-84)

  Источник: [softfloat.h:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-354) · [LMX adapter: number.lm2:14695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14695) · [f128M_sub.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_sub.c&lang=ru#line-46)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_2e028c130dffa245).

  <a id="reading-method-capi_2e028c130dffa245"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\f128_add`](../../docs/core_catalog/bindings/number.lm2#L13160)

  **Форма вызова [`f128_add`](../../docs/core_catalog/bindings/number.lm2#L13160):**

  ```lm2
  number.float\softfloat\f128_add(input_arg1 input_arg2)
  ```

  <a id="worked-capi_e70e656bfc1fd2cc"></a>
  **Пример на LMX · `f128_add`**

  Соберём входные данные для `f128_add` в одном описании метода.

  ```lm2
  ReadF128Add:
      inputFloat128T1 :number.float\softfloat\float128_t
      inputFloat128T2 :number.float\softfloat\float128_t
      return: number.float\softfloat\float128_t
      run:
          return: number.float\softfloat\f128_add(inputFloat128T1 inputFloat128T2)
  ```

  При вызове `run` получим значение типа `float128_t`. Его можно передать следующему методу с таким же типом входа.

  **Реализация C:** [f128_add.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_add.c&lang=ru#line-43)

  Источник: [softfloat.h:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-325) · [LMX adapter: number.lm2:13154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13154) · [f128_add.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_add.c&lang=ru#line-43)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_e70e656bfc1fd2cc).

  <a id="reading-method-capi_e70e656bfc1fd2cc"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\f128_div`](../../docs/core_catalog/bindings/number.lm2#L13166)

  **Форма вызова [`f128_div`](../../docs/core_catalog/bindings/number.lm2#L13166):**

  ```lm2
  number.float\softfloat\f128_div(input_arg1 input_arg2)
  ```

  **Реализация C:** [f128_div.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_div.c&lang=ru#line-44)

  Источник: [softfloat.h:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-329) · [LMX adapter: number.lm2:13154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13154) · [f128_div.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_div.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_1157ef3729ce03f4).

  <a id="reading-method-capi_1157ef3729ce03f4"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\f128_mul`](../../docs/core_catalog/bindings/number.lm2#L13172)

  **Форма вызова [`f128_mul`](../../docs/core_catalog/bindings/number.lm2#L13172):**

  ```lm2
  number.float\softfloat\f128_mul(input_arg1 input_arg2)
  ```

  **Реализация C:** [f128_mul.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_mul.c&lang=ru#line-44)

  Источник: [softfloat.h:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-327) · [LMX adapter: number.lm2:13154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13154) · [f128_mul.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_mul.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_bf405d39bea7a8d2).

  <a id="reading-method-capi_bf405d39bea7a8d2"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\f128_mulAdd`](../../docs/core_catalog/bindings/number.lm2#L13195)

  **Форма вызова [`f128_mulAdd`](../../docs/core_catalog/bindings/number.lm2#L13195):**

  ```lm2
  number.float\softfloat\f128_mulAdd(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [f128_mulAdd.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_mulAdd.c&lang=ru#line-42)

  Источник: [softfloat.h:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-328) · [LMX adapter: number.lm2:13188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13188) · [f128_mulAdd.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_mulAdd.c&lang=ru#line-42)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_73c59907436a802e).

  <a id="reading-method-capi_73c59907436a802e"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\f128_rem`](../../docs/core_catalog/bindings/number.lm2#L13178)

  **Форма вызова [`f128_rem`](../../docs/core_catalog/bindings/number.lm2#L13178):**

  ```lm2
  number.float\softfloat\f128_rem(input_arg1 input_arg2)
  ```

  **Реализация C:** [f128_rem.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_rem.c&lang=ru#line-44)

  Источник: [softfloat.h:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-330) · [LMX adapter: number.lm2:13154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13154) · [f128_rem.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_rem.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_38b5224be755b261).

  <a id="reading-method-capi_38b5224be755b261"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\f128_sub`](../../docs/core_catalog/bindings/number.lm2#L13184)

  **Форма вызова [`f128_sub`](../../docs/core_catalog/bindings/number.lm2#L13184):**

  ```lm2
  number.float\softfloat\f128_sub(input_arg1 input_arg2)
  ```

  **Реализация C:** [f128_sub.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_sub.c&lang=ru#line-43)

  Источник: [softfloat.h:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-326) · [LMX adapter: number.lm2:13154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13154) · [f128_sub.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_sub.c&lang=ru#line-43)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_49b20d79936d47eb).

  <a id="reading-method-capi_49b20d79936d47eb"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

<a id="family-f16-3"></a>
### 16-битные представления

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1`, `arg2` | Первый и второй операнды. В `M`-формах передаются адреса их представлений. |
| `arg3` | В обычном `mulAdd` `arg3` — третье слагаемое. В `M_add/sub/mul/div/rem` `arg3` — результат; в `M_mulAdd` третье значение — `arg3`, результат — `arg4`. |

- [`number.float\f16_add`](../../docs/core_catalog/bindings/number.lm2#L13300)

  **Форма вызова [`f16_add`](../../docs/core_catalog/bindings/number.lm2#L13300):**

  ```lm2
  number.float\softfloat\f16_add(input_arg1 input_arg2)
  ```

  <a id="worked-capi_5480714c999883ca"></a>
  **Пример на LMX · `f16_add`**

  Соберём входные данные для `f16_add` в одном описании метода.

  ```lm2
  ReadF16Add:
      inputFloat16T1 :number.float\softfloat\float16_t
      inputFloat16T2 :number.float\softfloat\float16_t
      return: number.float\softfloat\float16_t
      run:
          return: number.float\softfloat\f16_add(inputFloat16T1 inputFloat16T2)
  ```

  При вызове `run` получим значение типа `float16_t`. Его можно передать следующему методу с таким же типом входа.

  **Реализация C:** [f16_add.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_add.c&lang=ru#line-43)

  Источник: [softfloat.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-157) · [LMX adapter: number.lm2:13294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13294) · [f16_add.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_add.c&lang=ru#line-43)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_5480714c999883ca).

  <a id="reading-method-capi_5480714c999883ca"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\f16_div`](../../docs/core_catalog/bindings/number.lm2#L13306)

  **Форма вызова [`f16_div`](../../docs/core_catalog/bindings/number.lm2#L13306):**

  ```lm2
  number.float\softfloat\f16_div(input_arg1 input_arg2)
  ```

  **Реализация C:** [f16_div.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_div.c&lang=ru#line-47)

  Источник: [softfloat.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-161) · [LMX adapter: number.lm2:13294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13294) · [f16_div.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_div.c&lang=ru#line-47)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_5d3c905956ae4dcc).

  <a id="reading-method-capi_5d3c905956ae4dcc"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\f16_mul`](../../docs/core_catalog/bindings/number.lm2#L13312)

  **Форма вызова [`f16_mul`](../../docs/core_catalog/bindings/number.lm2#L13312):**

  ```lm2
  number.float\softfloat\f16_mul(input_arg1 input_arg2)
  ```

  **Реализация C:** [f16_mul.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_mul.c&lang=ru#line-44)

  Источник: [softfloat.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-159) · [LMX adapter: number.lm2:13294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13294) · [f16_mul.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_mul.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_840d3e110aae4c0b).

  <a id="reading-method-capi_840d3e110aae4c0b"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\f16_mulAdd`](../../docs/core_catalog/bindings/number.lm2#L13335)

  **Форма вызова [`f16_mulAdd`](../../docs/core_catalog/bindings/number.lm2#L13335):**

  ```lm2
  number.float\softfloat\f16_mulAdd(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [f16_mulAdd.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_mulAdd.c&lang=ru#line-42)

  Источник: [softfloat.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-160) · [LMX adapter: number.lm2:13328](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13328) · [f16_mulAdd.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_mulAdd.c&lang=ru#line-42)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_644e0c15c30540a4).

  <a id="reading-method-capi_644e0c15c30540a4"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\f16_rem`](../../docs/core_catalog/bindings/number.lm2#L13318)

  **Форма вызова [`f16_rem`](../../docs/core_catalog/bindings/number.lm2#L13318):**

  ```lm2
  number.float\softfloat\f16_rem(input_arg1 input_arg2)
  ```

  **Реализация C:** [f16_rem.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_rem.c&lang=ru#line-44)

  Источник: [softfloat.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-162) · [LMX adapter: number.lm2:13294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13294) · [f16_rem.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_rem.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_432477f7a1b7ed24).

  <a id="reading-method-capi_432477f7a1b7ed24"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\f16_sub`](../../docs/core_catalog/bindings/number.lm2#L13324)

  **Форма вызова [`f16_sub`](../../docs/core_catalog/bindings/number.lm2#L13324):**

  ```lm2
  number.float\softfloat\f16_sub(input_arg1 input_arg2)
  ```

  **Реализация C:** [f16_sub.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_sub.c&lang=ru#line-43)

  Источник: [softfloat.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-158) · [LMX adapter: number.lm2:13294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13294) · [f16_sub.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_sub.c&lang=ru#line-43)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_eedc30f6086699d9).

  <a id="reading-method-capi_eedc30f6086699d9"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

<a id="family-f32-3"></a>
### Формат binary32

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1`, `arg2` | Первый и второй операнды. В `M`-формах передаются адреса их представлений. |
| `arg3` | В обычном `mulAdd` `arg3` — третье слагаемое. В `M_add/sub/mul/div/rem` `arg3` — результат; в `M_mulAdd` третье значение — `arg3`, результат — `arg4`. |

- [`number.float\f32_add`](../../docs/core_catalog/bindings/number.lm2#L13440)

  **Форма вызова [`f32_add`](../../docs/core_catalog/bindings/number.lm2#L13440):**

  ```lm2
  number.float\softfloat\f32_add(input_arg1 input_arg2)
  ```

  <a id="worked-capi_1c243ee297004c7e"></a>
  **Пример на LMX · `f32_add`**

  Соберём входные данные для `f32_add` в одном описании метода.

  ```lm2
  ReadF32Add:
      inputFloat32T1 :number.float\softfloat\float32_t
      inputFloat32T2 :number.float\softfloat\float32_t
      return: number.float\softfloat\float32_t
      run:
          return: number.float\softfloat\f32_add(inputFloat32T1 inputFloat32T2)
  ```

  При вызове `run` получим значение типа `float32_t`. Его можно передать следующему методу с таким же типом входа.

  **Реализация C:** [f32_add.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_add.c&lang=ru#line-43)

  Источник: [softfloat.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-192) · [LMX adapter: number.lm2:13434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13434) · [f32_add.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_add.c&lang=ru#line-43)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_1c243ee297004c7e).

  <a id="reading-method-capi_1c243ee297004c7e"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\f32_div`](../../docs/core_catalog/bindings/number.lm2#L13446)

  **Форма вызова [`f32_div`](../../docs/core_catalog/bindings/number.lm2#L13446):**

  ```lm2
  number.float\softfloat\f32_div(input_arg1 input_arg2)
  ```

  **Реализация C:** [f32_div.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_div.c&lang=ru#line-44)

  Источник: [softfloat.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-196) · [LMX adapter: number.lm2:13434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13434) · [f32_div.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_div.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_906bc918952e7d7c).

  <a id="reading-method-capi_906bc918952e7d7c"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\f32_mul`](../../docs/core_catalog/bindings/number.lm2#L13452)

  **Форма вызова [`f32_mul`](../../docs/core_catalog/bindings/number.lm2#L13452):**

  ```lm2
  number.float\softfloat\f32_mul(input_arg1 input_arg2)
  ```

  **Реализация C:** [f32_mul.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_mul.c&lang=ru#line-44)

  Источник: [softfloat.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-194) · [LMX adapter: number.lm2:13434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13434) · [f32_mul.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_mul.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_6610eaaa4e6c7374).

  <a id="reading-method-capi_6610eaaa4e6c7374"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\f32_mulAdd`](../../docs/core_catalog/bindings/number.lm2#L13475)

  **Форма вызова [`f32_mulAdd`](../../docs/core_catalog/bindings/number.lm2#L13475):**

  ```lm2
  number.float\softfloat\f32_mulAdd(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [f32_mulAdd.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_mulAdd.c&lang=ru#line-42)

  Источник: [softfloat.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-195) · [LMX adapter: number.lm2:13468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13468) · [f32_mulAdd.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_mulAdd.c&lang=ru#line-42)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_134c0c119f596a27).

  <a id="reading-method-capi_134c0c119f596a27"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\f32_rem`](../../docs/core_catalog/bindings/number.lm2#L13458)

  **Форма вызова [`f32_rem`](../../docs/core_catalog/bindings/number.lm2#L13458):**

  ```lm2
  number.float\softfloat\f32_rem(input_arg1 input_arg2)
  ```

  **Реализация C:** [f32_rem.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_rem.c&lang=ru#line-44)

  Источник: [softfloat.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-197) · [LMX adapter: number.lm2:13434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13434) · [f32_rem.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_rem.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_38a8e6fe8acdfb48).

  <a id="reading-method-capi_38a8e6fe8acdfb48"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\f32_sub`](../../docs/core_catalog/bindings/number.lm2#L13464)

  **Форма вызова [`f32_sub`](../../docs/core_catalog/bindings/number.lm2#L13464):**

  ```lm2
  number.float\softfloat\f32_sub(input_arg1 input_arg2)
  ```

  **Реализация C:** [f32_sub.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_sub.c&lang=ru#line-43)

  Источник: [softfloat.h:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-193) · [LMX adapter: number.lm2:13434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13434) · [f32_sub.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_sub.c&lang=ru#line-43)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_59569f001979613b).

  <a id="reading-method-capi_59569f001979613b"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

<a id="family-f64-3"></a>
### Формат binary64

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1`, `arg2` | Первый и второй операнды. В `M`-формах передаются адреса их представлений. |
| `arg3` | В обычном `mulAdd` `arg3` — третье слагаемое. В `M_add/sub/mul/div/rem` `arg3` — результат; в `M_mulAdd` третье значение — `arg3`, результат — `arg4`. |

- [`number.float\f64_add`](../../docs/core_catalog/bindings/number.lm2#L13580)

  **Форма вызова [`f64_add`](../../docs/core_catalog/bindings/number.lm2#L13580):**

  ```lm2
  number.float\softfloat\f64_add(input_arg1 input_arg2)
  ```

  <a id="worked-capi_6be15be8fda95332"></a>
  **Пример на LMX · `f64_add`**

  Соберём входные данные для `f64_add` в одном описании метода.

  ```lm2
  ReadF64Add:
      inputFloat64T1 :number.float\softfloat\float64_t
      inputFloat64T2 :number.float\softfloat\float64_t
      return: number.float\softfloat\float64_t
      run:
          return: number.float\softfloat\f64_add(inputFloat64T1 inputFloat64T2)
  ```

  При вызове `run` получим значение типа `float64_t`. Его можно передать следующему методу с таким же типом входа.

  **Реализация C:** [f64_add.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_add.c&lang=ru#line-43)

  Источник: [softfloat.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-227) · [LMX adapter: number.lm2:13574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13574) · [f64_add.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_add.c&lang=ru#line-43)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_6be15be8fda95332).

  <a id="reading-method-capi_6be15be8fda95332"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

  <a id="scenario-more_science_ieee_addition_flags"></a>
  **Точное сложение и флаг округления IEEE 754**

  Сложим 1.5 и 2.25 в программном формате binary64. Затем сложим 1 и 2⁻⁵³ при округлении к ближайшему чётному: это ровно середина между соседними числами.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/numeric_extra_softfloat.lm2"

  IeeeAdditionFlags:
      return: int
      run:
          uint_fast8_t:
              old_mode := numeric_extra_softfloat.roundingMode()
              old_flags := numeric_extra_softfloat.exceptionFlags()
          numeric_extra_softfloat.setRoundingMode(numeric_extra_softfloat.roundToNearestEven())
          numeric_extra_softfloat.setExceptionFlags(0)
          number.float\softfloat\float64_t: a b
          a\v := 0x3ff8000000000000
          b\v := 0x4002000000000000
          sum :number.float\softfloat\float64_t number.float\f64_add(a b)
          standard.assert(sum\v = 0x400e000000000000 && numeric_extra_softfloat.exceptionFlags() = 0)
          a\v := 0x3ff0000000000000
          b\v := 0x3ca0000000000000
          sum := number.float\f64_add(a b)
          standard.assert(sum\v = a\v && numeric_extra_softfloat.exceptionFlags() = numeric_extra_softfloat.inexactFlag())
          numeric_extra_softfloat.setRoundingMode(old_mode)
          numeric_extra_softfloat.setExceptionFlags(old_flags)
          standard.puts("binary64: 1.5 + 2.25 = 3.75; 1 + 2^-53 rounds to 1 with Inexact")
          return: 0
  ```

  Первое сложение даёт 3.75 без исключений. Второе округляется к 1 и устанавливает флаг Inexact; прежние режим и флаги восстанавливаются.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_ieee_addition_flags.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_ieee_addition_flags.lm3&lang=ru&ref=main#line-1)

- [`number.float\f64_div`](../../docs/core_catalog/bindings/number.lm2#L13586)

  **Форма вызова [`f64_div`](../../docs/core_catalog/bindings/number.lm2#L13586):**

  ```lm2
  number.float\softfloat\f64_div(input_arg1 input_arg2)
  ```

  **Реализация C:** [f64_div.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_div.c&lang=ru#line-44)

  Источник: [softfloat.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-231) · [LMX adapter: number.lm2:13574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13574) · [f64_div.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_div.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_d4957181f28596f8).

  <a id="reading-method-capi_d4957181f28596f8"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\f64_mul`](../../docs/core_catalog/bindings/number.lm2#L13592)

  **Форма вызова [`f64_mul`](../../docs/core_catalog/bindings/number.lm2#L13592):**

  ```lm2
  number.float\softfloat\f64_mul(input_arg1 input_arg2)
  ```

  **Реализация C:** [f64_mul.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_mul.c&lang=ru#line-44)

  Источник: [softfloat.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-229) · [LMX adapter: number.lm2:13574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13574) · [f64_mul.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_mul.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_9420b1b8c354b179).

  <a id="reading-method-capi_9420b1b8c354b179"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\f64_mulAdd`](../../docs/core_catalog/bindings/number.lm2#L13615)

  **Форма вызова [`f64_mulAdd`](../../docs/core_catalog/bindings/number.lm2#L13615):**

  ```lm2
  number.float\softfloat\f64_mulAdd(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [f64_mulAdd.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_mulAdd.c&lang=ru#line-42)

  Источник: [softfloat.h:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-230) · [LMX adapter: number.lm2:13608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13608) · [f64_mulAdd.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_mulAdd.c&lang=ru#line-42)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_d1e7aa96cf23a65d).

  <a id="reading-method-capi_d1e7aa96cf23a65d"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\f64_rem`](../../docs/core_catalog/bindings/number.lm2#L13598)

  **Форма вызова [`f64_rem`](../../docs/core_catalog/bindings/number.lm2#L13598):**

  ```lm2
  number.float\softfloat\f64_rem(input_arg1 input_arg2)
  ```

  **Реализация C:** [f64_rem.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_rem.c&lang=ru#line-44)

  Источник: [softfloat.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-232) · [LMX adapter: number.lm2:13574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13574) · [f64_rem.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_rem.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_8aa8e33ed3f113fd).

  <a id="reading-method-capi_8aa8e33ed3f113fd"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.float\f64_sub`](../../docs/core_catalog/bindings/number.lm2#L13604)

  **Форма вызова [`f64_sub`](../../docs/core_catalog/bindings/number.lm2#L13604):**

  ```lm2
  number.float\softfloat\f64_sub(input_arg1 input_arg2)
  ```

  **Реализация C:** [f64_sub.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_sub.c&lang=ru#line-43)

  Источник: [softfloat.h:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-228) · [LMX adapter: number.lm2:13574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13574) · [f64_sub.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_sub.c&lang=ru#line-43)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_1b5a96a2a6076c40).

  <a id="reading-method-capi_1b5a96a2a6076c40"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

<a id="purpose-transcendental"></a>
## Степени, корни и специальные функции

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1` | Число, из которого вычисляется квадратный корень. |
| `arg2` | Выходное представление в `extF80M_sqrt` и `f128M_sqrt`; остальные формы возвращают число значением. |

- [`number.float\extF80M_sqrt`](../../docs/core_catalog/bindings/number.lm2#L14553)

  **Форма вызова [`extF80M_sqrt`](../../docs/core_catalog/bindings/number.lm2#L14553):**

  ```lm2
  number.float\softfloat\extF80M_sqrt(input_arg1 input_arg2)
  ```

  **Реализация C — варианты исходников:** [extF80M_sqrt.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_sqrt.c&lang=ru#line-46) · [extF80M_sqrt.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_sqrt.c&lang=ru#line-55)

  Источник: [softfloat.h:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-299) · [LMX adapter: number.lm2:14547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14547) · [extF80M_sqrt.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_sqrt.c&lang=ru#line-46)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_6e187ecc809b35af).

  <a id="reading-method-capi_6e187ecc809b35af"></a>

  [По теме: Как elementary functions связывают рост, масштаб и углы](../read.html?doc=html/reading/elementary-functions.ru.md&lang=ru)

- [`number.float\extF80_sqrt`](../../docs/core_catalog/bindings/number.lm2#L13021)

  **Форма вызова [`extF80_sqrt`](../../docs/core_catalog/bindings/number.lm2#L13021):**

  ```lm2
  number.float\softfloat\extF80_sqrt(input_arg1)
  ```

  **Реализация C:** [extF80_sqrt.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_sqrt.c&lang=ru#line-44)

  Источник: [softfloat.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-270) · [LMX adapter: number.lm2:13016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13016) · [extF80_sqrt.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_sqrt.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_60b84e9cfac9b587).

  <a id="reading-method-capi_60b84e9cfac9b587"></a>

  [По теме: Как elementary functions связывают рост, масштаб и углы](../read.html?doc=html/reading/elementary-functions.ru.md&lang=ru)

- [`number.float\f128M_sqrt`](../../docs/core_catalog/bindings/number.lm2#L14752)

  **Форма вызова [`f128M_sqrt`](../../docs/core_catalog/bindings/number.lm2#L14752):**

  ```lm2
  number.float\softfloat\f128M_sqrt(input_arg1 input_arg2)
  ```

  **Реализация C — варианты исходников:** [f128M_sqrt.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_sqrt.c&lang=ru#line-46) · [f128M_sqrt.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_sqrt.c&lang=ru#line-55)

  Источник: [softfloat.h:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-362) · [LMX adapter: number.lm2:14746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14746) · [f128M_sqrt.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_sqrt.c&lang=ru#line-46)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_c9458016fc81db43).

  <a id="reading-method-capi_c9458016fc81db43"></a>

  [По теме: Как elementary functions связывают рост, масштаб и углы](../read.html?doc=html/reading/elementary-functions.ru.md&lang=ru)

- [`number.float\f128_sqrt`](../../docs/core_catalog/bindings/number.lm2#L13150)

  **Форма вызова [`f128_sqrt`](../../docs/core_catalog/bindings/number.lm2#L13150):**

  ```lm2
  number.float\softfloat\f128_sqrt(input_arg1)
  ```

  **Реализация C:** [f128_sqrt.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_sqrt.c&lang=ru#line-44)

  Источник: [softfloat.h:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-331) · [LMX adapter: number.lm2:13145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13145) · [f128_sqrt.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_sqrt.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_5ff6f7af24468277).

  <a id="reading-method-capi_5ff6f7af24468277"></a>

  [По теме: Как elementary functions связывают рост, масштаб и углы](../read.html?doc=html/reading/elementary-functions.ru.md&lang=ru)

- [`number.float\f16_sqrt`](../../docs/core_catalog/bindings/number.lm2#L13290)

  **Форма вызова [`f16_sqrt`](../../docs/core_catalog/bindings/number.lm2#L13290):**

  ```lm2
  number.float\softfloat\f16_sqrt(input_arg1)
  ```

  <a id="worked-capi_6c9d879d129b7849"></a>
  **Пример на LMX · `f16_sqrt`**

  Соберём входные данные для `f16_sqrt` в одном описании метода.

  ```lm2
  ReadF16Sqrt:
      inputFloat16T1 :number.float\softfloat\float16_t
      return: number.float\softfloat\float16_t
      run:
          return: number.float\softfloat\f16_sqrt(inputFloat16T1)
  ```

  При вызове `run` получим значение типа `float16_t`. Его можно передать следующему методу с таким же типом входа.

  **Реализация C:** [f16_sqrt.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_sqrt.c&lang=ru#line-47)

  Источник: [softfloat.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-163) · [LMX adapter: number.lm2:13285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13285) · [f16_sqrt.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_sqrt.c&lang=ru#line-47)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_6c9d879d129b7849).

  <a id="reading-method-capi_6c9d879d129b7849"></a>

  [По теме: Как elementary functions связывают рост, масштаб и углы](../read.html?doc=html/reading/elementary-functions.ru.md&lang=ru)

- [`number.float\f32_sqrt`](../../docs/core_catalog/bindings/number.lm2#L13430)

  **Форма вызова [`f32_sqrt`](../../docs/core_catalog/bindings/number.lm2#L13430):**

  ```lm2
  number.float\softfloat\f32_sqrt(input_arg1)
  ```

  **Реализация C:** [f32_sqrt.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_sqrt.c&lang=ru#line-44)

  Источник: [softfloat.h:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-198) · [LMX adapter: number.lm2:13425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13425) · [f32_sqrt.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_sqrt.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_da15f789be9e1d22).

  <a id="reading-method-capi_da15f789be9e1d22"></a>

  [По теме: Как elementary functions связывают рост, масштаб и углы](../read.html?doc=html/reading/elementary-functions.ru.md&lang=ru)

- [`number.float\f64_sqrt`](../../docs/core_catalog/bindings/number.lm2#L13570)

  **Форма вызова [`f64_sqrt`](../../docs/core_catalog/bindings/number.lm2#L13570):**

  ```lm2
  number.float\softfloat\f64_sqrt(input_arg1)
  ```

  **Реализация C:** [f64_sqrt.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_sqrt.c&lang=ru#line-44)

  Источник: [softfloat.h:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-233) · [LMX adapter: number.lm2:13565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13565) · [f64_sqrt.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_sqrt.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_f43747a304a4ec1f).

  <a id="reading-method-capi_f43747a304a4ec1f"></a>

  [По теме: Как elementary functions связывают рост, масштаб и углы](../read.html?doc=html/reading/elementary-functions.ru.md&lang=ru)

<a id="purpose-context"></a>
## Контексты, память и диагностика

**Аргументы:** `arg1` — Битовая маска флагов IEEE 754, добавляемая к текущему состоянию SoftFloat.

- [`number.float\softfloat_raiseFlags`](../../docs/core_catalog/bindings/number.lm2#L15122)

  ---------------------------------------------------------------------------- | Вызывает исключения, указанные `flags'. Floating-point traps can be | defined here if desired. It is currently not possible for such a trap | to substitute a result value. If traps are not implemented, this routine | should be simply `softfloat_exceptionFlags |= flags;'. ----------------------------------------------------------------------------

  **Форма вызова [`softfloat_raiseFlags`](../../docs/core_catalog/bindings/number.lm2#L15122):**

  ```lm2
  number.float\softfloat\softfloat_raiseFlags(input_arg1)
  ```

  <a id="worked-capi_6c03e5dc42ae5b4e"></a>
  **Пример на LMX · `softfloat_raiseFlags`**

  Посчитаем вызовы `softfloat_raiseFlags` при обработке очередного элемента.

  ```lm2
  if: hasItem
      number.float\softfloat\softfloat_raiseFlags(inputUintFast8T1)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  **Реализация C:** [softfloat_raiseFlags.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2F8086-SSE%2Fsoftfloat_raiseFlags.c&lang=ru#line-46)

  Источник: [softfloat_raiseFlags.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2F8086-SSE%2Fsoftfloat_raiseFlags.c&lang=ru#line-40) · [softfloat.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-95) · [LMX adapter: number.lm2:15115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-15115)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#method-capi_6c03e5dc42ae5b4e).

  <a id="reading-method-capi_6c03e5dc42ae5b4e"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

[Все группы операторов](../operators.ru.md)
