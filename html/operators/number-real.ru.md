# Вещественная арифметика

Вещественная арифметика — библиотеки libbf и LibTomFloat.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `number\real`.

Числа с управляемой точностью требуют подготовленного хранилища и параметров вычисления. Выберите точность и округление, создайте операнды, выполните операции и освободите их через соответствующее семейство методов.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libbf | [Справка](../../docs/core_catalog/bindings/numeric_extra_libbf.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/number.lm2#L21537) | Двоичная арифметика с плавающей точкой произвольной точности. |
| LibTomFloat | [Справка](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/number.lm2#L24414) | Арифметика с плавающей точкой произвольной точности на целочисленных мантиссах LibTomMath. |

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

- [`number\real\const_log2`](../../docs/core_catalog/bindings/number.lm2#L25405)
- [`number\real\const_pi`](../../docs/core_catalog/bindings/number.lm2#L25406)
- [`number\real\mpf_const_0`](../../docs/core_catalog/bindings/number.lm2#L25471)
- [`number\real\mpf_const_1pi`](../../docs/core_catalog/bindings/number.lm2#L25472)
- [`number\real\mpf_const_1r2`](../../docs/core_catalog/bindings/number.lm2#L25473)
- [`number\real\mpf_const_2pi`](../../docs/core_catalog/bindings/number.lm2#L25474)
- [`number\real\mpf_const_2rpi`](../../docs/core_catalog/bindings/number.lm2#L25475)
- [`number\real\mpf_const_d`](../../docs/core_catalog/bindings/number.lm2#L25476)
- [`number\real\mpf_const_e`](../../docs/core_catalog/bindings/number.lm2#L25477)
- [`number\real\mpf_const_l10e`](../../docs/core_catalog/bindings/number.lm2#L25478)
- [`number\real\mpf_const_l2e`](../../docs/core_catalog/bindings/number.lm2#L25479)
- [`number\real\mpf_const_le2`](../../docs/core_catalog/bindings/number.lm2#L25480)
- [`number\real\mpf_const_ln_d`](../../docs/core_catalog/bindings/number.lm2#L25481)
- [`number\real\mpf_const_pi`](../../docs/core_catalog/bindings/number.lm2#L25482)
- [`number\real\mpf_const_pi2`](../../docs/core_catalog/bindings/number.lm2#L25483)
- [`number\real\mpf_const_pi4`](../../docs/core_catalog/bindings/number.lm2#L25484)
- [`number\real\mpf_const_r2`](../../docs/core_catalog/bindings/number.lm2#L25485)
- [`number\real\mpf_const_sqrt_d`](../../docs/core_catalog/bindings/number.lm2#L25486)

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

- [`number\real\atof`](../../docs/core_catalog/bindings/number.lm2#L25352)
- [`number\real\atof2`](../../docs/core_catalog/bindings/number.lm2#L25353)
- [`number\real\ftoa`](../../docs/core_catalog/bindings/number.lm2#L25429)
- [`number\real\get_exp_bits`](../../docs/core_catalog/bindings/number.lm2#L25430)
- [`number\real\get_exp_min`](../../docs/core_catalog/bindings/number.lm2#L25431)
- [`number\real\get_fft_size`](../../docs/core_catalog/bindings/number.lm2#L25432)
- [`number\real\get_float64`](../../docs/core_catalog/bindings/number.lm2#L25433)
- [`number\real\get_int32`](../../docs/core_catalog/bindings/number.lm2#L25434)
- [`number\real\get_int64`](../../docs/core_catalog/bindings/number.lm2#L25435)
- [`number\real\get_uint64`](../../docs/core_catalog/bindings/number.lm2#L25438)
- [`number\real\print_str`](../../docs/core_catalog/bindings/number.lm2#L25525)
- [`number\real\set`](../../docs/core_catalog/bindings/number.lm2#L25536)
- [`number\real\set_exp_bits`](../../docs/core_catalog/bindings/number.lm2#L25537)
- [`number\real\set_float64`](../../docs/core_catalog/bindings/number.lm2#L25538)
- [`number\real\set_inf`](../../docs/core_catalog/bindings/number.lm2#L25539)
- [`number\real\set_nan`](../../docs/core_catalog/bindings/number.lm2#L25540)
- [`number\real\set_si`](../../docs/core_catalog/bindings/number.lm2#L25541)
- [`number\real\set_ui`](../../docs/core_catalog/bindings/number.lm2#L25542)
- [`number\real\set_zero`](../../docs/core_catalog/bindings/number.lm2#L25543)
- [`number\real\dbuf_error`](../../docs/core_catalog/bindings/number.lm2#L25412)
- [`number\real\dbuf_free`](../../docs/core_catalog/bindings/number.lm2#L25413)
- [`number\real\dbuf_init`](../../docs/core_catalog/bindings/number.lm2#L25414)
- [`number\real\dbuf_init2`](../../docs/core_catalog/bindings/number.lm2#L25415)
- [`number\real\dbuf_printf`](../../docs/core_catalog/bindings/number.lm2#L25416)
- [`number\real\dbuf_put`](../../docs/core_catalog/bindings/number.lm2#L25417)
- [`number\real\dbuf_put_u16`](../../docs/core_catalog/bindings/number.lm2#L25418)
- [`number\real\dbuf_put_u32`](../../docs/core_catalog/bindings/number.lm2#L25419)
- [`number\real\dbuf_putc`](../../docs/core_catalog/bindings/number.lm2#L25420)
- [`number\real\dbuf_putstr`](../../docs/core_catalog/bindings/number.lm2#L25421)
- [`number\real\dbuf_realloc`](../../docs/core_catalog/bindings/number.lm2#L25422)
- [`number\real\dbuf_write`](../../docs/core_catalog/bindings/number.lm2#L25423)
- [`number\real\get_u16`](../../docs/core_catalog/bindings/number.lm2#L25436)
- [`number\real\get_u32`](../../docs/core_catalog/bindings/number.lm2#L25437)
- [`number\real\mp_print_str`](../../docs/core_catalog/bindings/number.lm2#L25458)
- [`number\real\mpf_from_string`](../../docs/core_catalog/bindings/number.lm2#L25494)
- [`number\real\mpf_to_string`](../../docs/core_catalog/bindings/number.lm2#L25515)
- [`number\real\pstrcat`](../../docs/core_catalog/bindings/number.lm2#L25526)
- [`number\real\pstrcpy`](../../docs/core_catalog/bindings/number.lm2#L25527)
- [`number\real\put_u16`](../../docs/core_catalog/bindings/number.lm2#L25528)
- [`number\real\put_u32`](../../docs/core_catalog/bindings/number.lm2#L25529)
- [`number\real\strstart`](../../docs/core_catalog/bindings/number.lm2#L25547)
- [`number\real\unicode_from_utf8`](../../docs/core_catalog/bindings/number.lm2#L25550)
- [`number\real\unicode_to_utf8`](../../docs/core_catalog/bindings/number.lm2#L25551)


<a id="family-decimal"></a>
### Десятичные значения

| Аргументы | Назначение и использование |
| --- | --- |
| `r`, `a` | `r` — назначение, `a` — исходное число; в `set_si`/`set_ui` источник — обычное целое. |
| `str`, `pnext` | Текст числа и выходной адрес конца разбора; в `print_str` аргумент `str` — подпись. |
| `pres`, `plen` | `pres` получает целочисленный результат `get_int32`; `plen` — длину возвращённой строки `ftoa`. |
| `prec`, `flags` | Точность десятичных вычислений — в десятичных цифрах; у `bfdec_to_f` результат двоичный и точность задаётся в битах. Для вывода `flags` выбирает формат, а `prec` — число значащих или дробных цифр. |
| `is_neg` | Знак задаваемого нуля или бесконечности. |

- [`number\real\bfdec_atof`](../../docs/core_catalog/bindings/number.lm2#L25356)
- [`number\real\bfdec_from_f`](../../docs/core_catalog/bindings/number.lm2#L25366)
- [`number\real\bfdec_ftoa`](../../docs/core_catalog/bindings/number.lm2#L25367)
- [`number\real\bfdec_get_int32`](../../docs/core_catalog/bindings/number.lm2#L25368)
- [`number\real\bfdec_print_str`](../../docs/core_catalog/bindings/number.lm2#L25380)
- [`number\real\bfdec_set`](../../docs/core_catalog/bindings/number.lm2#L25385)
- [`number\real\bfdec_set_inf`](../../docs/core_catalog/bindings/number.lm2#L25386)
- [`number\real\bfdec_set_nan`](../../docs/core_catalog/bindings/number.lm2#L25387)
- [`number\real\bfdec_set_si`](../../docs/core_catalog/bindings/number.lm2#L25388)
- [`number\real\bfdec_set_ui`](../../docs/core_catalog/bindings/number.lm2#L25389)
- [`number\real\bfdec_set_zero`](../../docs/core_catalog/bindings/number.lm2#L25390)
- [`number\real\bfdec_to_f`](../../docs/core_catalog/bindings/number.lm2#L25393)


<a id="purpose-comparison"></a>
## Сравнение и классификация чисел

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b` | Числа для сравнения или проверки свойства. |
| `val`, `min_val`, `max_val`, `res` | Малое значение, границы интервала и отдельное место результата в соответствующих формах. |

- [`number\real\cmp`](../../docs/core_catalog/bindings/number.lm2#L25399)
- [`number\real\cmp_eq`](../../docs/core_catalog/bindings/number.lm2#L25400)
- [`number\real\cmp_full`](../../docs/core_catalog/bindings/number.lm2#L25401)
- [`number\real\cmp_le`](../../docs/core_catalog/bindings/number.lm2#L25402)
- [`number\real\cmp_lt`](../../docs/core_catalog/bindings/number.lm2#L25403)
- [`number\real\cmpu`](../../docs/core_catalog/bindings/number.lm2#L25404)
- [`number\real\is_finite`](../../docs/core_catalog/bindings/number.lm2#L25440)
- [`number\real\is_nan`](../../docs/core_catalog/bindings/number.lm2#L25441)
- [`number\real\is_zero`](../../docs/core_catalog/bindings/number.lm2#L25442)
- [`number\real\isqrt`](../../docs/core_catalog/bindings/number.lm2#L25443)
- [`number\real\max`](../../docs/core_catalog/bindings/number.lm2#L25449)
- [`number\real\min`](../../docs/core_catalog/bindings/number.lm2#L25452)
- [`number\real\bfdec_cmp`](../../docs/core_catalog/bindings/number.lm2#L25357)
- [`number\real\bfdec_cmp_eq`](../../docs/core_catalog/bindings/number.lm2#L25358)
- [`number\real\bfdec_cmp_full`](../../docs/core_catalog/bindings/number.lm2#L25359)
- [`number\real\bfdec_cmp_le`](../../docs/core_catalog/bindings/number.lm2#L25360)
- [`number\real\bfdec_cmp_lt`](../../docs/core_catalog/bindings/number.lm2#L25361)
- [`number\real\bfdec_cmpu`](../../docs/core_catalog/bindings/number.lm2#L25362)
- [`number\real\bfdec_is_finite`](../../docs/core_catalog/bindings/number.lm2#L25370)
- [`number\real\bfdec_is_nan`](../../docs/core_catalog/bindings/number.lm2#L25371)
- [`number\real\bfdec_is_zero`](../../docs/core_catalog/bindings/number.lm2#L25372)
- [`number\real\clamp_int`](../../docs/core_catalog/bindings/number.lm2#L25395)
- [`number\real\max_int`](../../docs/core_catalog/bindings/number.lm2#L25450)
- [`number\real\min_int`](../../docs/core_catalog/bindings/number.lm2#L25453)
- [`number\real\mpf_cmp`](../../docs/core_catalog/bindings/number.lm2#L25469)
- [`number\real\mpf_cmp_d`](../../docs/core_catalog/bindings/number.lm2#L25470)

<a id="example-capi_da0b7b16007e4fd2"></a>
### Пример: `number\real\cmp`

Сравнение конечных значений LibBF 2 и 3.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: number\real\libbf\prepared\cmp(request := activeRequest)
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

[Пример на LMX](../../docs/core_catalog/bindings/numeric_extra_libbf.help.lmx#L50) · [Тест на LMX](../../docs/core_catalog/bindings/numeric_extra_libbf.help.lmx#L66)


<a id="example-capi_48095c3c0ba9665c"></a>
### Пример: `number\real\mpf_cmp`

Сравнение нормализованных конечных mp_float 1 и 2 с одинаковой точностью.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: number\real\libtomfloat\prepared\mpf_cmp(request := activeRequest)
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

[Пример на LMX](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.help.lmx#L50) · [Тест на LMX](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.help.lmx#L66)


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

- [`number\real\add`](../../docs/core_catalog/bindings/number.lm2#L25347)
- [`number\real\add_si`](../../docs/core_catalog/bindings/number.lm2#L25348)
- [`number\real\div`](../../docs/core_catalog/bindings/number.lm2#L25425)
- [`number\real\divrem`](../../docs/core_catalog/bindings/number.lm2#L25426)
- [`number\real\mul`](../../docs/core_catalog/bindings/number.lm2#L25516)
- [`number\real\mul_2exp`](../../docs/core_catalog/bindings/number.lm2#L25517)
- [`number\real\mul_log2_radix`](../../docs/core_catalog/bindings/number.lm2#L25518)
- [`number\real\mul_pow_radix`](../../docs/core_catalog/bindings/number.lm2#L25519)
- [`number\real\mul_si`](../../docs/core_catalog/bindings/number.lm2#L25520)
- [`number\real\mul_ui`](../../docs/core_catalog/bindings/number.lm2#L25521)
- [`number\real\neg`](../../docs/core_catalog/bindings/number.lm2#L25522)
- [`number\real\rem`](../../docs/core_catalog/bindings/number.lm2#L25531)
- [`number\real\remquo`](../../docs/core_catalog/bindings/number.lm2#L25532)
- [`number\real\sub`](../../docs/core_catalog/bindings/number.lm2#L25548)
- [`number\real\mp_add`](../../docs/core_catalog/bindings/number.lm2#L25455)
- [`number\real\mp_add_ui`](../../docs/core_catalog/bindings/number.lm2#L25456)
- [`number\real\mp_mul`](../../docs/core_catalog/bindings/number.lm2#L25457)
- [`number\real\mp_recip`](../../docs/core_catalog/bindings/number.lm2#L25459)
- [`number\real\mpf_abs`](../../docs/core_catalog/bindings/number.lm2#L25461)
- [`number\real\mpf_add`](../../docs/core_catalog/bindings/number.lm2#L25463)
- [`number\real\mpf_add_d`](../../docs/core_catalog/bindings/number.lm2#L25464)
- [`number\real\mpf_div`](../../docs/core_catalog/bindings/number.lm2#L25489)
- [`number\real\mpf_div_2`](../../docs/core_catalog/bindings/number.lm2#L25490)
- [`number\real\mpf_div_d`](../../docs/core_catalog/bindings/number.lm2#L25491)
- [`number\real\mpf_inv`](../../docs/core_catalog/bindings/number.lm2#L25498)
- [`number\real\mpf_mul`](../../docs/core_catalog/bindings/number.lm2#L25502)
- [`number\real\mpf_mul_2`](../../docs/core_catalog/bindings/number.lm2#L25503)
- [`number\real\mpf_mul_d`](../../docs/core_catalog/bindings/number.lm2#L25504)
- [`number\real\mpf_neg`](../../docs/core_catalog/bindings/number.lm2#L25505)
- [`number\real\mpf_sqr`](../../docs/core_catalog/bindings/number.lm2#L25510)
- [`number\real\mpf_sub`](../../docs/core_catalog/bindings/number.lm2#L25512)
- [`number\real\mpf_sub_d`](../../docs/core_catalog/bindings/number.lm2#L25513)


<a id="family-decimal-2"></a>
### Десятичные значения

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b`, `b1` | Входные десятичные числа; `b1` — обычное целое для смешанных операций. |
| `r`, `q` | Результат; `divrem` записывает частное в `q`, остаток в `r`. `bfdec_neg` меняет знак `r` на месте. |
| `prec` | Точность результата в десятичных цифрах. |
| `flags`, `rnd_mode` | Режим округления и ограничения представления результата. |

- [`number\real\bfdec_add`](../../docs/core_catalog/bindings/number.lm2#L25354)
- [`number\real\bfdec_add_si`](../../docs/core_catalog/bindings/number.lm2#L25355)
- [`number\real\bfdec_div`](../../docs/core_catalog/bindings/number.lm2#L25364)
- [`number\real\bfdec_divrem`](../../docs/core_catalog/bindings/number.lm2#L25365)
- [`number\real\bfdec_mul`](../../docs/core_catalog/bindings/number.lm2#L25375)
- [`number\real\bfdec_mul_si`](../../docs/core_catalog/bindings/number.lm2#L25376)
- [`number\real\bfdec_neg`](../../docs/core_catalog/bindings/number.lm2#L25377)
- [`number\real\bfdec_rem`](../../docs/core_catalog/bindings/number.lm2#L25381)
- [`number\real\bfdec_sub`](../../docs/core_catalog/bindings/number.lm2#L25392)


<a id="purpose-bits"></a>
## Битовые операции и сдвиги

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b` | Входные целочисленные значения. `clz32`/`clz64` и `ctz32`/`ctz64` принимают машинное слово `a`. |
| `r` | Результат побитовой операции над `a` и `b`. |

- [`number\real\logic_or`](../../docs/core_catalog/bindings/number.lm2#L25446)
- [`number\real\logic_and`](../../docs/core_catalog/bindings/number.lm2#L25445)
- [`number\real\logic_xor`](../../docs/core_catalog/bindings/number.lm2#L25447)
- [`number\real\clz32`](../../docs/core_catalog/bindings/number.lm2#L25397)
- [`number\real\clz64`](../../docs/core_catalog/bindings/number.lm2#L25398)
- [`number\real\ctz32`](../../docs/core_catalog/bindings/number.lm2#L25410)
- [`number\real\ctz64`](../../docs/core_catalog/bindings/number.lm2#L25411)

<a id="purpose-rounding"></a>
## Округление и точность

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `r` | Число для нормализации или округления на месте; `bf_can_round` только проверяет `a`. |
| `prec`, `prec1`, `radix` | Точность: биты для двоичных libbf/LibTomFloat, десятичные цифры для `bfdec_*`. |
| `flags`, `rnd_mode` | Режим округления и границы представления результата. |
| `k` | В `bf_can_round` задаёт известную границу ошибки приближения: `\|точное − a\| ≤ 2^(EXP(a)−k)`. |

- [`number\real\can_round`](../../docs/core_catalog/bindings/number.lm2#L25394)
- [`number\real\normalize_and_round`](../../docs/core_catalog/bindings/number.lm2#L25523)
- [`number\real\rint`](../../docs/core_catalog/bindings/number.lm2#L25534)
- [`number\real\round`](../../docs/core_catalog/bindings/number.lm2#L25535)
- [`number\real\bfdec_normalize_and_round`](../../docs/core_catalog/bindings/number.lm2#L25378)
- [`number\real\bfdec_rint`](../../docs/core_catalog/bindings/number.lm2#L25383)
- [`number\real\bfdec_round`](../../docs/core_catalog/bindings/number.lm2#L25384)
- [`number\real\mpf_normalize`](../../docs/core_catalog/bindings/number.lm2#L25506)
- [`number\real\mpf_normalize_to`](../../docs/core_catalog/bindings/number.lm2#L25507)

<a id="purpose-trigonometry"></a>
## Тригонометрические функции

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `x`, `y` | Исходное число; прямые тригонометрические функции принимают радианы, обратные возвращают радианы. `atan2` принимает координаты `y, x`. |
| `r`, `b` | Результат: `r` в libbf, `b` в LibTomFloat. |
| `prec`, `flags` | Точность libbf в битах, режим округления и ограничения представления. |

- [`number\real\acos`](../../docs/core_catalog/bindings/number.lm2#L25346)
- [`number\real\asin`](../../docs/core_catalog/bindings/number.lm2#L25349)
- [`number\real\atan`](../../docs/core_catalog/bindings/number.lm2#L25350)
- [`number\real\atan2`](../../docs/core_catalog/bindings/number.lm2#L25351)
- [`number\real\cos`](../../docs/core_catalog/bindings/number.lm2#L25409)
- [`number\real\sin`](../../docs/core_catalog/bindings/number.lm2#L25544)
- [`number\real\tan`](../../docs/core_catalog/bindings/number.lm2#L25549)
- [`number\real\mpf_acos`](../../docs/core_catalog/bindings/number.lm2#L25462)
- [`number\real\mpf_asin`](../../docs/core_catalog/bindings/number.lm2#L25465)
- [`number\real\mpf_atan`](../../docs/core_catalog/bindings/number.lm2#L25466)
- [`number\real\mpf_cos`](../../docs/core_catalog/bindings/number.lm2#L25488)
- [`number\real\mpf_sin`](../../docs/core_catalog/bindings/number.lm2#L25509)
- [`number\real\mpf_tan`](../../docs/core_catalog/bindings/number.lm2#L25514)

<a id="purpose-transcendental"></a>
## Степени, корни и специальные функции

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `x`, `y`, `b` | Исходное число или основание и показатель степени. В унарных LibTomFloat `mpf_exp`/`mpf_ln`/`mpf_sqrt`/`mpf_invsqrt` аргумент `b` — назначение. |
| `r`, `c`, `rem1` | Результат libbf `r` или `mpf_pow` `c`; `bf_sqrtrem` отдельно пишет остаток в `rem1`. |
| `prec`, `flags` | Точность результата: биты для `bf_*`, десятичные цифры для `bfdec_*`; `flags` задаёт округление и границы представления. |
| `tabs`, `taba`, `n` | В `mp_sqrtrem` массив `taba` содержит 2n машинных разрядов входа; `tabs` получает n разрядов корня, а младшие разряды `taba` — остаток. |

- [`number\real\exp`](../../docs/core_catalog/bindings/number.lm2#L25427)
- [`number\real\log`](../../docs/core_catalog/bindings/number.lm2#L25444)
- [`number\real\pow`](../../docs/core_catalog/bindings/number.lm2#L25524)
- [`number\real\sqrt`](../../docs/core_catalog/bindings/number.lm2#L25545)
- [`number\real\sqrtrem`](../../docs/core_catalog/bindings/number.lm2#L25546)
- [`number\real\bfdec_pow_ui`](../../docs/core_catalog/bindings/number.lm2#L25379)
- [`number\real\bfdec_sqrt`](../../docs/core_catalog/bindings/number.lm2#L25391)
- [`number\real\mp_sqrtrem`](../../docs/core_catalog/bindings/number.lm2#L25460)
- [`number\real\mpf_exp`](../../docs/core_catalog/bindings/number.lm2#L25493)
- [`number\real\mpf_invsqrt`](../../docs/core_catalog/bindings/number.lm2#L25499)
- [`number\real\mpf_ln`](../../docs/core_catalog/bindings/number.lm2#L25501)
- [`number\real\mpf_pow`](../../docs/core_catalog/bindings/number.lm2#L25508)
- [`number\real\mpf_sqrt`](../../docs/core_catalog/bindings/number.lm2#L25511)

<a id="purpose-context"></a>
## Контексты, память и диагностика

| Аргументы | Назначение и использование |
| --- | --- |
| `s` | Контекст libbf, владеющий настройками выделения памяти и кэшем констант. |
| `a`, `r`, `src`, `dest` | Числа для инициализации, копирования или освобождения. |
| `radix`, `len`, `size`, `ptr` | В LibTomFloat `radix` — число битов мантиссы; `len`/`size` и `ptr` относятся к управлению памятью. |
| `realloc_func`, `realloc_opaque` | Функция перераспределения памяти контекста и её пользовательские данные. |

- [`number\real\clear_cache`](../../docs/core_catalog/bindings/number.lm2#L25396)
- [`number\real\context_end`](../../docs/core_catalog/bindings/number.lm2#L25407)
- [`number\real\context_init`](../../docs/core_catalog/bindings/number.lm2#L25408)
- [`number\real\delete`](../../docs/core_catalog/bindings/number.lm2#L25424)
- [`number\real\free`](../../docs/core_catalog/bindings/number.lm2#L25428)
- [`number\real\init`](../../docs/core_catalog/bindings/number.lm2#L25439)
- [`number\real\malloc`](../../docs/core_catalog/bindings/number.lm2#L25448)
- [`number\real\memcpy`](../../docs/core_catalog/bindings/number.lm2#L25451)
- [`number\real\move`](../../docs/core_catalog/bindings/number.lm2#L25454)
- [`number\real\realloc`](../../docs/core_catalog/bindings/number.lm2#L25530)
- [`number\real\resize`](../../docs/core_catalog/bindings/number.lm2#L25533)
- [`number\real\bfdec_delete`](../../docs/core_catalog/bindings/number.lm2#L25363)
- [`number\real\bfdec_init`](../../docs/core_catalog/bindings/number.lm2#L25369)
- [`number\real\bfdec_memcpy`](../../docs/core_catalog/bindings/number.lm2#L25373)
- [`number\real\bfdec_move`](../../docs/core_catalog/bindings/number.lm2#L25374)
- [`number\real\bfdec_resize`](../../docs/core_catalog/bindings/number.lm2#L25382)
- [`number\real\mpf_clear`](../../docs/core_catalog/bindings/number.lm2#L25467)
- [`number\real\mpf_clear_multi`](../../docs/core_catalog/bindings/number.lm2#L25468)
- [`number\real\mpf_copy`](../../docs/core_catalog/bindings/number.lm2#L25487)
- [`number\real\mpf_exch`](../../docs/core_catalog/bindings/number.lm2#L25492)
- [`number\real\mpf_init`](../../docs/core_catalog/bindings/number.lm2#L25495)
- [`number\real\mpf_init_copy`](../../docs/core_catalog/bindings/number.lm2#L25496)
- [`number\real\mpf_init_multi`](../../docs/core_catalog/bindings/number.lm2#L25497)
- [`number\real\mpf_iterations`](../../docs/core_catalog/bindings/number.lm2#L25500)

[Все группы операторов](../operators.ru.md)
