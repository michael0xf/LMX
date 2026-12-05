# Числа с плавающей точкой

Числа с плавающей точкой — библиотеки Berkeley SoftFloat и FP16.

[Все группы операторов](../operators.ru.md)

Группа: `number\float`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| FP16 | [Справка](../../docs/core_catalog/bindings/numeric_extra_fp16.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/numeric_extra_fp16.lm3) | [Каталог](../../docs/core_catalog/catalog/numeric_extra_fp16.lmx) |
| Berkeley SoftFloat | [Справка](../../docs/core_catalog/bindings/numeric_extra_softfloat.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3) | [Каталог](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx) |

## Содержание

- [Преобразование и форматирование](#purpose-conversion)
- [Сравнение и классификация чисел](#purpose-comparison)
- [Арифметика](#purpose-arithmetic)
- [Степени, корни и специальные функции](#purpose-transcendental)
- [Контексты, память и диагностика](#purpose-context)

<a id="purpose-conversion"></a>
## Преобразование и форматирование

- [`number\float\extF80M_roundToInt`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L59)
- [`number\float\extF80M_to_f128M`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L62)
- [`number\float\extF80M_to_f16`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L63)
- [`number\float\extF80M_to_f32`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L64)
- [`number\float\extF80M_to_f64`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L65)
- [`number\float\extF80M_to_i32`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L66)
- [`number\float\extF80M_to_i32_r_minMag`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L67)
- [`number\float\extF80M_to_i64`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L68)
- [`number\float\extF80M_to_i64_r_minMag`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L69)
- [`number\float\extF80M_to_ui32`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L70)
- [`number\float\extF80M_to_ui32_r_minMag`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L71)
- [`number\float\extF80M_to_ui64`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L72)
- [`number\float\extF80M_to_ui64_r_minMag`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L73)
- [`number\float\extF80_roundToInt`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L85)
- [`number\float\extF80_to_f128`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L88)
- [`number\float\extF80_to_f16`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L89)
- [`number\float\extF80_to_f32`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L90)
- [`number\float\extF80_to_f64`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L91)
- [`number\float\extF80_to_i32`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L92)
- [`number\float\extF80_to_i32_r_minMag`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L93)
- [`number\float\extF80_to_i64`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L94)
- [`number\float\extF80_to_i64_r_minMag`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L95)
- [`number\float\extF80_to_ui32`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L96)
- [`number\float\extF80_to_ui32_r_minMag`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L97)
- [`number\float\extF80_to_ui64`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L98)
- [`number\float\extF80_to_ui64_r_minMag`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L99)
- [`number\float\f128M_roundToInt`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L112)
- [`number\float\f128M_to_extF80M`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L115)
- [`number\float\f128M_to_f16`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L116)
- [`number\float\f128M_to_f32`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L117)
- [`number\float\f128M_to_f64`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L118)
- [`number\float\f128M_to_i32`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L119)
- [`number\float\f128M_to_i32_r_minMag`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L120)
- [`number\float\f128M_to_i64`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L121)
- [`number\float\f128M_to_i64_r_minMag`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L122)
- [`number\float\f128M_to_ui32`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L123)
- [`number\float\f128M_to_ui32_r_minMag`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L124)
- [`number\float\f128M_to_ui64`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L125)
- [`number\float\f128M_to_ui64_r_minMag`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L126)
- [`number\float\f128_roundToInt`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L139)
- [`number\float\f128_to_extF80`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L142)
- [`number\float\f128_to_f16`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L143)
- [`number\float\f128_to_f32`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L144)
- [`number\float\f128_to_f64`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L145)
- [`number\float\f128_to_i32`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L146)
- [`number\float\f128_to_i32_r_minMag`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L147)
- [`number\float\f128_to_i64`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L148)
- [`number\float\f128_to_i64_r_minMag`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L149)
- [`number\float\f128_to_ui32`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L150)
- [`number\float\f128_to_ui32_r_minMag`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L151)
- [`number\float\f128_to_ui64`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L152)
- [`number\float\f128_to_ui64_r_minMag`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L153)
- [`number\float\f16_roundToInt`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L166)
- [`number\float\f16_to_extF80`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L169)
- [`number\float\f16_to_extF80M`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L170)
- [`number\float\f16_to_f128`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L171)
- [`number\float\f16_to_f128M`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L172)
- [`number\float\f16_to_f32`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L173)
- [`number\float\f16_to_f64`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L174)
- [`number\float\f16_to_i32`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L175)
- [`number\float\f16_to_i32_r_minMag`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L176)
- [`number\float\f16_to_i64`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L177)
- [`number\float\f16_to_i64_r_minMag`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L178)
- [`number\float\f16_to_ui32`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L179)
- [`number\float\f16_to_ui32_r_minMag`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L180)
- [`number\float\f16_to_ui64`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L181)
- [`number\float\f16_to_ui64_r_minMag`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L182)
- [`number\float\f32_roundToInt`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L195)
- [`number\float\f32_to_extF80`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L198)
- [`number\float\f32_to_extF80M`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L199)
- [`number\float\f32_to_f128`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L200)
- [`number\float\f32_to_f128M`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L201)
- [`number\float\f32_to_f16`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L202)
- [`number\float\f32_to_f64`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L203)
- [`number\float\f32_to_i32`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L204)
- [`number\float\f32_to_i32_r_minMag`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L205)
- [`number\float\f32_to_i64`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L206)
- [`number\float\f32_to_i64_r_minMag`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L207)
- [`number\float\f32_to_ui32`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L208)
- [`number\float\f32_to_ui32_r_minMag`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L209)
- [`number\float\f32_to_ui64`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L210)
- [`number\float\f32_to_ui64_r_minMag`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L211)
- [`number\float\f64_roundToInt`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L224)
- [`number\float\f64_to_extF80`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L227)
- [`number\float\f64_to_extF80M`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L228)
- [`number\float\f64_to_f128`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L229)
- [`number\float\f64_to_f128M`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L230)
- [`number\float\f64_to_f16`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L231)
- [`number\float\f64_to_f32`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L232)
- [`number\float\f64_to_i32`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L233)
- [`number\float\f64_to_i32_r_minMag`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L234)
- [`number\float\f64_to_i64`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L235)
- [`number\float\f64_to_i64_r_minMag`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L236)
- [`number\float\f64_to_ui32`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L237)
- [`number\float\f64_to_ui32_r_minMag`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L238)
- [`number\float\f64_to_ui64`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L239)
- [`number\float\f64_to_ui64_r_minMag`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L240)
- [`number\float\fp16_alt_from_fp32_value`](../../docs/core_catalog/catalog/numeric_extra_fp16.lmx#L41)
- [`number\float\fp16_alt_to_fp32_bits`](../../docs/core_catalog/catalog/numeric_extra_fp16.lmx#L42)
- [`number\float\fp16_alt_to_fp32_value`](../../docs/core_catalog/catalog/numeric_extra_fp16.lmx#L43)
- [`number\float\fp16_ieee_from_fp32_value`](../../docs/core_catalog/catalog/numeric_extra_fp16.lmx#L44)
- [`number\float\fp16_ieee_to_fp32_bits`](../../docs/core_catalog/catalog/numeric_extra_fp16.lmx#L45)
- [`number\float\fp16_ieee_to_fp32_value`](../../docs/core_catalog/catalog/numeric_extra_fp16.lmx#L46)
- [`number\float\i32_to_extF80`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L241)
- [`number\float\i32_to_extF80M`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L242)
- [`number\float\i32_to_f128`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L243)
- [`number\float\i32_to_f128M`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L244)
- [`number\float\i32_to_f16`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L245)
- [`number\float\i32_to_f32`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L246)
- [`number\float\i32_to_f64`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L247)
- [`number\float\i64_to_extF80`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L248)
- [`number\float\i64_to_extF80M`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L249)
- [`number\float\i64_to_f128`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L250)
- [`number\float\i64_to_f128M`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L251)
- [`number\float\i64_to_f16`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L252)
- [`number\float\i64_to_f32`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L253)
- [`number\float\i64_to_f64`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L254)
- [`number\float\lmx_fp16_alt_from_float`](../../docs/core_catalog/catalog/numeric_extra_fp16.lmx#L47)
- [`number\float\lmx_fp16_alt_to_float`](../../docs/core_catalog/catalog/numeric_extra_fp16.lmx#L48)
- [`number\float\lmx_fp16_ieee_from_float`](../../docs/core_catalog/catalog/numeric_extra_fp16.lmx#L49)
- [`number\float\lmx_fp16_ieee_to_float`](../../docs/core_catalog/catalog/numeric_extra_fp16.lmx#L50)
- [`number\float\ui32_to_extF80`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L256)
- [`number\float\ui32_to_extF80M`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L257)
- [`number\float\ui32_to_f128`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L258)
- [`number\float\ui32_to_f128M`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L259)
- [`number\float\ui32_to_f16`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L260)
- [`number\float\ui32_to_f32`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L261)
- [`number\float\ui32_to_f64`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L262)
- [`number\float\ui64_to_extF80`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L263)
- [`number\float\ui64_to_extF80M`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L264)
- [`number\float\ui64_to_f128`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L265)
- [`number\float\ui64_to_f128M`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L266)
- [`number\float\ui64_to_f16`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L267)
- [`number\float\ui64_to_f32`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L268)
- [`number\float\ui64_to_f64`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L269)

<a id="example-capi_e39a35e284e54833"></a>
### Пример: `number\float\lmx_fp16_ieee_to_float`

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

[Пример и проверка результата](../../docs/core_catalog/bindings/numeric_extra_fp16.help.lmx)

<a id="purpose-comparison"></a>
## Сравнение и классификация чисел

- [`number\float\extF80M_eq`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L50)
- [`number\float\extF80M_eq_signaling`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L51)
- [`number\float\extF80M_isSignalingNaN`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L52)
- [`number\float\extF80M_le`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L53)
- [`number\float\extF80M_le_quiet`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L54)
- [`number\float\extF80M_lt`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L55)
- [`number\float\extF80M_lt_quiet`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L56)
- [`number\float\extF80_eq`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L76)
- [`number\float\extF80_eq_signaling`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L77)
- [`number\float\extF80_isSignalingNaN`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L78)
- [`number\float\extF80_le`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L79)
- [`number\float\extF80_le_quiet`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L80)
- [`number\float\extF80_lt`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L81)
- [`number\float\extF80_lt_quiet`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L82)
- [`number\float\f128M_eq`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L102)
- [`number\float\f128M_eq_signaling`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L103)
- [`number\float\f128M_isSignalingNaN`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L104)
- [`number\float\f128M_le`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L105)
- [`number\float\f128M_le_quiet`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L106)
- [`number\float\f128M_lt`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L107)
- [`number\float\f128M_lt_quiet`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L108)
- [`number\float\f128_eq`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L129)
- [`number\float\f128_eq_signaling`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L130)
- [`number\float\f128_isSignalingNaN`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L131)
- [`number\float\f128_le`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L132)
- [`number\float\f128_le_quiet`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L133)
- [`number\float\f128_lt`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L134)
- [`number\float\f128_lt_quiet`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L135)
- [`number\float\f16_eq`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L156)
- [`number\float\f16_eq_signaling`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L157)
- [`number\float\f16_isSignalingNaN`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L158)
- [`number\float\f16_le`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L159)
- [`number\float\f16_le_quiet`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L160)
- [`number\float\f16_lt`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L161)
- [`number\float\f16_lt_quiet`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L162)
- [`number\float\f32_eq`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L185)
- [`number\float\f32_eq_signaling`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L186)
- [`number\float\f32_isSignalingNaN`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L187)
- [`number\float\f32_le`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L188)
- [`number\float\f32_le_quiet`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L189)
- [`number\float\f32_lt`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L190)
- [`number\float\f32_lt_quiet`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L191)
- [`number\float\f64_eq`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L214)
- [`number\float\f64_eq_signaling`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L215)
- [`number\float\f64_isSignalingNaN`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L216)
- [`number\float\f64_le`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L217)
- [`number\float\f64_le_quiet`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L218)
- [`number\float\f64_lt`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L219)
- [`number\float\f64_lt_quiet`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L220)

<a id="example-capi_fd52152f1afd7d6e"></a>
### Пример: `number\float\f32_eq`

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

[Пример и проверка результата](../../docs/core_catalog/bindings/numeric_extra_softfloat.help.lmx)

<a id="purpose-arithmetic"></a>
## Арифметика

- [`number\float\extF80M_add`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L48)
- [`number\float\extF80M_div`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L49)
- [`number\float\extF80M_mul`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L57)
- [`number\float\extF80M_rem`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L58)
- [`number\float\extF80M_sub`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L61)
- [`number\float\extF80_add`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L74)
- [`number\float\extF80_div`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L75)
- [`number\float\extF80_mul`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L83)
- [`number\float\extF80_rem`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L84)
- [`number\float\extF80_sub`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L87)
- [`number\float\f128M_add`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L100)
- [`number\float\f128M_div`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L101)
- [`number\float\f128M_mul`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L109)
- [`number\float\f128M_mulAdd`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L110)
- [`number\float\f128M_rem`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L111)
- [`number\float\f128M_sub`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L114)
- [`number\float\f128_add`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L127)
- [`number\float\f128_div`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L128)
- [`number\float\f128_mul`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L136)
- [`number\float\f128_mulAdd`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L137)
- [`number\float\f128_rem`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L138)
- [`number\float\f128_sub`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L141)
- [`number\float\f16_add`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L154)
- [`number\float\f16_div`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L155)
- [`number\float\f16_mul`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L163)
- [`number\float\f16_mulAdd`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L164)
- [`number\float\f16_rem`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L165)
- [`number\float\f16_sub`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L168)
- [`number\float\f32_add`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L183)
- [`number\float\f32_div`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L184)
- [`number\float\f32_mul`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L192)
- [`number\float\f32_mulAdd`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L193)
- [`number\float\f32_rem`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L194)
- [`number\float\f32_sub`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L197)
- [`number\float\f64_add`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L212)
- [`number\float\f64_div`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L213)
- [`number\float\f64_mul`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L221)
- [`number\float\f64_mulAdd`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L222)
- [`number\float\f64_rem`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L223)
- [`number\float\f64_sub`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L226)

<a id="purpose-transcendental"></a>
## Степени, корни и специальные функции

- [`number\float\extF80M_sqrt`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L60)
- [`number\float\extF80_sqrt`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L86)
- [`number\float\f128M_sqrt`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L113)
- [`number\float\f128_sqrt`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L140)
- [`number\float\f16_sqrt`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L167)
- [`number\float\f32_sqrt`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L196)
- [`number\float\f64_sqrt`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L225)

<a id="purpose-context"></a>
## Контексты, память и диагностика

- [`number\float\softfloat_raiseFlags`](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx#L255)

[Все группы операторов](../operators.ru.md)
