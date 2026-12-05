# Вещественная арифметика

Вещественная арифметика — библиотеки libbf и LibTomFloat.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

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

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `T` | Число, в которое записывается выбранная константа. |
| `prec`, `flags` | Точность libbf в битах и режим округления/ограничения экспоненты. |

- [`number\real\bf_const_log2`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L1603)
- [`number\real\bf_const_pi`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L1617)
- [`number\real\mpf_const_0`](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.lm3#L636)
- [`number\real\mpf_const_1pi`](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.lm3#L648)
- [`number\real\mpf_const_1r2`](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.lm3#L660)
- [`number\real\mpf_const_2pi`](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.lm3#L672)
- [`number\real\mpf_const_2rpi`](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.lm3#L684)
- [`number\real\mpf_const_d`](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.lm3#L696)
- [`number\real\mpf_const_e`](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.lm3#L709)
- [`number\real\mpf_const_l10e`](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.lm3#L721)
- [`number\real\mpf_const_l2e`](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.lm3#L733)
- [`number\real\mpf_const_le2`](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.lm3#L745)
- [`number\real\mpf_const_ln_d`](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.lm3#L757)
- [`number\real\mpf_const_pi`](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.lm3#L770)
- [`number\real\mpf_const_pi2`](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.lm3#L782)
- [`number\real\mpf_const_pi4`](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.lm3#L794)
- [`number\real\mpf_const_r2`](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.lm3#L806)
- [`number\real\mpf_const_sqrt_d`](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.lm3#L818)

<a id="purpose-conversion"></a>
## Преобразование и форматирование


<a id="family-binary"></a>
### Двоичные значения

| Аргументы | Назначение и использование |
| --- | --- |
| `r`, `a` | В `bf_atof`/`bf_atof2` — число для результата разбора; в `bf_set(r, a)` — назначение и источник. В `bf_get_*`/`bf_ftoa` аргумент `a` — исходное число. |
| `str`, `pnext`, `pexponent`, `radix` | Текст числа, выходной адрес конца разбора, отдельно возвращаемый показатель степени и основание записи. В `print_str` строка `str` — подпись. |
| `pres`, `plen` | `pres` получает преобразованное обычное число; `plen` — длину строки, возвращённой `bf_ftoa`. |
| `prec`, `flags`, `rnd_mode` | При разборе `prec` — точность в битах. При выводе формат задаёт значащие цифры (`FIXED`), цифры после точки (`FRAC`) либо точность обратного преобразования (`FREE`). `flags`/`rnd_mode` задают формат и округление. |
| `s`, `data`, `len`, `offset`, `new_size`, `buf`, `buf_size` | В `dbuf_*` аргумент `s` — изменяемый буфер, `data`/`len` — входные байты и их число, `offset` — позиция записи, `new_size` — ёмкость. В строковых копированиях `buf` — назначение ёмкостью `buf_size` байт. |
| `val`, `d`, `is_neg`, `c` | Обычное число или байт для записи; `is_neg` задаёт знак нуля или бесконечности. В `unicode_to_utf8` аргумент `c` — код Unicode. |
| `p`, `max_len`, `pp` | Начало UTF-8, доступное число байт и выходной адрес следующего символа в `unicode_from_utf8`. |

- [`number\real\bf_atof`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L1463)
- [`number\real\bf_atof2`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L1480)
- [`number\real\bf_ftoa`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L1746)
- [`number\real\bf_get_exp_bits`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L1762)
- [`number\real\bf_get_exp_min`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L1774)
- [`number\real\bf_get_fft_size`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L1786)
- [`number\real\bf_get_float64`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L1800)
- [`number\real\bf_get_int32`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L1814)
- [`number\real\bf_get_int64`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L1828)
- [`number\real\bf_get_uint64`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L1842)
- [`number\real\bf_print_str`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2175)
- [`number\real\bf_set`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2277)
- [`number\real\bf_set_exp_bits`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2290)
- [`number\real\bf_set_float64`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2302)
- [`number\real\bf_set_inf`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2315)
- [`number\real\bf_set_nan`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2328)
- [`number\real\bf_set_si`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2340)
- [`number\real\bf_set_ui`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2353)
- [`number\real\bf_set_zero`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2366)
- [`number\real\dbuf_error`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L3033)
- [`number\real\dbuf_free`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L3045)
- [`number\real\dbuf_init`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L3057)
- [`number\real\dbuf_init2`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L3069)
- [`number\real\dbuf_printf`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L3083)
- [`number\real\dbuf_put`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L3097)
- [`number\real\dbuf_put_u16`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L3111)
- [`number\real\dbuf_put_u32`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L3124)
- [`number\real\dbuf_putc`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L3137)
- [`number\real\dbuf_putstr`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L3150)
- [`number\real\dbuf_realloc`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L3163)
- [`number\real\dbuf_write`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L3176)
- [`number\real\get_u16`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L3191)
- [`number\real\get_u32`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L3203)
- [`number\real\mp_print_str`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L3262)
- [`number\real\mpf_from_string`](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.lm3#L924)
- [`number\real\mpf_to_string`](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.lm3#L1202)
- [`number\real\pstrcat`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L3306)
- [`number\real\pstrcpy`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L3320)
- [`number\real\put_u16`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L3334)
- [`number\real\put_u32`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L3347)
- [`number\real\strstart`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L3360)
- [`number\real\unicode_from_utf8`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L3374)
- [`number\real\unicode_to_utf8`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L3388)


<a id="family-decimal"></a>
### Десятичные значения

| Аргументы | Назначение и использование |
| --- | --- |
| `r`, `a` | `r` — назначение, `a` — исходное число; в `set_si`/`set_ui` источник — обычное целое. |
| `str`, `pnext` | Текст числа и выходной адрес конца разбора; в `print_str` аргумент `str` — подпись. |
| `pres`, `plen` | `pres` получает целочисленный результат `get_int32`; `plen` — длину возвращённой строки `ftoa`. |
| `prec`, `flags` | Точность десятичных вычислений — в десятичных цифрах; у `bfdec_to_f` результат двоичный и точность задаётся в битах. Для вывода `flags` выбирает формат, а `prec` — число значащих или дробных цифр. |
| `is_neg` | Знак задаваемого нуля или бесконечности. |

- [`number\real\bfdec_atof`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2486)
- [`number\real\bfdec_from_f`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2626)
- [`number\real\bfdec_ftoa`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2641)
- [`number\real\bfdec_get_int32`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2656)
- [`number\real\bfdec_print_str`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2816)
- [`number\real\bfdec_set`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2886)
- [`number\real\bfdec_set_inf`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2899)
- [`number\real\bfdec_set_nan`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2912)
- [`number\real\bfdec_set_si`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2924)
- [`number\real\bfdec_set_ui`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2937)
- [`number\real\bfdec_set_zero`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2950)
- [`number\real\bfdec_to_f`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2994)


<a id="purpose-comparison"></a>
## Сравнение и классификация чисел

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b` | Числа для сравнения или проверки свойства. |
| `val`, `min_val`, `max_val`, `res` | Малое значение, границы интервала и отдельное место результата в соответствующих формах. |

- [`number\real\bf_cmp`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L1525)
- [`number\real\bf_cmp_eq`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L1538)
- [`number\real\bf_cmp_full`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L1551)
- [`number\real\bf_cmp_le`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L1564)
- [`number\real\bf_cmp_lt`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L1577)
- [`number\real\bf_cmpu`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L1590)
- [`number\real\bf_is_finite`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L1868)
- [`number\real\bf_is_nan`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L1880)
- [`number\real\bf_is_zero`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L1892)
- [`number\real\bf_isqrt`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L1904)
- [`number\real\bf_max`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L1986)
- [`number\real\bf_min`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2012)
- [`number\real\bfdec_cmp`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2502)
- [`number\real\bfdec_cmp_eq`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2515)
- [`number\real\bfdec_cmp_full`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2528)
- [`number\real\bfdec_cmp_le`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2541)
- [`number\real\bfdec_cmp_lt`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2554)
- [`number\real\bfdec_cmpu`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2567)
- [`number\real\bfdec_is_finite`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2682)
- [`number\real\bfdec_is_nan`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2694)
- [`number\real\bfdec_is_zero`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2706)
- [`number\real\clamp_int`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L1324)
- [`number\real\max_int`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L1350)
- [`number\real\min_int`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L1359)
- [`number\real\mpf_cmp`](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.lm3#L609)
- [`number\real\mpf_cmp_d`](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.lm3#L622)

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

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b`, `b1` | Входные операнды. В унарных `mpf_abs`/`mpf_neg`/`mpf_inv`/`mpf_sqr`, а также `mpf_mul_2`/`mpf_div_2`, аргумент `b` получает результат. |
| `r`, `c`, `q`, `pq` | `r` — результат libbf, `c` — результат бинарных операций LibTomFloat; в `divrem` аргументы `q`/`r` получают частное/остаток. `pq` получает младшие биты частного в `remquo`. `bf_neg` и `bf_mul_2exp` меняют `r` на месте. |
| `prec`, `flags`, `rnd_mode` | Точность в битах, флаги формата результата и режим округления; `rnd_mode` в делении определяет округление частного. |
| `T`, `radix`, `expn`, `e`, `a1`, `is_inv`, `is_ceil1` | В `mul_pow_radix` вычисляется `T × radix^expn`; в `mul_2exp` — `r × 2^e`. `mul_log2_radix` масштабирует `a1` через `log2(radix)` или обратный коэффициент (`is_inv`), с округлением вверх при `is_ceil1`. |
| `op1`, `op2`, `op1_size`, `op2_size`, `n`, `carry` | Для целых по машинным разрядам: входные массивы и длины в `limb_t`; `mp_add` читает по `n` разрядов и входной перенос `carry`. |
| `res`, `result`, `tab`, `tabr`, `taba` | `res`/`result` получают сумму/произведение; `mp_add_ui` изменяет `tab`. `mp_recip` читает `n` разрядов `taba` и пишет `n+1` разрядов в `tabr`. |

- [`number\real\bf_add`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L1385)
- [`number\real\bf_add_si`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L1401)
- [`number\real\bf_div`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L1684)
- [`number\real\bf_divrem`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L1700)
- [`number\real\bf_mul`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2038)
- [`number\real\bf_mul_2exp`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2054)
- [`number\real\bf_mul_log2_radix`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2069)
- [`number\real\bf_mul_pow_radix`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2084)
- [`number\real\bf_mul_si`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2101)
- [`number\real\bf_mul_ui`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2117)
- [`number\real\bf_neg`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2133)
- [`number\real\bf_rem`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2202)
- [`number\real\bf_remquo`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2219)
- [`number\real\bf_sub`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2423)
- [`number\real\mp_add`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L3215)
- [`number\real\mp_add_ui`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L3231)
- [`number\real\mp_mul`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L3245)
- [`number\real\mp_recip`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L3276)
- [`number\real\mpf_abs`](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.lm3#L504)
- [`number\real\mpf_add`](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.lm3#L530)
- [`number\real\mpf_add_d`](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.lm3#L544)
- [`number\real\mpf_div`](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.lm3#L857)
- [`number\real\mpf_div_2`](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.lm3#L871)
- [`number\real\mpf_div_d`](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.lm3#L884)
- [`number\real\mpf_inv`](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.lm3#L978)
- [`number\real\mpf_mul`](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.lm3#L1029)
- [`number\real\mpf_mul_2`](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.lm3#L1043)
- [`number\real\mpf_mul_d`](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.lm3#L1056)
- [`number\real\mpf_neg`](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.lm3#L1070)
- [`number\real\mpf_sqr`](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.lm3#L1135)
- [`number\real\mpf_sub`](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.lm3#L1161)
- [`number\real\mpf_sub_d`](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.lm3#L1175)


<a id="family-decimal-2"></a>
### Десятичные значения

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b`, `b1` | Входные десятичные числа; `b1` — обычное целое для смешанных операций. |
| `r`, `q` | Результат; `divrem` записывает частное в `q`, остаток в `r`. `bfdec_neg` меняет знак `r` на месте. |
| `prec` | Точность результата в десятичных цифрах. |
| `flags`, `rnd_mode` | Режим округления и ограничения представления результата. |

- [`number\real\bfdec_add`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2454)
- [`number\real\bfdec_add_si`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2470)
- [`number\real\bfdec_div`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2592)
- [`number\real\bfdec_divrem`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2608)
- [`number\real\bfdec_mul`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2744)
- [`number\real\bfdec_mul_si`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2760)
- [`number\real\bfdec_neg`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2776)
- [`number\real\bfdec_rem`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2829)
- [`number\real\bfdec_sub`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2978)


<a id="purpose-bits"></a>
## Битовые операции и сдвиги

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b` | Входные целочисленные значения. `clz32`/`clz64` и `ctz32`/`ctz64` принимают машинное слово `a`. |
| `r` | Результат побитовой операции над `a` и `b`. |

- [`number\real\bf_logic_or`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L1945)
- [`number\real\bf_logic_and`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L1931)
- [`number\real\bf_logic_xor`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L1959)
- [`number\real\clz32`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L1334)
- [`number\real\clz64`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L3009)
- [`number\real\ctz32`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L1342)
- [`number\real\ctz64`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L3021)

<a id="purpose-rounding"></a>
## Округление и точность

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `r` | Число для нормализации или округления на месте; `bf_can_round` только проверяет `a`. |
| `prec`, `prec1`, `radix` | Точность: биты для двоичных libbf/LibTomFloat, десятичные цифры для `bfdec_*`. |
| `flags`, `rnd_mode` | Режим округления и границы представления результата. |
| `k` | В `bf_can_round` задаёт известную границу ошибки приближения: `\|точное − a\| ≤ 2^(EXP(a)−k)`. |

- [`number\real\bf_can_round`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L1498)
- [`number\real\bf_normalize_and_round`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2145)
- [`number\real\bf_rint`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2250)
- [`number\real\bf_round`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2263)
- [`number\real\bfdec_normalize_and_round`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2788)
- [`number\real\bfdec_rint`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2859)
- [`number\real\bfdec_round`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2872)
- [`number\real\mpf_normalize`](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.lm3#L1083)
- [`number\real\mpf_normalize_to`](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.lm3#L1095)

<a id="purpose-trigonometry"></a>
## Тригонометрические функции

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `x`, `y` | Исходное число; прямые тригонометрические функции принимают радианы, обратные возвращают радианы. `atan2` принимает координаты `y, x`. |
| `r`, `b` | Результат: `r` в libbf, `b` в LibTomFloat. |
| `prec`, `flags` | Точность libbf в битах, режим округления и ограничения представления. |

- [`number\real\bf_acos`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L1370)
- [`number\real\bf_asin`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L1417)
- [`number\real\bf_atan`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L1432)
- [`number\real\bf_atan2`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L1447)
- [`number\real\bf_cos`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L1657)
- [`number\real\bf_sin`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2379)
- [`number\real\bf_tan`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2439)
- [`number\real\mpf_acos`](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.lm3#L517)
- [`number\real\mpf_asin`](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.lm3#L558)
- [`number\real\mpf_atan`](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.lm3#L571)
- [`number\real\mpf_cos`](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.lm3#L844)
- [`number\real\mpf_sin`](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.lm3#L1122)
- [`number\real\mpf_tan`](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.lm3#L1189)

<a id="purpose-transcendental"></a>
## Степени, корни и специальные функции

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `x`, `y`, `b` | Исходное число или основание и показатель степени. В унарных LibTomFloat `mpf_exp`/`mpf_ln`/`mpf_sqrt`/`mpf_invsqrt` аргумент `b` — назначение. |
| `r`, `c`, `rem1` | Результат libbf `r` или `mpf_pow` `c`; `bf_sqrtrem` отдельно пишет остаток в `rem1`. |
| `prec`, `flags` | Точность результата: биты для `bf_*`, десятичные цифры для `bfdec_*`; `flags` задаёт округление и границы представления. |
| `tabs`, `taba`, `n` | В `mp_sqrtrem` массив `taba` содержит 2n машинных разрядов входа; `tabs` получает n разрядов корня, а младшие разряды `taba` — остаток. |

- [`number\real\bf_exp`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L1718)
- [`number\real\bf_log`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L1916)
- [`number\real\bf_pow`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2159)
- [`number\real\bf_sqrt`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2394)
- [`number\real\bf_sqrtrem`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2409)
- [`number\real\bfdec_pow_ui`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2802)
- [`number\real\bfdec_sqrt`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2963)
- [`number\real\mp_sqrtrem`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L3291)
- [`number\real\mpf_exp`](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.lm3#L911)
- [`number\real\mpf_invsqrt`](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.lm3#L991)
- [`number\real\mpf_ln`](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.lm3#L1016)
- [`number\real\mpf_pow`](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.lm3#L1108)
- [`number\real\mpf_sqrt`](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.lm3#L1148)

<a id="purpose-context"></a>
## Контексты, память и диагностика

| Аргументы | Назначение и использование |
| --- | --- |
| `s` | Контекст libbf, владеющий настройками выделения памяти и кэшем констант. |
| `a`, `r`, `src`, `dest` | Числа для инициализации, копирования или освобождения. |
| `radix`, `len`, `size`, `ptr` | В LibTomFloat `radix` — число битов мантиссы; `len`/`size` и `ptr` относятся к управлению памятью. |
| `realloc_func`, `realloc_opaque` | Функция перераспределения памяти контекста и её пользовательские данные. |

- [`number\real\bf_clear_cache`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L1513)
- [`number\real\bf_context_end`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L1631)
- [`number\real\bf_context_init`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L1643)
- [`number\real\bf_delete`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L1672)
- [`number\real\bf_free`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L1733)
- [`number\real\bf_init`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L1855)
- [`number\real\bf_malloc`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L1973)
- [`number\real\bf_memcpy`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L1999)
- [`number\real\bf_move`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2025)
- [`number\real\bf_realloc`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2188)
- [`number\real\bf_resize`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2237)
- [`number\real\bfdec_delete`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2580)
- [`number\real\bfdec_init`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2669)
- [`number\real\bfdec_memcpy`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2718)
- [`number\real\bfdec_move`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2731)
- [`number\real\bfdec_resize`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2846)
- [`number\real\mpf_clear`](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.lm3#L584)
- [`number\real\mpf_clear_multi`](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.lm3#L596)
- [`number\real\mpf_copy`](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.lm3#L831)
- [`number\real\mpf_exch`](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.lm3#L898)
- [`number\real\mpf_init`](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.lm3#L938)
- [`number\real\mpf_init_copy`](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.lm3#L951)
- [`number\real\mpf_init_multi`](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.lm3#L964)
- [`number\real\mpf_iterations`](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.lm3#L1004)

[Все группы операторов](../operators.ru.md)
