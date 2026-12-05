# Числа с плавающей точкой

Числа с плавающей точкой — библиотеки Berkeley SoftFloat и FP16.

[Все группы операторов](../operators.ru.md)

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

- `number\float\extF80M_roundToInt`
- `number\float\extF80M_to_f128M`
- `number\float\extF80M_to_f16`
- `number\float\extF80M_to_f32`
- `number\float\extF80M_to_f64`
- `number\float\extF80M_to_i32`
- `number\float\extF80M_to_i32_r_minMag`
- `number\float\extF80M_to_i64`
- `number\float\extF80M_to_i64_r_minMag`
- `number\float\extF80M_to_ui32`
- `number\float\extF80M_to_ui32_r_minMag`
- `number\float\extF80M_to_ui64`
- `number\float\extF80M_to_ui64_r_minMag`
- `number\float\extF80_roundToInt`
- `number\float\extF80_to_f128`
- `number\float\extF80_to_f16`
- `number\float\extF80_to_f32`
- `number\float\extF80_to_f64`
- `number\float\extF80_to_i32`
- `number\float\extF80_to_i32_r_minMag`
- `number\float\extF80_to_i64`
- `number\float\extF80_to_i64_r_minMag`
- `number\float\extF80_to_ui32`
- `number\float\extF80_to_ui32_r_minMag`
- `number\float\extF80_to_ui64`
- `number\float\extF80_to_ui64_r_minMag`


<a id="family-f128"></a>
### Формат binary128

- `number\float\f128M_roundToInt`
- `number\float\f128M_to_extF80M`
- `number\float\f128M_to_f16`
- `number\float\f128M_to_f32`
- `number\float\f128M_to_f64`
- `number\float\f128M_to_i32`
- `number\float\f128M_to_i32_r_minMag`
- `number\float\f128M_to_i64`
- `number\float\f128M_to_i64_r_minMag`
- `number\float\f128M_to_ui32`
- `number\float\f128M_to_ui32_r_minMag`
- `number\float\f128M_to_ui64`
- `number\float\f128M_to_ui64_r_minMag`
- `number\float\f128_roundToInt`
- `number\float\f128_to_extF80`
- `number\float\f128_to_f16`
- `number\float\f128_to_f32`
- `number\float\f128_to_f64`
- `number\float\f128_to_i32`
- `number\float\f128_to_i32_r_minMag`
- `number\float\f128_to_i64`
- `number\float\f128_to_i64_r_minMag`
- `number\float\f128_to_ui32`
- `number\float\f128_to_ui32_r_minMag`
- `number\float\f128_to_ui64`
- `number\float\f128_to_ui64_r_minMag`


<a id="family-f16"></a>
### 16-битные представления

- `number\float\f16_roundToInt`
- `number\float\f16_to_extF80`
- `number\float\f16_to_extF80M`
- `number\float\f16_to_f128`
- `number\float\f16_to_f128M`
- `number\float\f16_to_f32`
- `number\float\f16_to_f64`
- `number\float\f16_to_i32`
- `number\float\f16_to_i32_r_minMag`
- `number\float\f16_to_i64`
- `number\float\f16_to_i64_r_minMag`
- `number\float\f16_to_ui32`
- `number\float\f16_to_ui32_r_minMag`
- `number\float\f16_to_ui64`
- `number\float\f16_to_ui64_r_minMag`
- `number\float\fp16_alt_from_fp32_value`
- `number\float\fp16_alt_to_fp32_bits`
- `number\float\fp16_alt_to_fp32_value`
- `number\float\fp16_ieee_from_fp32_value`
- `number\float\fp16_ieee_to_fp32_bits`
- `number\float\fp16_ieee_to_fp32_value`
- `number\float\lmx_fp16_alt_from_float`
- `number\float\lmx_fp16_alt_to_float`
- `number\float\lmx_fp16_ieee_from_float`
- `number\float\lmx_fp16_ieee_to_float`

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

- `number\float\f32_roundToInt`
- `number\float\f32_to_extF80`
- `number\float\f32_to_extF80M`
- `number\float\f32_to_f128`
- `number\float\f32_to_f128M`
- `number\float\f32_to_f16`
- `number\float\f32_to_f64`
- `number\float\f32_to_i32`
- `number\float\f32_to_i32_r_minMag`
- `number\float\f32_to_i64`
- `number\float\f32_to_i64_r_minMag`
- `number\float\f32_to_ui32`
- `number\float\f32_to_ui32_r_minMag`
- `number\float\f32_to_ui64`
- `number\float\f32_to_ui64_r_minMag`


<a id="family-f64"></a>
### Формат binary64

- `number\float\f64_roundToInt`
- `number\float\f64_to_extF80`
- `number\float\f64_to_extF80M`
- `number\float\f64_to_f128`
- `number\float\f64_to_f128M`
- `number\float\f64_to_f16`
- `number\float\f64_to_f32`
- `number\float\f64_to_i32`
- `number\float\f64_to_i32_r_minMag`
- `number\float\f64_to_i64`
- `number\float\f64_to_i64_r_minMag`
- `number\float\f64_to_ui32`
- `number\float\f64_to_ui32_r_minMag`
- `number\float\f64_to_ui64`
- `number\float\f64_to_ui64_r_minMag`


<a id="family-integers"></a>
### Целые числа

- `number\float\i32_to_extF80`
- `number\float\i32_to_extF80M`
- `number\float\i32_to_f128`
- `number\float\i32_to_f128M`
- `number\float\i32_to_f16`
- `number\float\i32_to_f32`
- `number\float\i32_to_f64`
- `number\float\i64_to_extF80`
- `number\float\i64_to_extF80M`
- `number\float\i64_to_f128`
- `number\float\i64_to_f128M`
- `number\float\i64_to_f16`
- `number\float\i64_to_f32`
- `number\float\i64_to_f64`
- `number\float\ui32_to_extF80`
- `number\float\ui32_to_extF80M`
- `number\float\ui32_to_f128`
- `number\float\ui32_to_f128M`
- `number\float\ui32_to_f16`
- `number\float\ui32_to_f32`
- `number\float\ui32_to_f64`
- `number\float\ui64_to_extF80`
- `number\float\ui64_to_extF80M`
- `number\float\ui64_to_f128`
- `number\float\ui64_to_f128M`
- `number\float\ui64_to_f16`
- `number\float\ui64_to_f32`
- `number\float\ui64_to_f64`


<a id="purpose-comparison"></a>
## Сравнение и классификация чисел


<a id="family-f80-2"></a>
### Расширенный 80-битный формат

- `number\float\extF80M_eq`
- `number\float\extF80M_eq_signaling`
- `number\float\extF80M_isSignalingNaN`
- `number\float\extF80M_le`
- `number\float\extF80M_le_quiet`
- `number\float\extF80M_lt`
- `number\float\extF80M_lt_quiet`
- `number\float\extF80_eq`
- `number\float\extF80_eq_signaling`
- `number\float\extF80_isSignalingNaN`
- `number\float\extF80_le`
- `number\float\extF80_le_quiet`
- `number\float\extF80_lt`
- `number\float\extF80_lt_quiet`


<a id="family-f128-2"></a>
### Формат binary128

- `number\float\f128M_eq`
- `number\float\f128M_eq_signaling`
- `number\float\f128M_isSignalingNaN`
- `number\float\f128M_le`
- `number\float\f128M_le_quiet`
- `number\float\f128M_lt`
- `number\float\f128M_lt_quiet`
- `number\float\f128_eq`
- `number\float\f128_eq_signaling`
- `number\float\f128_isSignalingNaN`
- `number\float\f128_le`
- `number\float\f128_le_quiet`
- `number\float\f128_lt`
- `number\float\f128_lt_quiet`


<a id="family-f16-2"></a>
### 16-битные представления

- `number\float\f16_eq`
- `number\float\f16_eq_signaling`
- `number\float\f16_isSignalingNaN`
- `number\float\f16_le`
- `number\float\f16_le_quiet`
- `number\float\f16_lt`
- `number\float\f16_lt_quiet`


<a id="family-f32-2"></a>
### Формат binary32

- `number\float\f32_eq`
- `number\float\f32_eq_signaling`
- `number\float\f32_isSignalingNaN`
- `number\float\f32_le`
- `number\float\f32_le_quiet`
- `number\float\f32_lt`
- `number\float\f32_lt_quiet`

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

- `number\float\f64_eq`
- `number\float\f64_eq_signaling`
- `number\float\f64_isSignalingNaN`
- `number\float\f64_le`
- `number\float\f64_le_quiet`
- `number\float\f64_lt`
- `number\float\f64_lt_quiet`


<a id="purpose-arithmetic"></a>
## Арифметика

Режим округления и флаги исключений SoftFloat относятся к программной арифметике. После вычисления флаги показывают, например, неточный результат, переполнение или деление на ноль.


<a id="family-f80-3"></a>
### Расширенный 80-битный формат

- `number\float\extF80M_add`
- `number\float\extF80M_div`
- `number\float\extF80M_mul`
- `number\float\extF80M_rem`
- `number\float\extF80M_sub`
- `number\float\extF80_add`
- `number\float\extF80_div`
- `number\float\extF80_mul`
- `number\float\extF80_rem`
- `number\float\extF80_sub`


<a id="family-f128-3"></a>
### Формат binary128

- `number\float\f128M_add`
- `number\float\f128M_div`
- `number\float\f128M_mul`
- `number\float\f128M_mulAdd`
- `number\float\f128M_rem`
- `number\float\f128M_sub`
- `number\float\f128_add`
- `number\float\f128_div`
- `number\float\f128_mul`
- `number\float\f128_mulAdd`
- `number\float\f128_rem`
- `number\float\f128_sub`


<a id="family-f16-3"></a>
### 16-битные представления

- `number\float\f16_add`
- `number\float\f16_div`
- `number\float\f16_mul`
- `number\float\f16_mulAdd`
- `number\float\f16_rem`
- `number\float\f16_sub`


<a id="family-f32-3"></a>
### Формат binary32

- `number\float\f32_add`
- `number\float\f32_div`
- `number\float\f32_mul`
- `number\float\f32_mulAdd`
- `number\float\f32_rem`
- `number\float\f32_sub`


<a id="family-f64-3"></a>
### Формат binary64

- `number\float\f64_add`
- `number\float\f64_div`
- `number\float\f64_mul`
- `number\float\f64_mulAdd`
- `number\float\f64_rem`
- `number\float\f64_sub`


<a id="purpose-transcendental"></a>
## Степени, корни и специальные функции

- `number\float\extF80M_sqrt`
- `number\float\extF80_sqrt`
- `number\float\f128M_sqrt`
- `number\float\f128_sqrt`
- `number\float\f16_sqrt`
- `number\float\f32_sqrt`
- `number\float\f64_sqrt`

<a id="purpose-context"></a>
## Контексты, память и диагностика

- `number\float\softfloat_raiseFlags`

[Все группы операторов](../operators.ru.md)
