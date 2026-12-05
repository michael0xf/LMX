# Целые произвольной точности

Целые произвольной точности — библиотеки imath и LibTomMath.

[Все группы операторов](../operators.ru.md)

Группа: `number\bigint`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| LibTomMath | [Справка](../../docs/core_catalog/bindings/base_libtommath.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_libtommath.lm3) | [Каталог](../../docs/core_catalog/catalog/base_libtommath.lmx) |
| imath | [Справка](../../docs/core_catalog/bindings/numeric_extra_imath.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/numeric_extra_imath.lm3) | [Каталог](../../docs/core_catalog/catalog/numeric_extra_imath.lmx) |

## Содержание

- [Преобразование и форматирование](#purpose-conversion)
- [Сравнение и классификация чисел](#purpose-comparison)
- [Арифметика](#purpose-arithmetic)
- [Битовые операции и сдвиги](#purpose-bits)
- [Округление и точность](#purpose-rounding)
- [Степени, корни и специальные функции](#purpose-transcendental)
- [Делимость, простые числа и комбинаторика](#purpose-number-theory)
- [Случайные числа и распределения](#purpose-random)
- [Контексты, память и диагностика](#purpose-context)

<a id="purpose-conversion"></a>
## Преобразование и форматирование

- [`number\bigint\MP_DENOM_P`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L46)
- [`number\bigint\MP_NUMER_P`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L48)
- [`number\bigint\mp_error_string`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L51)
- [`number\bigint\mp_error_to_string`](../../docs/core_catalog/catalog/base_libtommath.lmx#L89)
- [`number\bigint\mp_export`](../../docs/core_catalog/catalog/base_libtommath.lmx#L91)
- [`number\bigint\mp_fread`](../../docs/core_catalog/catalog/base_libtommath.lmx#L98)
- [`number\bigint\mp_from_sbin`](../../docs/core_catalog/catalog/base_libtommath.lmx#L99)
- [`number\bigint\mp_from_ubin`](../../docs/core_catalog/catalog/base_libtommath.lmx#L100)
- [`number\bigint\mp_fwrite`](../../docs/core_catalog/catalog/base_libtommath.lmx#L101)
- [`number\bigint\mp_get_bit`](../../docs/core_catalog/catalog/base_libtommath.lmx#L103)
- [`number\bigint\mp_get_double`](../../docs/core_catalog/catalog/base_libtommath.lmx#L104)
- [`number\bigint\mp_get_i32`](../../docs/core_catalog/catalog/base_libtommath.lmx#L105)
- [`number\bigint\mp_get_i64`](../../docs/core_catalog/catalog/base_libtommath.lmx#L106)
- [`number\bigint\mp_get_int`](../../docs/core_catalog/catalog/base_libtommath.lmx#L107)
- [`number\bigint\mp_get_l`](../../docs/core_catalog/catalog/base_libtommath.lmx#L108)
- [`number\bigint\mp_get_ll`](../../docs/core_catalog/catalog/base_libtommath.lmx#L109)
- [`number\bigint\mp_get_long`](../../docs/core_catalog/catalog/base_libtommath.lmx#L110)
- [`number\bigint\mp_get_long_long`](../../docs/core_catalog/catalog/base_libtommath.lmx#L111)
- [`number\bigint\mp_get_mag_u32`](../../docs/core_catalog/catalog/base_libtommath.lmx#L112)
- [`number\bigint\mp_get_mag_u64`](../../docs/core_catalog/catalog/base_libtommath.lmx#L113)
- [`number\bigint\mp_get_mag_ul`](../../docs/core_catalog/catalog/base_libtommath.lmx#L114)
- [`number\bigint\mp_get_mag_ull`](../../docs/core_catalog/catalog/base_libtommath.lmx#L115)
- [`number\bigint\mp_import`](../../docs/core_catalog/catalog/base_libtommath.lmx#L121)
- [`number\bigint\mp_int_binary_len`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L56)
- [`number\bigint\mp_int_read_binary`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L97) — Прочитать из `buf` длиной `len` двоичное число в дополнительном коде и записать в `z`.
- [`number\bigint\mp_int_read_cstring`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L98) — Прочитать в `z` ASCII-цифры с основанием `radix` из строки `str` с завершающим нулём.
- [`number\bigint\mp_int_read_string`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L99) — Прочитать в `z` ASCII-цифры с основанием `radix` из строки `str` с завершающим нулём.
- [`number\bigint\mp_int_read_unsigned`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L100) — Прочитать из `buf` длиной `len` беззнаковое двоичное число и записать в `z`.
- [`number\bigint\mp_int_set_uvalue`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L103) — Записать в `z` заданное беззнаковое `value`.
- [`number\bigint\mp_int_set_value`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L104) — Записать в `z` заданное знаковое `value`.
- [`number\bigint\mp_int_string_len`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L107) — Получить минимальное число символов для записи `z` строкой с основанием `radix` и завершающим нулём.
- [`number\bigint\mp_int_to_binary`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L111) — Преобразовать `z` в двоичное представление в дополнительном коде, записав в `buf` не более `limit` байтов.
- [`number\bigint\mp_int_to_int`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L112)
- [`number\bigint\mp_int_to_string`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L113) — Преобразовать `z` в строку с основанием `radix`, записав в `str` не более `limit` символов, включая завершающий `NUL`.
- [`number\bigint\mp_int_to_uint`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L114)
- [`number\bigint\mp_int_to_unsigned`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L115) — Преобразовать модуль `z` в беззнаковое двоичное представление, записав в `buf` не более `limit` байтов.
- [`number\bigint\mp_int_unsigned_len`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L116)
- [`number\bigint\mp_pack`](../../docs/core_catalog/catalog/base_libtommath.lmx#L165)
- [`number\bigint\mp_pack_count`](../../docs/core_catalog/catalog/base_libtommath.lmx#L166)
- [`number\bigint\mp_rat_decimal_len`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L128) — Получить требуемый размер буфера в байтах для преобразования `r` через `mp_rat_to_decimal()` с заданными `radix` и `prec`.
- [`number\bigint\mp_rat_decompose`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L129) — Записать в `ipart` целую часть `r`, а в `fpart` — разность `r - ipart`.
- [`number\bigint\mp_rat_denom`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L130) — Записать в `z` копию знаменателя `r`.
- [`number\bigint\mp_rat_denom_ref`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L131)
- [`number\bigint\mp_rat_numer`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L143) — Записать в `z` копию числителя `r`.
- [`number\bigint\mp_rat_numer_ref`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L144)
- [`number\bigint\mp_rat_read_cdecimal`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L145) — Прочитать в `r` число из строки `str` с завершающим нулём в формате `"z.ffff"`, включая знак.
- [`number\bigint\mp_rat_read_cstring`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L146) — Прочитать в `r` число из строки `str` с завершающим нулём в формате `"n/d"`, включая знак.
- [`number\bigint\mp_rat_read_decimal`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L147) — Прочитать в `r` число из строки `str` с завершающим нулём в формате `"z.ffff"`, включая знак.
- [`number\bigint\mp_rat_read_string`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L148) — Прочитать в `r` число из строки `str` с завершающим нулём в формате `"n/d"`, включая знак.
- [`number\bigint\mp_rat_read_ustring`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L149) — Прочитать в `r` число из строки `str` с завершающим нулём: целое `n`, дробь `n/d` или число `z.ffff`; перед числом допустим знак.
- [`number\bigint\mp_rat_set`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L152) — Записать в `r` отношение знаковых `numer` и `denom`.
- [`number\bigint\mp_rat_set_uvalue`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L153) — Записать в `r` отношение беззнаковых `numer` и `denom`.
- [`number\bigint\mp_rat_set_value`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L154) — Записать в `r` отношение знаковых `numer` и `denom`.
- [`number\bigint\mp_rat_string_len`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L156) — Получить минимальное число символов для записи `r` строкой с основанием `radix` и завершающим нулём.
- [`number\bigint\mp_rat_to_decimal`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L159) — Преобразовать `r` в позиционную запись с дробной частью и заданным основанием, записав в выходной буфер не более `limit` байтов.
- [`number\bigint\mp_rat_to_ints`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L160) — Проверить, представимы ли числитель и знаменатель `r` малыми знаковыми целыми; если да, записать их в `num` и `den`.
- [`number\bigint\mp_rat_to_string`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L161) — Преобразовать `r` в строку `"n/d"` с завершающим нулём, записав в `str` не более `limit` байтов; `n` и `d` записываются в заданной системе счисления.
- [`number\bigint\mp_read_radix`](../../docs/core_catalog/catalog/base_libtommath.lmx#L184)
- [`number\bigint\mp_read_signed_bin`](../../docs/core_catalog/catalog/base_libtommath.lmx#L186)
- [`number\bigint\mp_read_unsigned_bin`](../../docs/core_catalog/catalog/base_libtommath.lmx#L187)
- [`number\bigint\mp_set`](../../docs/core_catalog/catalog/base_libtommath.lmx#L200)
- [`number\bigint\mp_set_double`](../../docs/core_catalog/catalog/base_libtommath.lmx#L201)
- [`number\bigint\mp_set_i32`](../../docs/core_catalog/catalog/base_libtommath.lmx#L202)
- [`number\bigint\mp_set_i64`](../../docs/core_catalog/catalog/base_libtommath.lmx#L203)
- [`number\bigint\mp_set_int`](../../docs/core_catalog/catalog/base_libtommath.lmx#L204)
- [`number\bigint\mp_set_l`](../../docs/core_catalog/catalog/base_libtommath.lmx#L205)
- [`number\bigint\mp_set_ll`](../../docs/core_catalog/catalog/base_libtommath.lmx#L206)
- [`number\bigint\mp_set_long`](../../docs/core_catalog/catalog/base_libtommath.lmx#L207)
- [`number\bigint\mp_set_long_long`](../../docs/core_catalog/catalog/base_libtommath.lmx#L208)
- [`number\bigint\mp_set_u32`](../../docs/core_catalog/catalog/base_libtommath.lmx#L209)
- [`number\bigint\mp_set_u64`](../../docs/core_catalog/catalog/base_libtommath.lmx#L210)
- [`number\bigint\mp_set_ul`](../../docs/core_catalog/catalog/base_libtommath.lmx#L211)
- [`number\bigint\mp_set_ull`](../../docs/core_catalog/catalog/base_libtommath.lmx#L212)
- [`number\bigint\mp_to_radix`](../../docs/core_catalog/catalog/base_libtommath.lmx#L231)
- [`number\bigint\mp_to_sbin`](../../docs/core_catalog/catalog/base_libtommath.lmx#L232)
- [`number\bigint\mp_to_signed_bin`](../../docs/core_catalog/catalog/base_libtommath.lmx#L233)
- [`number\bigint\mp_to_signed_bin_n`](../../docs/core_catalog/catalog/base_libtommath.lmx#L234)
- [`number\bigint\mp_to_ubin`](../../docs/core_catalog/catalog/base_libtommath.lmx#L235)
- [`number\bigint\mp_to_unsigned_bin`](../../docs/core_catalog/catalog/base_libtommath.lmx#L236)
- [`number\bigint\mp_to_unsigned_bin_n`](../../docs/core_catalog/catalog/base_libtommath.lmx#L237)
- [`number\bigint\mp_toradix`](../../docs/core_catalog/catalog/base_libtommath.lmx#L243)
- [`number\bigint\mp_toradix_n`](../../docs/core_catalog/catalog/base_libtommath.lmx#L244)
- [`number\bigint\mp_unpack`](../../docs/core_catalog/catalog/base_libtommath.lmx#L247)

<a id="purpose-comparison"></a>
## Сравнение и классификация чисел

- [`number\bigint\MP_SIGN`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L49)
- [`number\bigint\mp_clamp`](../../docs/core_catalog/catalog/base_libtommath.lmx#L70)
- [`number\bigint\mp_cmp`](../../docs/core_catalog/catalog/base_libtommath.lmx#L73)
- [`number\bigint\mp_cmp_d`](../../docs/core_catalog/catalog/base_libtommath.lmx#L74)
- [`number\bigint\mp_cmp_mag`](../../docs/core_catalog/catalog/base_libtommath.lmx#L75)
- [`number\bigint\mp_int_compare`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L58)
- [`number\bigint\mp_int_compare_unsigned`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L59)
- [`number\bigint\mp_int_compare_uvalue`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L60)
- [`number\bigint\mp_int_compare_value`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L61)
- [`number\bigint\mp_int_compare_zero`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L62)
- [`number\bigint\mp_int_is_even`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L86) — Проверить, является ли `z` чётным: остаток от деления на 2 равен 0.
- [`number\bigint\mp_int_is_odd`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L87) — Проверить, является ли `z` нечётным: остаток от деления на 2 равен 1.
- [`number\bigint\mp_int_is_pow2`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L88)
- [`number\bigint\mp_is_square`](../../docs/core_catalog/catalog/base_libtommath.lmx#L138)
- [`number\bigint\mp_iseven`](../../docs/core_catalog/catalog/base_libtommath.lmx#L139)
- [`number\bigint\mp_isodd`](../../docs/core_catalog/catalog/base_libtommath.lmx#L141)
- [`number\bigint\mp_rat_compare`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L123)
- [`number\bigint\mp_rat_compare_unsigned`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L124)
- [`number\bigint\mp_rat_compare_value`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L125)
- [`number\bigint\mp_rat_compare_zero`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L126)
- [`number\bigint\mp_rat_is_integer`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L139) — Проверить, является ли `r` целым числом с каноническим знаменателем 1.
- [`number\bigint\mp_rat_sign`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L155) — Получить знак `r`.
- [`number\bigint\mp_signed_bin_size`](../../docs/core_catalog/catalog/base_libtommath.lmx#L214)
- [`number\bigint\mp_signed_rsh`](../../docs/core_catalog/catalog/base_libtommath.lmx#L215)

<a id="example-capi_c005a5e48cc4df6e"></a>
### Пример: `number\bigint\mp_int_compare_zero`

Сравнение инициализированного целого произвольной точности со значением 42 с нулём.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_numeric_extra_imath\capi_c005a5e48cc4df6e(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `arg_z` | Инициализированный `mp_int` с числовым значением `+42`, например после успешного `mp_int_init_value`. |

Условия примера:

- Пример владеет инициализированным `mpz_t` и очищает его после сравнения с заимствованием. `mp_int` не является простым машинным целым.

В проверке примера ожидается: `1`.

[Пример и проверка результата](../../docs/core_catalog/bindings/numeric_extra_imath.help.lmx)

<a id="purpose-arithmetic"></a>
## Арифметика

- [`number\bigint\mp_abs`](../../docs/core_catalog/catalog/base_libtommath.lmx#L65)
- [`number\bigint\mp_add`](../../docs/core_catalog/catalog/base_libtommath.lmx#L66)
- [`number\bigint\mp_add_d`](../../docs/core_catalog/catalog/base_libtommath.lmx#L67)
- [`number\bigint\mp_addmod`](../../docs/core_catalog/catalog/base_libtommath.lmx#L68)
- [`number\bigint\mp_decr`](../../docs/core_catalog/catalog/base_libtommath.lmx#L80)
- [`number\bigint\mp_div`](../../docs/core_catalog/catalog/base_libtommath.lmx#L81)
- [`number\bigint\mp_div_2`](../../docs/core_catalog/catalog/base_libtommath.lmx#L82)
- [`number\bigint\mp_div_2d`](../../docs/core_catalog/catalog/base_libtommath.lmx#L83)
- [`number\bigint\mp_div_3`](../../docs/core_catalog/catalog/base_libtommath.lmx#L84)
- [`number\bigint\mp_div_d`](../../docs/core_catalog/catalog/base_libtommath.lmx#L85)
- [`number\bigint\mp_incr`](../../docs/core_catalog/catalog/base_libtommath.lmx#L122)
- [`number\bigint\mp_int_abs`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L52) — Записать в `c` модуль `a`.
- [`number\bigint\mp_int_add`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L53) — Записать в `c` сумму `a` и `b`.
- [`number\bigint\mp_int_add_value`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L54) — Записать в `c` сумму `a` и `value`.
- [`number\bigint\mp_int_div`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L66) — Записать в `q` и `r` частное и остаток от `a / b`, так что `a == b*q + r` и `0 <= \|r\| < \|b\|`.
- [`number\bigint\mp_int_div_pow2`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L67) — Записать в `q` и `r` частное и остаток от `a / 2^p2`.
- [`number\bigint\mp_int_div_value`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L68) — Записать в `q` и `*r` частное и остаток от `a / value`.
- [`number\bigint\mp_int_mod`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L90) — Записать в `c` остаток от `a / m`.
- [`number\bigint\mp_int_mod_value`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L91) — Записать в `*r` остаток от `a / value`.
- [`number\bigint\mp_int_mul`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L92) — Записать в `c` произведение `a` и `b`.
- [`number\bigint\mp_int_mul_pow2`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L93) — Записать в `c` произведение `a` и `2^p2`.
- [`number\bigint\mp_int_mul_value`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L94) — Записать в `c` произведение `a` и `value`.
- [`number\bigint\mp_int_multiply_threshold`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L95)
- [`number\bigint\mp_int_neg`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L96) — Записать в `c` значение `a` с противоположным знаком.
- [`number\bigint\mp_int_sqr`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L105) — Записать в `c` квадрат `a`.
- [`number\bigint\mp_int_sub`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L108) — Записать в `c` разность `a` и `b`.
- [`number\bigint\mp_int_sub_value`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L109) — Записать в `c` разность `a` и `value`.
- [`number\bigint\mp_int_zero`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L117) — Установить `z` в ноль.
- [`number\bigint\mp_mod`](../../docs/core_catalog/catalog/base_libtommath.lmx#L150)
- [`number\bigint\mp_mod_2d`](../../docs/core_catalog/catalog/base_libtommath.lmx#L151)
- [`number\bigint\mp_mod_d`](../../docs/core_catalog/catalog/base_libtommath.lmx#L152)
- [`number\bigint\mp_mul`](../../docs/core_catalog/catalog/base_libtommath.lmx#L156)
- [`number\bigint\mp_mul_2`](../../docs/core_catalog/catalog/base_libtommath.lmx#L157)
- [`number\bigint\mp_mul_2d`](../../docs/core_catalog/catalog/base_libtommath.lmx#L158)
- [`number\bigint\mp_mul_d`](../../docs/core_catalog/catalog/base_libtommath.lmx#L159)
- [`number\bigint\mp_mulmod`](../../docs/core_catalog/catalog/base_libtommath.lmx#L160)
- [`number\bigint\mp_neg`](../../docs/core_catalog/catalog/base_libtommath.lmx#L163)
- [`number\bigint\mp_rat_abs`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L118) — Записать в `c` модуль `a`.
- [`number\bigint\mp_rat_add`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L119) — Записать в `c` сумму `a` и `b`.
- [`number\bigint\mp_rat_add_int`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L120) — Записать в `c` сумму `a` и целого `b`.
- [`number\bigint\mp_rat_div`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L132) — Записать в `c` отношение `a / b`, если оно определено.
- [`number\bigint\mp_rat_div_int`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L133) — Записать в `c` отношение `a / b`, если оно определено.
- [`number\bigint\mp_rat_mul`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L140) — Записать в `c` произведение `a` и `b`.
- [`number\bigint\mp_rat_mul_int`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L141) — Записать в `c` произведение `a` и целого `b`.
- [`number\bigint\mp_rat_neg`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L142) — Записать в `c` модуль `a`.
- [`number\bigint\mp_rat_recip`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L150) — Записать в `c` величину, обратную `a`, если она определена.
- [`number\bigint\mp_rat_sub`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L157) — Записать в `c` разность `a` и `b`.
- [`number\bigint\mp_rat_sub_int`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L158) — Записать в `c` разность `a` и целого `b`.
- [`number\bigint\mp_rat_zero`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L162) — Установить `r` в ноль.
- [`number\bigint\mp_sqr`](../../docs/core_catalog/catalog/base_libtommath.lmx#L216)
- [`number\bigint\mp_sub`](../../docs/core_catalog/catalog/base_libtommath.lmx#L220)
- [`number\bigint\mp_sub_d`](../../docs/core_catalog/catalog/base_libtommath.lmx#L221)
- [`number\bigint\mp_submod`](../../docs/core_catalog/catalog/base_libtommath.lmx#L222)
- [`number\bigint\mp_tc_div_2d`](../../docs/core_catalog/catalog/base_libtommath.lmx#L224)
- [`number\bigint\mp_zero`](../../docs/core_catalog/catalog/base_libtommath.lmx#L250)

<a id="purpose-bits"></a>
## Битовые операции и сдвиги

- [`number\bigint\mp_and`](../../docs/core_catalog/catalog/base_libtommath.lmx#L69)
- [`number\bigint\mp_cnt_lsb`](../../docs/core_catalog/catalog/base_libtommath.lmx#L76)
- [`number\bigint\mp_complement`](../../docs/core_catalog/catalog/base_libtommath.lmx#L77)
- [`number\bigint\mp_count_bits`](../../docs/core_catalog/catalog/base_libtommath.lmx#L79)
- [`number\bigint\mp_int_count_bits`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L64)
- [`number\bigint\mp_lshd`](../../docs/core_catalog/catalog/base_libtommath.lmx#L148)
- [`number\bigint\mp_or`](../../docs/core_catalog/catalog/base_libtommath.lmx#L164)
- [`number\bigint\mp_rshd`](../../docs/core_catalog/catalog/base_libtommath.lmx#L198)
- [`number\bigint\mp_tc_and`](../../docs/core_catalog/catalog/base_libtommath.lmx#L223)
- [`number\bigint\mp_tc_or`](../../docs/core_catalog/catalog/base_libtommath.lmx#L225)
- [`number\bigint\mp_tc_xor`](../../docs/core_catalog/catalog/base_libtommath.lmx#L226)
- [`number\bigint\mp_xor`](../../docs/core_catalog/catalog/base_libtommath.lmx#L249)

<a id="purpose-rounding"></a>
## Округление и точность

- [`number\bigint\mp_int_default_precision`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L65) — Задать число разрядов, выделяемых по умолчанию для `mp_int`, создаваемого через `mp_int_init_size()` при `prec == 0`.

<a id="purpose-transcendental"></a>
## Степени, корни и специальные функции

- [`number\bigint\mp_2expt`](../../docs/core_catalog/catalog/base_libtommath.lmx#L64)
- [`number\bigint\mp_expt_d`](../../docs/core_catalog/catalog/base_libtommath.lmx#L92)
- [`number\bigint\mp_expt_d_ex`](../../docs/core_catalog/catalog/base_libtommath.lmx#L93)
- [`number\bigint\mp_expt_n`](../../docs/core_catalog/catalog/base_libtommath.lmx#L94)
- [`number\bigint\mp_expt_u32`](../../docs/core_catalog/catalog/base_libtommath.lmx#L95)
- [`number\bigint\mp_int_expt`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L71) — Записать в `c` значение `a` в степени `b`.
- [`number\bigint\mp_int_expt_full`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L72) — Записать в `c` значение `a` в степени `b`.
- [`number\bigint\mp_int_expt_value`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L73) — Записать в `c` значение `a` в степени `b`.
- [`number\bigint\mp_int_root`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L102) — Вычислить корень степени `b` из `a` методом Ньютона и записать в `c` результат с отсечением дробной части к нулю.
- [`number\bigint\mp_int_sqrt`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L106) — Записать в `c` целую часть квадратного корня из `a`.
- [`number\bigint\mp_log_n`](../../docs/core_catalog/catalog/base_libtommath.lmx#L146)
- [`number\bigint\mp_log_u32`](../../docs/core_catalog/catalog/base_libtommath.lmx#L147)
- [`number\bigint\mp_n_root`](../../docs/core_catalog/catalog/base_libtommath.lmx#L161)
- [`number\bigint\mp_n_root_ex`](../../docs/core_catalog/catalog/base_libtommath.lmx#L162)
- [`number\bigint\mp_rat_expt`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L134) — Записать в `c` значение `a` в степени `b`.
- [`number\bigint\mp_root_n`](../../docs/core_catalog/catalog/base_libtommath.lmx#L196)
- [`number\bigint\mp_root_u32`](../../docs/core_catalog/catalog/base_libtommath.lmx#L197)
- [`number\bigint\mp_sqrt`](../../docs/core_catalog/catalog/base_libtommath.lmx#L218)

<a id="purpose-number-theory"></a>
## Делимость, простые числа и комбинаторика

- [`number\bigint\mp_dr_is_modulus`](../../docs/core_catalog/catalog/base_libtommath.lmx#L86)
- [`number\bigint\mp_dr_reduce`](../../docs/core_catalog/catalog/base_libtommath.lmx#L87)
- [`number\bigint\mp_dr_setup`](../../docs/core_catalog/catalog/base_libtommath.lmx#L88)
- [`number\bigint\mp_exptmod`](../../docs/core_catalog/catalog/base_libtommath.lmx#L96)
- [`number\bigint\mp_exteuclid`](../../docs/core_catalog/catalog/base_libtommath.lmx#L97)
- [`number\bigint\mp_gcd`](../../docs/core_catalog/catalog/base_libtommath.lmx#L102)
- [`number\bigint\mp_int_divisible_value`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L69) — Проверить, делится ли `a` на `v` без остатка.
- [`number\bigint\mp_int_egcd`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L70) — Записать в `c` наибольший общий делитель `a` и `b`, а в `x` и `y` — коэффициенты тождества Безу `gcd(a, b) = ax + by`.
- [`number\bigint\mp_int_exptmod`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L74) — Записать в `c` значение `a` в степени `b` по модулю `m`.
- [`number\bigint\mp_int_exptmod_bvalue`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L75) — Записать в `c` значение `value` в степени `b` по модулю `m`.
- [`number\bigint\mp_int_exptmod_evalue`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L76) — Записать в `c` значение `a` в степени `value` по модулю `m`.
- [`number\bigint\mp_int_exptmod_known`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L77) — Записать в `c` значение `a` в степени `b` по модулю `m`, используя заранее вычисленную константу редукции Барретта `mu`.
- [`number\bigint\mp_int_gcd`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L79) — Записать в `c` наибольший общий делитель `a` и `b`.
- [`number\bigint\mp_int_invmod`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L85) — Записать в `c` мультипликативную обратную величину для `a` по модулю `m`, если она существует.
- [`number\bigint\mp_int_lcm`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L89) — Записать в `c` наименьшее общее кратное `a` и `b`.
- [`number\bigint\mp_int_redux_const`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L101) — Записать в `c` константу редукции Барретта для модуля `m`.
- [`number\bigint\mp_invmod`](../../docs/core_catalog/catalog/base_libtommath.lmx#L137)
- [`number\bigint\mp_jacobi`](../../docs/core_catalog/catalog/base_libtommath.lmx#L143)
- [`number\bigint\mp_kronecker`](../../docs/core_catalog/catalog/base_libtommath.lmx#L144)
- [`number\bigint\mp_lcm`](../../docs/core_catalog/catalog/base_libtommath.lmx#L145)
- [`number\bigint\mp_montgomery_calc_normalization`](../../docs/core_catalog/catalog/base_libtommath.lmx#L153)
- [`number\bigint\mp_montgomery_reduce`](../../docs/core_catalog/catalog/base_libtommath.lmx#L154)
- [`number\bigint\mp_montgomery_setup`](../../docs/core_catalog/catalog/base_libtommath.lmx#L155)
- [`number\bigint\mp_prime_fermat`](../../docs/core_catalog/catalog/base_libtommath.lmx#L167)
- [`number\bigint\mp_prime_frobenius_underwood`](../../docs/core_catalog/catalog/base_libtommath.lmx#L168)
- [`number\bigint\mp_prime_is_divisible`](../../docs/core_catalog/catalog/base_libtommath.lmx#L169)
- [`number\bigint\mp_prime_is_prime`](../../docs/core_catalog/catalog/base_libtommath.lmx#L170)
- [`number\bigint\mp_prime_miller_rabin`](../../docs/core_catalog/catalog/base_libtommath.lmx#L171)
- [`number\bigint\mp_prime_next_prime`](../../docs/core_catalog/catalog/base_libtommath.lmx#L172)
- [`number\bigint\mp_prime_rabin_miller_trials`](../../docs/core_catalog/catalog/base_libtommath.lmx#L173)
- [`number\bigint\mp_prime_rand`](../../docs/core_catalog/catalog/base_libtommath.lmx#L174)
- [`number\bigint\mp_prime_random_ex`](../../docs/core_catalog/catalog/base_libtommath.lmx#L176)
- [`number\bigint\mp_prime_strong_lucas_selfridge`](../../docs/core_catalog/catalog/base_libtommath.lmx#L177)
- [`number\bigint\mp_rat_reduce`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L151) — Сократить дробь `r` на месте и привести к каноническому виду.
- [`number\bigint\mp_reduce`](../../docs/core_catalog/catalog/base_libtommath.lmx#L188)
- [`number\bigint\mp_reduce_2k`](../../docs/core_catalog/catalog/base_libtommath.lmx#L189)
- [`number\bigint\mp_reduce_2k_l`](../../docs/core_catalog/catalog/base_libtommath.lmx#L190)
- [`number\bigint\mp_reduce_2k_setup`](../../docs/core_catalog/catalog/base_libtommath.lmx#L191)
- [`number\bigint\mp_reduce_2k_setup_l`](../../docs/core_catalog/catalog/base_libtommath.lmx#L192)
- [`number\bigint\mp_reduce_is_2k`](../../docs/core_catalog/catalog/base_libtommath.lmx#L193)
- [`number\bigint\mp_reduce_is_2k_l`](../../docs/core_catalog/catalog/base_libtommath.lmx#L194)
- [`number\bigint\mp_reduce_setup`](../../docs/core_catalog/catalog/base_libtommath.lmx#L195)
- [`number\bigint\mp_sqrmod`](../../docs/core_catalog/catalog/base_libtommath.lmx#L217)
- [`number\bigint\mp_sqrtmod_prime`](../../docs/core_catalog/catalog/base_libtommath.lmx#L219)

<a id="example-capi_b86a2b9115a978ef"></a>
### Пример: `number\bigint\mp_prime_rabin_miller_trials`

Чтение рекомендуемого числа проверок Миллера — Рабина для 2048-битного числа.

```lmx
Examples:
    usage:
        int: size 2048
        return: int
        run:
            return: C99Direct_capi_b86a2b9115a978ef\invoke(size := size)
```

В проверке примера ожидается: `6`.

[Пример и проверка результата](../../docs/core_catalog/bindings/base_libtommath.help.lmx)

<a id="purpose-random"></a>
## Случайные числа и распределения

- [`number\bigint\mp_rand`](../../docs/core_catalog/catalog/base_libtommath.lmx#L179)
- [`number\bigint\mp_rand_digit`](../../docs/core_catalog/catalog/base_libtommath.lmx#L180)
- [`number\bigint\mp_rand_source`](../../docs/core_catalog/catalog/base_libtommath.lmx#L181)

<a id="purpose-context"></a>
## Контексты, память и диагностика

- [`number\bigint\MP_ALLOC`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L45)
- [`number\bigint\MP_DIGITS`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L47)
- [`number\bigint\MP_USED`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L50)
- [`number\bigint\mp_clear`](../../docs/core_catalog/catalog/base_libtommath.lmx#L71)
- [`number\bigint\mp_clear_multi`](../../docs/core_catalog/catalog/base_libtommath.lmx#L72)
- [`number\bigint\mp_copy`](../../docs/core_catalog/catalog/base_libtommath.lmx#L78)
- [`number\bigint\mp_exch`](../../docs/core_catalog/catalog/base_libtommath.lmx#L90)
- [`number\bigint\mp_grow`](../../docs/core_catalog/catalog/base_libtommath.lmx#L120)
- [`number\bigint\mp_init`](../../docs/core_catalog/catalog/base_libtommath.lmx#L123)
- [`number\bigint\mp_init_copy`](../../docs/core_catalog/catalog/base_libtommath.lmx#L124)
- [`number\bigint\mp_init_i32`](../../docs/core_catalog/catalog/base_libtommath.lmx#L125)
- [`number\bigint\mp_init_i64`](../../docs/core_catalog/catalog/base_libtommath.lmx#L126)
- [`number\bigint\mp_init_l`](../../docs/core_catalog/catalog/base_libtommath.lmx#L127)
- [`number\bigint\mp_init_ll`](../../docs/core_catalog/catalog/base_libtommath.lmx#L128)
- [`number\bigint\mp_init_multi`](../../docs/core_catalog/catalog/base_libtommath.lmx#L129)
- [`number\bigint\mp_init_set`](../../docs/core_catalog/catalog/base_libtommath.lmx#L130)
- [`number\bigint\mp_init_set_int`](../../docs/core_catalog/catalog/base_libtommath.lmx#L131)
- [`number\bigint\mp_init_size`](../../docs/core_catalog/catalog/base_libtommath.lmx#L132)
- [`number\bigint\mp_init_u32`](../../docs/core_catalog/catalog/base_libtommath.lmx#L133)
- [`number\bigint\mp_init_u64`](../../docs/core_catalog/catalog/base_libtommath.lmx#L134)
- [`number\bigint\mp_init_ul`](../../docs/core_catalog/catalog/base_libtommath.lmx#L135)
- [`number\bigint\mp_init_ull`](../../docs/core_catalog/catalog/base_libtommath.lmx#L136)
- [`number\bigint\mp_int_alloc`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L55) — Выделить в куче новый `mpz_t` с нулевым значением; при ошибке вернуть `NULL`.
- [`number\bigint\mp_int_clear`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L57) — Освободить память, используемую `z`.
- [`number\bigint\mp_int_copy`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L63) — Заменить `c` копией значения `a`.
- [`number\bigint\mp_int_free`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L78) — Освободить память `z` и сам объект `z`.
- [`number\bigint\mp_int_init`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L80) — Инициализировать `z` с точностью в 1 разряд и нулевым значением.
- [`number\bigint\mp_int_init_copy`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L81) — Инициализировать `z` копией уже инициализированного `old`.
- [`number\bigint\mp_int_init_size`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L82) — Инициализировать `z` нулём, выделив не менее `prec` разрядов.
- [`number\bigint\mp_int_init_uvalue`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L83) — Инициализировать `z` указанным беззнаковым `value` с точностью по умолчанию.
- [`number\bigint\mp_int_init_value`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L84) — Инициализировать `z` указанным знаковым `value` с точностью по умолчанию.
- [`number\bigint\mp_int_swap`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L110) — Обменять значения и память `a` и `c`.
- [`number\bigint\mp_radix_size`](../../docs/core_catalog/catalog/base_libtommath.lmx#L178)
- [`number\bigint\mp_rat_alloc`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L121) — Выделить в куче новый `mpq_t` с нулевым значением; при ошибке вернуть `NULL`.
- [`number\bigint\mp_rat_clear`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L122) — Освободить память, используемую `r`.
- [`number\bigint\mp_rat_copy`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L127) — Записать в `c` копию значения `a`.
- [`number\bigint\mp_rat_free`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L135) — Освободить память `r` и сам объект `r`.
- [`number\bigint\mp_rat_init`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L136) — Инициализировать `r` с точностью в 1 разряд и нулевым значением.
- [`number\bigint\mp_rat_init_copy`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L137) — Инициализировать `r` копией уже инициализированного `old`.
- [`number\bigint\mp_rat_init_size`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L138) — Инициализировать `r` нулём, выделив не менее `n_prec` разрядов для числителя и `d_prec` для знаменателя.
- [`number\bigint\mp_sbin_size`](../../docs/core_catalog/catalog/base_libtommath.lmx#L199)
- [`number\bigint\mp_shrink`](../../docs/core_catalog/catalog/base_libtommath.lmx#L213)
- [`number\bigint\mp_ubin_size`](../../docs/core_catalog/catalog/base_libtommath.lmx#L246)
- [`number\bigint\mp_unsigned_bin_size`](../../docs/core_catalog/catalog/base_libtommath.lmx#L248)

[Все группы операторов](../operators.ru.md)
