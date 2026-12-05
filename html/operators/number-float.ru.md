# Числа с плавающей точкой

Числа с плавающей точкой — библиотеки Berkeley SoftFloat и FP16.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `number\float`.

Эти операции используют явно заданные двоичные форматы: binary16, binary32, binary64, расширенный 80-битный и binary128. Аргумент содержит код числа соответствующего формата. Преобразования `fp16_ieee` используют IEEE binary16, а `fp16_alt` — альтернативный 16-битный формат ARM.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| FP16 | [Справка](../../docs/core_catalog/bindings/numeric_extra_fp16.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/numeric_extra_fp16.lm3) | Преобразования половинной точности IEEE и альтернативного формата ARM. |
| Berkeley SoftFloat | [Справка](../../docs/core_catalog/bindings/numeric_extra_softfloat.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3) | Программные операции IEEE над структурами с явными битовыми представлениями чисел. |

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

- [`number\float\extF80M_roundToInt`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L2153)
- [`number\float\extF80M_to_f128M`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L2195)
- [`number\float\extF80M_to_f16`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L2208)
- [`number\float\extF80M_to_f32`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L2220)
- [`number\float\extF80M_to_f64`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L2232)
- [`number\float\extF80M_to_i32`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L2244)
- [`number\float\extF80M_to_i32_r_minMag`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L2258)
- [`number\float\extF80M_to_i64`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L2271)
- [`number\float\extF80M_to_i64_r_minMag`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L2285)
- [`number\float\extF80M_to_ui32`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L2298)
- [`number\float\extF80M_to_ui32_r_minMag`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L2312)
- [`number\float\extF80M_to_ui64`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L2325)
- [`number\float\extF80M_to_ui64_r_minMag`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L2339)
- [`number\float\extF80_roundToInt`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L2494)
- [`number\float\extF80_to_f128`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L2533)
- [`number\float\extF80_to_f16`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L2545)
- [`number\float\extF80_to_f32`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L2557)
- [`number\float\extF80_to_f64`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L2569)
- [`number\float\extF80_to_i32`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L2581)
- [`number\float\extF80_to_i32_r_minMag`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L2595)
- [`number\float\extF80_to_i64`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L2608)
- [`number\float\extF80_to_i64_r_minMag`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L2622)
- [`number\float\extF80_to_ui32`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L2635)
- [`number\float\extF80_to_ui32_r_minMag`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L2649)
- [`number\float\extF80_to_ui64`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L2662)
- [`number\float\extF80_to_ui64_r_minMag`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L2676)


<a id="family-f128"></a>
### Формат binary128

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1` | Исходное число; в формах с `M` передаётся адрес 80-/128-битного представления. |
| `arg2`, `arg3` | Для `to_i*`, `to_ui*` и `roundToInt`: `arg2` — режим округления, `arg3` — `exact` (отмечать потерю точности). У `_r_minMag` режим фиксирован, `exact` передаётся как `arg2`. |
| `arg2`, `arg4` | Для `to_extF80M`/`to_f128M` `arg2` — выходное представление; у `M_roundToInt` результат записывается через `arg4`. |

- [`number\float\f128M_roundToInt`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L2850)
- [`number\float\f128M_to_extF80M`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L2892)
- [`number\float\f128M_to_f16`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L2905)
- [`number\float\f128M_to_f32`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L2917)
- [`number\float\f128M_to_f64`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L2929)
- [`number\float\f128M_to_i32`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L2941)
- [`number\float\f128M_to_i32_r_minMag`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L2955)
- [`number\float\f128M_to_i64`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L2968)
- [`number\float\f128M_to_i64_r_minMag`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L2982)
- [`number\float\f128M_to_ui32`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L2995)
- [`number\float\f128M_to_ui32_r_minMag`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L3009)
- [`number\float\f128M_to_ui64`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L3022)
- [`number\float\f128M_to_ui64_r_minMag`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L3036)
- [`number\float\f128_roundToInt`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L3205)
- [`number\float\f128_to_extF80`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L3244)
- [`number\float\f128_to_f16`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L3256)
- [`number\float\f128_to_f32`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L3268)
- [`number\float\f128_to_f64`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L3280)
- [`number\float\f128_to_i32`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L3292)
- [`number\float\f128_to_i32_r_minMag`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L3306)
- [`number\float\f128_to_i64`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L3319)
- [`number\float\f128_to_i64_r_minMag`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L3333)
- [`number\float\f128_to_ui32`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L3346)
- [`number\float\f128_to_ui32_r_minMag`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L3360)
- [`number\float\f128_to_ui64`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L3373)
- [`number\float\f128_to_ui64_r_minMag`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L3387)


<a id="family-f16"></a>
### 16-битные представления

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1` | Исходное число; в формах с `M` передаётся адрес 80-/128-битного представления. |
| `arg2`, `arg3` | Для `to_i*`, `to_ui*` и `roundToInt`: `arg2` — режим округления, `arg3` — `exact` (отмечать потерю точности). У `_r_minMag` режим фиксирован, `exact` передаётся как `arg2`. |
| `arg2` | Для `to_extF80M`/`to_f128M` `arg2` — выходное представление; у `M_roundToInt` результат записывается через `arg4`. |
| `h`, `f`, `encoded`, `value` | У fp16 вход — 16-битный код либо значение float32. Семейства `ieee` и `alt` используют свои 16-битные форматы. |

- [`number\float\f16_roundToInt`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L3556)
- [`number\float\f16_to_extF80`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L3595)
- [`number\float\f16_to_extF80M`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L3607)
- [`number\float\f16_to_f128`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L3620)
- [`number\float\f16_to_f128M`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L3632)
- [`number\float\f16_to_f32`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L3645)
- [`number\float\f16_to_f64`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L3657)
- [`number\float\f16_to_i32`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L3669)
- [`number\float\f16_to_i32_r_minMag`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L3683)
- [`number\float\f16_to_i64`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L3696)
- [`number\float\f16_to_i64_r_minMag`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L3710)
- [`number\float\f16_to_ui32`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L3723)
- [`number\float\f16_to_ui32_r_minMag`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L3737)
- [`number\float\f16_to_ui64`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L3750)
- [`number\float\f16_to_ui64_r_minMag`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L3764)
- [`number\float\fp16_alt_from_fp32_value`](../../docs/core_catalog/bindings/numeric_extra_fp16.lm3#L99)
- [`number\float\fp16_alt_to_fp32_bits`](../../docs/core_catalog/bindings/numeric_extra_fp16.lm3#L111)
- [`number\float\fp16_alt_to_fp32_value`](../../docs/core_catalog/bindings/numeric_extra_fp16.lm3#L123)
- [`number\float\fp16_ieee_from_fp32_value`](../../docs/core_catalog/bindings/numeric_extra_fp16.lm3#L135)
- [`number\float\fp16_ieee_to_fp32_bits`](../../docs/core_catalog/bindings/numeric_extra_fp16.lm3#L147)
- [`number\float\fp16_ieee_to_fp32_value`](../../docs/core_catalog/bindings/numeric_extra_fp16.lm3#L159)
- [`number\float\lmx_fp16_alt_from_float`](../../docs/core_catalog/bindings/numeric_extra_fp16.lm3#L171)
- [`number\float\lmx_fp16_alt_to_float`](../../docs/core_catalog/bindings/numeric_extra_fp16.lm3#L183)
- [`number\float\lmx_fp16_ieee_from_float`](../../docs/core_catalog/bindings/numeric_extra_fp16.lm3#L195)
- [`number\float\lmx_fp16_ieee_to_float`](../../docs/core_catalog/bindings/numeric_extra_fp16.lm3#L207)

<a id="example-capi_e39a35e284e54833"></a>
#### Пример: `number\float\lmx_fp16_ieee_to_float`

Декодирование битов IEEE binary16 0x3e00 в точно представимое float 1.5.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_numeric_extra_fp16\capi_e39a35e284e54833(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `arg_encoded` | `15872` — Код IEEE binary16 `0x3e00`, хранимый в `uint16_t`. |

В проверке примера ожидается: `1.5`.

[Пример на LMX](../../docs/core_catalog/bindings/numeric_extra_fp16.help.lmx#L44) · [Тест на LMX](../../docs/core_catalog/bindings/numeric_extra_fp16.help.lmx#L61)


<a id="family-f32"></a>
### Формат binary32

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1` | Исходное число; в формах с `M` передаётся адрес 80-/128-битного представления. |
| `arg2`, `arg3` | Для `to_i*`, `to_ui*` и `roundToInt`: `arg2` — режим округления, `arg3` — `exact` (отмечать потерю точности). У `_r_minMag` режим фиксирован, `exact` передаётся как `arg2`. |
| `arg2` | Для `to_extF80M`/`to_f128M` `arg2` — выходное представление; у `M_roundToInt` результат записывается через `arg4`. |

- [`number\float\f32_roundToInt`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L3933)
- [`number\float\f32_to_extF80`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L3972)
- [`number\float\f32_to_extF80M`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L3984)
- [`number\float\f32_to_f128`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L3997)
- [`number\float\f32_to_f128M`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L4009)
- [`number\float\f32_to_f16`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L4022)
- [`number\float\f32_to_f64`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L4034)
- [`number\float\f32_to_i32`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L4046)
- [`number\float\f32_to_i32_r_minMag`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L4060)
- [`number\float\f32_to_i64`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L4073)
- [`number\float\f32_to_i64_r_minMag`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L4087)
- [`number\float\f32_to_ui32`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L4100)
- [`number\float\f32_to_ui32_r_minMag`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L4114)
- [`number\float\f32_to_ui64`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L4127)
- [`number\float\f32_to_ui64_r_minMag`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L4141)


<a id="family-f64"></a>
### Формат binary64

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1` | Исходное число; в формах с `M` передаётся адрес 80-/128-битного представления. |
| `arg2`, `arg3` | Для `to_i*`, `to_ui*` и `roundToInt`: `arg2` — режим округления, `arg3` — `exact` (отмечать потерю точности). У `_r_minMag` режим фиксирован, `exact` передаётся как `arg2`. |
| `arg2` | Для `to_extF80M`/`to_f128M` `arg2` — выходное представление; у `M_roundToInt` результат записывается через `arg4`. |

- [`number\float\f64_roundToInt`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L4310)
- [`number\float\f64_to_extF80`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L4349)
- [`number\float\f64_to_extF80M`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L4361)
- [`number\float\f64_to_f128`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L4374)
- [`number\float\f64_to_f128M`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L4386)
- [`number\float\f64_to_f16`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L4399)
- [`number\float\f64_to_f32`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L4411)
- [`number\float\f64_to_i32`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L4423)
- [`number\float\f64_to_i32_r_minMag`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L4437)
- [`number\float\f64_to_i64`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L4450)
- [`number\float\f64_to_i64_r_minMag`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L4464)
- [`number\float\f64_to_ui32`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L4477)
- [`number\float\f64_to_ui32_r_minMag`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L4491)
- [`number\float\f64_to_ui64`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L4504)
- [`number\float\f64_to_ui64_r_minMag`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L4518)


<a id="family-integers"></a>
### Целые числа

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1` | Целое входное значение соответствующей знаковости и разрядности. |
| `arg2` | В `to_extF80M`/`to_f128M` — место для выходного представления; прочие формы возвращают число значением. |

- [`number\float\i32_to_extF80`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L4531)
- [`number\float\i32_to_extF80M`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L4543)
- [`number\float\i32_to_f128`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L4556)
- [`number\float\i32_to_f128M`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L4568)
- [`number\float\i32_to_f16`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L4581)
- [`number\float\i32_to_f32`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L4593)
- [`number\float\i32_to_f64`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L4605)
- [`number\float\i64_to_extF80`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L4617)
- [`number\float\i64_to_extF80M`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L4629)
- [`number\float\i64_to_f128`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L4642)
- [`number\float\i64_to_f128M`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L4654)
- [`number\float\i64_to_f16`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L4667)
- [`number\float\i64_to_f32`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L4679)
- [`number\float\i64_to_f64`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L4691)
- [`number\float\ui32_to_extF80`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L4715)
- [`number\float\ui32_to_extF80M`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L4727)
- [`number\float\ui32_to_f128`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L4740)
- [`number\float\ui32_to_f128M`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L4752)
- [`number\float\ui32_to_f16`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L4765)
- [`number\float\ui32_to_f32`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L4777)
- [`number\float\ui32_to_f64`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L4789)
- [`number\float\ui64_to_extF80`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L4801)
- [`number\float\ui64_to_extF80M`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L4813)
- [`number\float\ui64_to_f128`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L4826)
- [`number\float\ui64_to_f128M`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L4838)
- [`number\float\ui64_to_f16`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L4851)
- [`number\float\ui64_to_f32`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L4863)
- [`number\float\ui64_to_f64`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L4875)


<a id="purpose-comparison"></a>
## Сравнение и классификация чисел


<a id="family-f80-2"></a>
### Расширенный 80-битный формат

**Аргументы:** `arg1`, `arg2` — Сравниваемые числа; `isSignalingNaN` получает только `arg1`. В `M`-формах оба операнда передаются адресами.

- [`number\float\extF80M_eq`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L2035)
- [`number\float\extF80M_eq_signaling`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L2048)
- [`number\float\extF80M_isSignalingNaN`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L2061)
- [`number\float\extF80M_le`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L2073)
- [`number\float\extF80M_le_quiet`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L2086)
- [`number\float\extF80M_lt`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L2099)
- [`number\float\extF80M_lt_quiet`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L2112)
- [`number\float\extF80_eq`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L2378)
- [`number\float\extF80_eq_signaling`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L2391)
- [`number\float\extF80_isSignalingNaN`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L2404)
- [`number\float\extF80_le`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L2416)
- [`number\float\extF80_le_quiet`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L2429)
- [`number\float\extF80_lt`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L2442)
- [`number\float\extF80_lt_quiet`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L2455)


<a id="family-f128-2"></a>
### Формат binary128

**Аргументы:** `arg1`, `arg2` — Сравниваемые числа; `isSignalingNaN` получает только `arg1`. В `M`-формах оба операнда передаются адресами.

- [`number\float\f128M_eq`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L2717)
- [`number\float\f128M_eq_signaling`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L2730)
- [`number\float\f128M_isSignalingNaN`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L2743)
- [`number\float\f128M_le`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L2755)
- [`number\float\f128M_le_quiet`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L2768)
- [`number\float\f128M_lt`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L2781)
- [`number\float\f128M_lt_quiet`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L2794)
- [`number\float\f128_eq`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L3075)
- [`number\float\f128_eq_signaling`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L3088)
- [`number\float\f128_isSignalingNaN`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L3101)
- [`number\float\f128_le`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L3113)
- [`number\float\f128_le_quiet`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L3126)
- [`number\float\f128_lt`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L3139)
- [`number\float\f128_lt_quiet`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L3152)


<a id="family-f16-2"></a>
### 16-битные представления

**Аргументы:** `arg1`, `arg2` — Сравниваемые числа; `isSignalingNaN` получает только `arg1`. В `M`-формах оба операнда передаются адресами.

- [`number\float\f16_eq`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L3426)
- [`number\float\f16_eq_signaling`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L3439)
- [`number\float\f16_isSignalingNaN`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L3452)
- [`number\float\f16_le`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L3464)
- [`number\float\f16_le_quiet`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L3477)
- [`number\float\f16_lt`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L3490)
- [`number\float\f16_lt_quiet`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L3503)


<a id="family-f32-2"></a>
### Формат binary32

**Аргументы:** `arg1`, `arg2` — Сравниваемые числа; `isSignalingNaN` получает только `arg1`. В `M`-формах оба операнда передаются адресами.

- [`number\float\f32_eq`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L3803)
- [`number\float\f32_eq_signaling`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L3816)
- [`number\float\f32_isSignalingNaN`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L3829)
- [`number\float\f32_le`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L3841)
- [`number\float\f32_le_quiet`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L3854)
- [`number\float\f32_lt`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L3867)
- [`number\float\f32_lt_quiet`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L3880)

<a id="example-capi_fd52152f1afd7d6e"></a>
#### Пример: `number\float\f32_eq`

Сравнение binary32 +0 и -0: по IEEE эти нули равны.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_numeric_extra_softfloat\capi_fd52152f1afd7d6e(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `arg_arg1` | Допустимый `float32_t` с полем `v = 0x00000000`. |
| `arg_arg2` | Допустимый `float32_t` с полем `v = 0x80000000`. |

Условия примера:

- Требуется точное размещение полей составного `float32_t`; аргументы платформенного `float` его не заменяют. Логический результат использует закреплённый ABI `_Bool`.

В проверке примера ожидается: `1`.

[Пример на LMX](../../docs/core_catalog/bindings/numeric_extra_softfloat.help.lmx#L47) · [Тест на LMX](../../docs/core_catalog/bindings/numeric_extra_softfloat.help.lmx#L64)


<a id="family-f64-2"></a>
### Формат binary64

**Аргументы:** `arg1`, `arg2` — Сравниваемые числа; `isSignalingNaN` получает только `arg1`. В `M`-формах оба операнда передаются адресами.

- [`number\float\f64_eq`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L4180)
- [`number\float\f64_eq_signaling`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L4193)
- [`number\float\f64_isSignalingNaN`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L4206)
- [`number\float\f64_le`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L4218)
- [`number\float\f64_le_quiet`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L4231)
- [`number\float\f64_lt`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L4244)
- [`number\float\f64_lt_quiet`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L4257)


<a id="purpose-arithmetic"></a>
## Арифметика

Режим округления и флаги исключений SoftFloat относятся к программной арифметике. После вычисления флаги показывают, например, неточный результат, переполнение или деление на ноль.


<a id="family-f80-3"></a>
### Расширенный 80-битный формат

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1`, `arg2` | Первый и второй операнды. В `M`-формах передаются адреса их представлений. |
| `arg3` | В обычном `mulAdd` `arg3` — третье слагаемое. В `M_add/sub/mul/div/rem` `arg3` — результат; в `M_mulAdd` третье значение — `arg3`, результат — `arg4`. |

- [`number\float\extF80M_add`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L2007)
- [`number\float\extF80M_div`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L2021)
- [`number\float\extF80M_mul`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L2125)
- [`number\float\extF80M_rem`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L2139)
- [`number\float\extF80M_sub`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L2181)
- [`number\float\extF80_add`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L2352)
- [`number\float\extF80_div`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L2365)
- [`number\float\extF80_mul`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L2468)
- [`number\float\extF80_rem`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L2481)
- [`number\float\extF80_sub`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L2520)


<a id="family-f128-3"></a>
### Формат binary128

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1`, `arg2` | Первый и второй операнды. В `M`-формах передаются адреса их представлений. |
| `arg3`, `arg4` | В обычном `mulAdd` `arg3` — третье слагаемое. В `M_add/sub/mul/div/rem` `arg3` — результат; в `M_mulAdd` третье значение — `arg3`, результат — `arg4`. |

- [`number\float\f128M_add`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L2689)
- [`number\float\f128M_div`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L2703)
- [`number\float\f128M_mul`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L2807)
- [`number\float\f128M_mulAdd`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L2821)
- [`number\float\f128M_rem`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L2836)
- [`number\float\f128M_sub`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L2878)
- [`number\float\f128_add`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L3049)
- [`number\float\f128_div`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L3062)
- [`number\float\f128_mul`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L3165)
- [`number\float\f128_mulAdd`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L3178)
- [`number\float\f128_rem`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L3192)
- [`number\float\f128_sub`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L3231)


<a id="family-f16-3"></a>
### 16-битные представления

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1`, `arg2` | Первый и второй операнды. В `M`-формах передаются адреса их представлений. |
| `arg3` | В обычном `mulAdd` `arg3` — третье слагаемое. В `M_add/sub/mul/div/rem` `arg3` — результат; в `M_mulAdd` третье значение — `arg3`, результат — `arg4`. |

- [`number\float\f16_add`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L3400)
- [`number\float\f16_div`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L3413)
- [`number\float\f16_mul`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L3516)
- [`number\float\f16_mulAdd`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L3529)
- [`number\float\f16_rem`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L3543)
- [`number\float\f16_sub`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L3582)


<a id="family-f32-3"></a>
### Формат binary32

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1`, `arg2` | Первый и второй операнды. В `M`-формах передаются адреса их представлений. |
| `arg3` | В обычном `mulAdd` `arg3` — третье слагаемое. В `M_add/sub/mul/div/rem` `arg3` — результат; в `M_mulAdd` третье значение — `arg3`, результат — `arg4`. |

- [`number\float\f32_add`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L3777)
- [`number\float\f32_div`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L3790)
- [`number\float\f32_mul`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L3893)
- [`number\float\f32_mulAdd`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L3906)
- [`number\float\f32_rem`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L3920)
- [`number\float\f32_sub`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L3959)


<a id="family-f64-3"></a>
### Формат binary64

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1`, `arg2` | Первый и второй операнды. В `M`-формах передаются адреса их представлений. |
| `arg3` | В обычном `mulAdd` `arg3` — третье слагаемое. В `M_add/sub/mul/div/rem` `arg3` — результат; в `M_mulAdd` третье значение — `arg3`, результат — `arg4`. |

- [`number\float\f64_add`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L4154)
- [`number\float\f64_div`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L4167)
- [`number\float\f64_mul`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L4270)
- [`number\float\f64_mulAdd`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L4283)
- [`number\float\f64_rem`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L4297)
- [`number\float\f64_sub`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L4336)


<a id="purpose-transcendental"></a>
## Степени, корни и специальные функции

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1` | Число, из которого вычисляется квадратный корень. |
| `arg2` | Выходное представление в `extF80M_sqrt` и `f128M_sqrt`; остальные формы возвращают число значением. |

- [`number\float\extF80M_sqrt`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L2168)
- [`number\float\extF80_sqrt`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L2508)
- [`number\float\f128M_sqrt`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L2865)
- [`number\float\f128_sqrt`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L3219)
- [`number\float\f16_sqrt`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L3570)
- [`number\float\f32_sqrt`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L3947)
- [`number\float\f64_sqrt`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L4324)

<a id="purpose-context"></a>
## Контексты, память и диагностика

**Аргументы:** `arg1` — Битовая маска флагов IEEE 754, добавляемая к текущему состоянию SoftFloat.

- [`number\float\softfloat_raiseFlags`](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3#L4703)

[Все группы операторов](../operators.ru.md)
