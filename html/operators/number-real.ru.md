# Вещественная арифметика

Вещественная арифметика — библиотеки libbf и LibTomFloat.

[Все группы операторов](../operators.ru.md)

Группа: `number\real`.

Числа с управляемой точностью требуют подготовленного хранилища и параметров вычисления. Выберите точность и округление, создайте операнды, выполните операции и освободите их через соответствующее семейство методов.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libbf | [Справка](../../docs/core_catalog/bindings/numeric_extra_libbf.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3) | Двоичная арифметика с плавающей точкой произвольной точности. |
| LibTomFloat | [Справка](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.lm3) | Арифметика с плавающей точкой произвольной точности на целочисленных мантиссах LibTomMath. |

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

Математические константы вычисляются с заданной точностью и округлением, чтобы их представление соответствовало последующим операциям.

- `number\real\bf_const_log2`
- `number\real\bf_const_pi`
- `number\real\mpf_const_0`
- `number\real\mpf_const_1pi`
- `number\real\mpf_const_1r2`
- `number\real\mpf_const_2pi`
- `number\real\mpf_const_2rpi`
- `number\real\mpf_const_d`
- `number\real\mpf_const_e`
- `number\real\mpf_const_l10e`
- `number\real\mpf_const_l2e`
- `number\real\mpf_const_le2`
- `number\real\mpf_const_ln_d`
- `number\real\mpf_const_pi`
- `number\real\mpf_const_pi2`
- `number\real\mpf_const_pi4`
- `number\real\mpf_const_r2`
- `number\real\mpf_const_sqrt_d`

<a id="purpose-conversion"></a>
## Преобразование и форматирование


<a id="family-binary"></a>
### Двоичные значения

- `number\real\bf_atof`
- `number\real\bf_atof2`
- `number\real\bf_ftoa`
- `number\real\bf_get_exp_bits`
- `number\real\bf_get_exp_min`
- `number\real\bf_get_fft_size`
- `number\real\bf_get_float64`
- `number\real\bf_get_int32`
- `number\real\bf_get_int64`
- `number\real\bf_get_uint64`
- `number\real\bf_print_str`
- `number\real\bf_set`
- `number\real\bf_set_exp_bits`
- `number\real\bf_set_float64`
- `number\real\bf_set_inf`
- `number\real\bf_set_nan`
- `number\real\bf_set_si`
- `number\real\bf_set_ui`
- `number\real\bf_set_zero`
- `number\real\dbuf_error`
- `number\real\dbuf_free`
- `number\real\dbuf_init`
- `number\real\dbuf_init2`
- `number\real\dbuf_printf`
- `number\real\dbuf_put`
- `number\real\dbuf_put_u16`
- `number\real\dbuf_put_u32`
- `number\real\dbuf_putc`
- `number\real\dbuf_putstr`
- `number\real\dbuf_realloc`
- `number\real\dbuf_write`
- `number\real\get_u16`
- `number\real\get_u32`
- `number\real\mp_print_str`
- `number\real\mpf_from_string`
- `number\real\mpf_to_string`
- `number\real\pstrcat`
- `number\real\pstrcpy`
- `number\real\put_u16`
- `number\real\put_u32`
- `number\real\strstart`
- `number\real\unicode_from_utf8`
- `number\real\unicode_to_utf8`


<a id="family-decimal"></a>
### Десятичные значения

- `number\real\bfdec_atof`
- `number\real\bfdec_from_f`
- `number\real\bfdec_ftoa`
- `number\real\bfdec_get_int32`
- `number\real\bfdec_print_str`
- `number\real\bfdec_set`
- `number\real\bfdec_set_inf`
- `number\real\bfdec_set_nan`
- `number\real\bfdec_set_si`
- `number\real\bfdec_set_ui`
- `number\real\bfdec_set_zero`
- `number\real\bfdec_to_f`


<a id="purpose-comparison"></a>
## Сравнение и классификация чисел

- `number\real\bf_cmp`
- `number\real\bf_cmp_eq`
- `number\real\bf_cmp_full`
- `number\real\bf_cmp_le`
- `number\real\bf_cmp_lt`
- `number\real\bf_cmpu`
- `number\real\bf_is_finite`
- `number\real\bf_is_nan`
- `number\real\bf_is_zero`
- `number\real\bf_isqrt`
- `number\real\bf_max`
- `number\real\bf_min`
- `number\real\bfdec_cmp`
- `number\real\bfdec_cmp_eq`
- `number\real\bfdec_cmp_full`
- `number\real\bfdec_cmp_le`
- `number\real\bfdec_cmp_lt`
- `number\real\bfdec_cmpu`
- `number\real\bfdec_is_finite`
- `number\real\bfdec_is_nan`
- `number\real\bfdec_is_zero`
- `number\real\clamp_int`
- `number\real\max_int`
- `number\real\min_int`
- `number\real\mpf_cmp`
- `number\real\mpf_cmp_d`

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

[Пример на LMX](../../docs/core_catalog/bindings/numeric_extra_libbf.help.lmx#L48) · [Тест на LMX](../../docs/core_catalog/bindings/numeric_extra_libbf.help.lmx#L65)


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

[Пример на LMX](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.help.lmx#L48) · [Тест на LMX](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.help.lmx#L65)


<a id="purpose-arithmetic"></a>
## Арифметика


<a id="family-binary-2"></a>
### Двоичные значения

- `number\real\bf_add`
- `number\real\bf_add_si`
- `number\real\bf_div`
- `number\real\bf_divrem`
- `number\real\bf_mul`
- `number\real\bf_mul_2exp`
- `number\real\bf_mul_log2_radix`
- `number\real\bf_mul_pow_radix`
- `number\real\bf_mul_si`
- `number\real\bf_mul_ui`
- `number\real\bf_neg`
- `number\real\bf_rem`
- `number\real\bf_remquo`
- `number\real\bf_sub`
- `number\real\mp_add`
- `number\real\mp_add_ui`
- `number\real\mp_mul`
- `number\real\mp_recip`
- `number\real\mpf_abs`
- `number\real\mpf_add`
- `number\real\mpf_add_d`
- `number\real\mpf_div`
- `number\real\mpf_div_2`
- `number\real\mpf_div_d`
- `number\real\mpf_inv`
- `number\real\mpf_mul`
- `number\real\mpf_mul_2`
- `number\real\mpf_mul_d`
- `number\real\mpf_neg`
- `number\real\mpf_sqr`
- `number\real\mpf_sub`
- `number\real\mpf_sub_d`


<a id="family-decimal-2"></a>
### Десятичные значения

- `number\real\bfdec_add`
- `number\real\bfdec_add_si`
- `number\real\bfdec_div`
- `number\real\bfdec_divrem`
- `number\real\bfdec_mul`
- `number\real\bfdec_mul_si`
- `number\real\bfdec_neg`
- `number\real\bfdec_rem`
- `number\real\bfdec_sub`


<a id="purpose-bits"></a>
## Битовые операции и сдвиги

- `number\real\bf_logic_or`
- `number\real\bf_logic_and`
- `number\real\bf_logic_xor`
- `number\real\clz32`
- `number\real\clz64`
- `number\real\ctz32`
- `number\real\ctz64`

<a id="purpose-rounding"></a>
## Округление и точность

- `number\real\bf_can_round`
- `number\real\bf_normalize_and_round`
- `number\real\bf_rint`
- `number\real\bf_round`
- `number\real\bfdec_normalize_and_round`
- `number\real\bfdec_rint`
- `number\real\bfdec_round`
- `number\real\mpf_normalize`
- `number\real\mpf_normalize_to`

<a id="purpose-trigonometry"></a>
## Тригонометрические функции

- `number\real\bf_acos`
- `number\real\bf_asin`
- `number\real\bf_atan`
- `number\real\bf_atan2`
- `number\real\bf_cos`
- `number\real\bf_sin`
- `number\real\bf_tan`
- `number\real\mpf_acos`
- `number\real\mpf_asin`
- `number\real\mpf_atan`
- `number\real\mpf_cos`
- `number\real\mpf_sin`
- `number\real\mpf_tan`

<a id="purpose-transcendental"></a>
## Степени, корни и специальные функции

- `number\real\bf_exp`
- `number\real\bf_log`
- `number\real\bf_pow`
- `number\real\bf_sqrt`
- `number\real\bf_sqrtrem`
- `number\real\bfdec_pow_ui`
- `number\real\bfdec_sqrt`
- `number\real\mp_sqrtrem`
- `number\real\mpf_exp`
- `number\real\mpf_invsqrt`
- `number\real\mpf_ln`
- `number\real\mpf_pow`
- `number\real\mpf_sqrt`

<a id="purpose-context"></a>
## Контексты, память и диагностика

- `number\real\bf_clear_cache`
- `number\real\bf_context_end`
- `number\real\bf_context_init`
- `number\real\bf_delete`
- `number\real\bf_free`
- `number\real\bf_init`
- `number\real\bf_malloc`
- `number\real\bf_memcpy`
- `number\real\bf_move`
- `number\real\bf_realloc`
- `number\real\bf_resize`
- `number\real\bfdec_delete`
- `number\real\bfdec_init`
- `number\real\bfdec_memcpy`
- `number\real\bfdec_move`
- `number\real\bfdec_resize`
- `number\real\mpf_clear`
- `number\real\mpf_clear_multi`
- `number\real\mpf_copy`
- `number\real\mpf_exch`
- `number\real\mpf_init`
- `number\real\mpf_init_copy`
- `number\real\mpf_init_multi`
- `number\real\mpf_iterations`

[Все группы операторов](../operators.ru.md)
