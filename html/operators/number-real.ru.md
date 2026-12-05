# Вещественная арифметика

Вещественная арифметика — библиотеки libbf и LibTomFloat.

[Все группы операторов](../operators.ru.md)

Группа: `number\real`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| libbf | [Справка](../../docs/core_catalog/bindings/numeric_extra_libbf.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3) | [Каталог](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx) |
| LibTomFloat | [Справка](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.lm3) | [Каталог](../../docs/core_catalog/catalog/numeric_extra_libtomfloat.lmx) |

## Содержание

- [Числовые константы](#purpose-constants)
- [Преобразование и форматирование](#purpose-conversion)
- [Сравнение и классификация чисел](#purpose-comparison)
- [Арифметика](#purpose-arithmetic)
- [Битовые операции и сдвиги](#purpose-bits)
- [Округление и точность](#purpose-rounding)
- [Тригонометрические функции](#purpose-trigonometry)
- [Степени, корни и специальные функции](#purpose-transcendental)
- [Контексты, память и диагностика](#purpose-context)

<a id="purpose-constants"></a>
## Числовые константы

- [`number\real\bf_const_log2`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L70)
- [`number\real\bf_const_pi`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L71)
- [`number\real\mpf_const_0`](../../docs/core_catalog/catalog/numeric_extra_libtomfloat.lmx#L53)
- [`number\real\mpf_const_1pi`](../../docs/core_catalog/catalog/numeric_extra_libtomfloat.lmx#L54)
- [`number\real\mpf_const_1r2`](../../docs/core_catalog/catalog/numeric_extra_libtomfloat.lmx#L55)
- [`number\real\mpf_const_2pi`](../../docs/core_catalog/catalog/numeric_extra_libtomfloat.lmx#L56)
- [`number\real\mpf_const_2rpi`](../../docs/core_catalog/catalog/numeric_extra_libtomfloat.lmx#L57)
- [`number\real\mpf_const_d`](../../docs/core_catalog/catalog/numeric_extra_libtomfloat.lmx#L58)
- [`number\real\mpf_const_e`](../../docs/core_catalog/catalog/numeric_extra_libtomfloat.lmx#L59)
- [`number\real\mpf_const_l10e`](../../docs/core_catalog/catalog/numeric_extra_libtomfloat.lmx#L60)
- [`number\real\mpf_const_l2e`](../../docs/core_catalog/catalog/numeric_extra_libtomfloat.lmx#L61)
- [`number\real\mpf_const_le2`](../../docs/core_catalog/catalog/numeric_extra_libtomfloat.lmx#L62)
- [`number\real\mpf_const_ln_d`](../../docs/core_catalog/catalog/numeric_extra_libtomfloat.lmx#L63)
- [`number\real\mpf_const_pi`](../../docs/core_catalog/catalog/numeric_extra_libtomfloat.lmx#L64)
- [`number\real\mpf_const_pi2`](../../docs/core_catalog/catalog/numeric_extra_libtomfloat.lmx#L65)
- [`number\real\mpf_const_pi4`](../../docs/core_catalog/catalog/numeric_extra_libtomfloat.lmx#L66)
- [`number\real\mpf_const_r2`](../../docs/core_catalog/catalog/numeric_extra_libtomfloat.lmx#L67)
- [`number\real\mpf_const_sqrt_d`](../../docs/core_catalog/catalog/numeric_extra_libtomfloat.lmx#L68)

<a id="purpose-conversion"></a>
## Преобразование и форматирование

- [`number\real\bf_atof`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L60)
- [`number\real\bf_atof2`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L61)
- [`number\real\bf_ftoa`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L80)
- [`number\real\bf_get_exp_bits`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L81)
- [`number\real\bf_get_exp_min`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L82)
- [`number\real\bf_get_fft_size`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L83)
- [`number\real\bf_get_float64`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L84)
- [`number\real\bf_get_int32`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L85)
- [`number\real\bf_get_int64`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L86)
- [`number\real\bf_get_uint64`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L87)
- [`number\real\bf_print_str`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L111)
- [`number\real\bf_set`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L119)
- [`number\real\bf_set_exp_bits`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L120)
- [`number\real\bf_set_float64`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L121)
- [`number\real\bf_set_inf`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L122)
- [`number\real\bf_set_nan`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L123)
- [`number\real\bf_set_si`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L124)
- [`number\real\bf_set_ui`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L125)
- [`number\real\bf_set_zero`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L126)
- [`number\real\bfdec_atof`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L134)
- [`number\real\bfdec_from_f`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L144)
- [`number\real\bfdec_ftoa`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L145)
- [`number\real\bfdec_get_int32`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L146)
- [`number\real\bfdec_print_str`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L158)
- [`number\real\bfdec_set`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L163)
- [`number\real\bfdec_set_inf`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L164)
- [`number\real\bfdec_set_nan`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L165)
- [`number\real\bfdec_set_si`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L166)
- [`number\real\bfdec_set_ui`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L167)
- [`number\real\bfdec_set_zero`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L168)
- [`number\real\bfdec_to_f`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L171)
- [`number\real\dbuf_error`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L179)
- [`number\real\dbuf_free`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L180)
- [`number\real\dbuf_init`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L181)
- [`number\real\dbuf_init2`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L182)
- [`number\real\dbuf_printf`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L183)
- [`number\real\dbuf_put`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L184)
- [`number\real\dbuf_put_u16`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L185)
- [`number\real\dbuf_put_u32`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L186)
- [`number\real\dbuf_putc`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L187)
- [`number\real\dbuf_putstr`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L188)
- [`number\real\dbuf_realloc`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L189)
- [`number\real\dbuf_write`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L190)
- [`number\real\get_u16`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L191)
- [`number\real\get_u32`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L192)
- [`number\real\mp_print_str`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L200)
- [`number\real\mpf_from_string`](../../docs/core_catalog/catalog/numeric_extra_libtomfloat.lmx#L76)
- [`number\real\mpf_to_string`](../../docs/core_catalog/catalog/numeric_extra_libtomfloat.lmx#L98)
- [`number\real\pstrcat`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L204)
- [`number\real\pstrcpy`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L205)
- [`number\real\put_u16`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L206)
- [`number\real\put_u32`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L207)
- [`number\real\strstart`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L209)
- [`number\real\unicode_from_utf8`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L211)
- [`number\real\unicode_to_utf8`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L212)

<a id="purpose-comparison"></a>
## Сравнение и классификация чисел

- [`number\real\bf_cmp`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L64)
- [`number\real\bf_cmp_eq`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L65)
- [`number\real\bf_cmp_full`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L66)
- [`number\real\bf_cmp_le`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L67)
- [`number\real\bf_cmp_lt`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L68)
- [`number\real\bf_cmpu`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L69)
- [`number\real\bf_is_finite`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L89)
- [`number\real\bf_is_nan`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L90)
- [`number\real\bf_is_zero`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L91)
- [`number\real\bf_isqrt`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L92)
- [`number\real\bf_max`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L98)
- [`number\real\bf_min`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L100)
- [`number\real\bfdec_cmp`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L135)
- [`number\real\bfdec_cmp_eq`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L136)
- [`number\real\bfdec_cmp_full`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L137)
- [`number\real\bfdec_cmp_le`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L138)
- [`number\real\bfdec_cmp_lt`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L139)
- [`number\real\bfdec_cmpu`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L140)
- [`number\real\bfdec_is_finite`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L148)
- [`number\real\bfdec_is_nan`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L149)
- [`number\real\bfdec_is_zero`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L150)
- [`number\real\clamp_int`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L172)
- [`number\real\max_int`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L195)
- [`number\real\min_int`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L196)
- [`number\real\mpf_cmp`](../../docs/core_catalog/catalog/numeric_extra_libtomfloat.lmx#L51)
- [`number\real\mpf_cmp_d`](../../docs/core_catalog/catalog/numeric_extra_libtomfloat.lmx#L52)

<a id="example-capi_da0b7b16007e4fd2"></a>
### Пример: `number\real\bf_cmp`

Сравнение конечных значений LibBF 2 и 3.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_numeric_extra_libbf\capi_da0b7b16007e4fd2(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `arg_a` | Живой `bf_t`, установленный ровно в 2 через `bf_set_ui` после `bf_init`. |
| `arg_b` | Живой `bf_t` в том же корректном контексте выделения памяти, установленный ровно в 3. |

Условия примера:

- Пример проверяет обе инициализации и установки значений. Значения не содержат NaN и бесконечности.
- Сравнение заимствует оба значения. Вызовите `bf_delete` для каждого до завершения владеющего ими контекста.

В проверке примера ожидается: `-1`.

[Пример и проверка результата](../../docs/core_catalog/bindings/numeric_extra_libbf.help.lmx)

<a id="example-capi_48095c3c0ba9665c"></a>
### Пример: `number\real\mpf_cmp`

Сравнение нормализованных конечных mp_float 1 и 2 с одинаковой точностью.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_numeric_extra_libtomfloat\capi_48095c3c0ba9665c(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `arg_a` | Инициализированный нормализованный `mp_float`, представляющий ровно 1. |
| `arg_b` | Инициализированный нормализованный `mp_float`, представляющий ровно 2 с той же точностью. |

Условия примера:

- Используйте ABI LibTomMath, соответствующий этой сборке LibTomFloat. Подготовьте оба значения успешными вызовами функций установки библиотеки.
- После сравнения пример очищает оба значения `mp_float`; сравнение не передаёт владение.

В проверке примера ожидается: `-1`.

[Пример и проверка результата](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.help.lmx)

<a id="purpose-arithmetic"></a>
## Арифметика

- [`number\real\bf_add`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L55)
- [`number\real\bf_add_si`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L56)
- [`number\real\bf_div`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L76)
- [`number\real\bf_divrem`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L77)
- [`number\real\bf_mul`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L102)
- [`number\real\bf_mul_2exp`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L103)
- [`number\real\bf_mul_log2_radix`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L104)
- [`number\real\bf_mul_pow_radix`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L105)
- [`number\real\bf_mul_si`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L106)
- [`number\real\bf_mul_ui`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L107)
- [`number\real\bf_neg`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L108)
- [`number\real\bf_rem`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L114)
- [`number\real\bf_remquo`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L115)
- [`number\real\bf_sub`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L130)
- [`number\real\bfdec_add`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L132)
- [`number\real\bfdec_add_si`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L133)
- [`number\real\bfdec_div`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L142)
- [`number\real\bfdec_divrem`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L143)
- [`number\real\bfdec_mul`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L153)
- [`number\real\bfdec_mul_si`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L154)
- [`number\real\bfdec_neg`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L155)
- [`number\real\bfdec_rem`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L159)
- [`number\real\bfdec_sub`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L170)
- [`number\real\mp_add`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L197)
- [`number\real\mp_add_ui`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L198)
- [`number\real\mp_mul`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L199)
- [`number\real\mp_recip`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L201)
- [`number\real\mpf_abs`](../../docs/core_catalog/catalog/numeric_extra_libtomfloat.lmx#L43)
- [`number\real\mpf_add`](../../docs/core_catalog/catalog/numeric_extra_libtomfloat.lmx#L45)
- [`number\real\mpf_add_d`](../../docs/core_catalog/catalog/numeric_extra_libtomfloat.lmx#L46)
- [`number\real\mpf_div`](../../docs/core_catalog/catalog/numeric_extra_libtomfloat.lmx#L71)
- [`number\real\mpf_div_2`](../../docs/core_catalog/catalog/numeric_extra_libtomfloat.lmx#L72)
- [`number\real\mpf_div_d`](../../docs/core_catalog/catalog/numeric_extra_libtomfloat.lmx#L73)
- [`number\real\mpf_inv`](../../docs/core_catalog/catalog/numeric_extra_libtomfloat.lmx#L80)
- [`number\real\mpf_mul`](../../docs/core_catalog/catalog/numeric_extra_libtomfloat.lmx#L85)
- [`number\real\mpf_mul_2`](../../docs/core_catalog/catalog/numeric_extra_libtomfloat.lmx#L86)
- [`number\real\mpf_mul_d`](../../docs/core_catalog/catalog/numeric_extra_libtomfloat.lmx#L87)
- [`number\real\mpf_neg`](../../docs/core_catalog/catalog/numeric_extra_libtomfloat.lmx#L88)
- [`number\real\mpf_sqr`](../../docs/core_catalog/catalog/numeric_extra_libtomfloat.lmx#L93)
- [`number\real\mpf_sub`](../../docs/core_catalog/catalog/numeric_extra_libtomfloat.lmx#L95)
- [`number\real\mpf_sub_d`](../../docs/core_catalog/catalog/numeric_extra_libtomfloat.lmx#L96)

<a id="purpose-bits"></a>
## Битовые операции и сдвиги

- [`number\real\bf_logic_xor`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L96)
- [`number\real\clz32`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L173)
- [`number\real\clz64`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L174)
- [`number\real\ctz32`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L177)
- [`number\real\ctz64`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L178)

<a id="purpose-rounding"></a>
## Округление и точность

- [`number\real\bf_can_round`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L62)
- [`number\real\bf_normalize_and_round`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L109)
- [`number\real\bf_rint`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L117)
- [`number\real\bf_round`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L118)
- [`number\real\bfdec_normalize_and_round`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L156)
- [`number\real\bfdec_rint`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L161)
- [`number\real\bfdec_round`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L162)
- [`number\real\mpf_normalize`](../../docs/core_catalog/catalog/numeric_extra_libtomfloat.lmx#L89)
- [`number\real\mpf_normalize_to`](../../docs/core_catalog/catalog/numeric_extra_libtomfloat.lmx#L90)

<a id="purpose-trigonometry"></a>
## Тригонометрические функции

- [`number\real\bf_acos`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L54)
- [`number\real\bf_asin`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L57)
- [`number\real\bf_atan`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L58)
- [`number\real\bf_atan2`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L59)
- [`number\real\bf_cos`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L74)
- [`number\real\bf_sin`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L127)
- [`number\real\bf_tan`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L131)
- [`number\real\mpf_acos`](../../docs/core_catalog/catalog/numeric_extra_libtomfloat.lmx#L44)
- [`number\real\mpf_asin`](../../docs/core_catalog/catalog/numeric_extra_libtomfloat.lmx#L47)
- [`number\real\mpf_atan`](../../docs/core_catalog/catalog/numeric_extra_libtomfloat.lmx#L48)
- [`number\real\mpf_cos`](../../docs/core_catalog/catalog/numeric_extra_libtomfloat.lmx#L70)
- [`number\real\mpf_sin`](../../docs/core_catalog/catalog/numeric_extra_libtomfloat.lmx#L92)
- [`number\real\mpf_tan`](../../docs/core_catalog/catalog/numeric_extra_libtomfloat.lmx#L97)

<a id="purpose-transcendental"></a>
## Степени, корни и специальные функции

- [`number\real\bf_exp`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L78)
- [`number\real\bf_log`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L93)
- [`number\real\bf_logic_and`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L94)
- [`number\real\bf_logic_or`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L95)
- [`number\real\bf_pow`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L110)
- [`number\real\bf_sqrt`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L128)
- [`number\real\bf_sqrtrem`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L129)
- [`number\real\bfdec_pow_ui`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L157)
- [`number\real\bfdec_sqrt`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L169)
- [`number\real\mp_sqrtrem`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L202)
- [`number\real\mpf_exp`](../../docs/core_catalog/catalog/numeric_extra_libtomfloat.lmx#L75)
- [`number\real\mpf_invsqrt`](../../docs/core_catalog/catalog/numeric_extra_libtomfloat.lmx#L81)
- [`number\real\mpf_ln`](../../docs/core_catalog/catalog/numeric_extra_libtomfloat.lmx#L84)
- [`number\real\mpf_pow`](../../docs/core_catalog/catalog/numeric_extra_libtomfloat.lmx#L91)
- [`number\real\mpf_sqrt`](../../docs/core_catalog/catalog/numeric_extra_libtomfloat.lmx#L94)

<a id="purpose-context"></a>
## Контексты, память и диагностика

- [`number\real\bf_clear_cache`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L63)
- [`number\real\bf_context_end`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L72)
- [`number\real\bf_context_init`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L73)
- [`number\real\bf_delete`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L75)
- [`number\real\bf_free`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L79)
- [`number\real\bf_init`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L88)
- [`number\real\bf_malloc`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L97)
- [`number\real\bf_memcpy`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L99)
- [`number\real\bf_move`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L101)
- [`number\real\bf_realloc`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L112)
- [`number\real\bf_resize`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L116)
- [`number\real\bfdec_delete`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L141)
- [`number\real\bfdec_init`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L147)
- [`number\real\bfdec_memcpy`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L151)
- [`number\real\bfdec_move`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L152)
- [`number\real\bfdec_resize`](../../docs/core_catalog/catalog/numeric_extra_libbf.lmx#L160)
- [`number\real\mpf_clear`](../../docs/core_catalog/catalog/numeric_extra_libtomfloat.lmx#L49)
- [`number\real\mpf_clear_multi`](../../docs/core_catalog/catalog/numeric_extra_libtomfloat.lmx#L50)
- [`number\real\mpf_copy`](../../docs/core_catalog/catalog/numeric_extra_libtomfloat.lmx#L69)
- [`number\real\mpf_exch`](../../docs/core_catalog/catalog/numeric_extra_libtomfloat.lmx#L74)
- [`number\real\mpf_init`](../../docs/core_catalog/catalog/numeric_extra_libtomfloat.lmx#L77)
- [`number\real\mpf_init_copy`](../../docs/core_catalog/catalog/numeric_extra_libtomfloat.lmx#L78)
- [`number\real\mpf_init_multi`](../../docs/core_catalog/catalog/numeric_extra_libtomfloat.lmx#L79)
- [`number\real\mpf_iterations`](../../docs/core_catalog/catalog/numeric_extra_libtomfloat.lmx#L83)

[Все группы операторов](../operators.ru.md)
