# Целые произвольной точности

Целые произвольной точности — библиотеки imath и LibTomMath.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `number\bigint`.

Длинные целые и рациональные числа имеют собственное хранилище. Инициализируйте входы и назначение, выполните преобразование или арифметику, затем освободите каждый созданный объект. Размер текстового буфера определяется выбранным основанием записи.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| LibTomMath | [Справка](../../docs/core_catalog/bindings/base_libtommath.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/number.lm2#L1987) | Знаковые целые произвольной точности с явной инициализацией и освобождением. |
| imath | [Справка](../../docs/core_catalog/bindings/numeric_extra_imath.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/number.lm2#L6) | Целая и рациональная арифметика произвольной точности с явной нативной инициализацией и освобождением. |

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


<a id="family-rational"></a>
### Рациональные числа

| Аргументы | Назначение и использование |
| --- | --- |
| `r`, `Q` | Рациональное число с целым числителем и ненулевым знаменателем. |
| `numer`, `denom`, `num`, `den`, `ipart`, `fpart`, `z` | Числитель/знаменатель либо части десятичной записи; getters копируют требуемую часть в `z`, формы `_ref` возвращают адрес внутреннего числа. |
| `str`, `end`, `radix`, `limit` | Текст, позиция окончания разбора, основание записи и вместимость выходного буфера. |
| `prec`, `round` | Число дробных знаков и режим округления при десятичном представлении. |

- [`number\bigint\MP_DENOM_P`](../../docs/core_catalog/bindings/number.lm2#L515)
- [`number\bigint\MP_NUMER_P`](../../docs/core_catalog/bindings/number.lm2#L520)
- [`number\bigint\mp_rat_decimal_len`](../../docs/core_catalog/bindings/number.lm2#L473) — Получить требуемый размер буфера в байтах для преобразования `r` через `mp_rat_to_decimal()` с заданными `radix` и `prec`.
- [`number\bigint\mp_rat_decompose`](../../docs/core_catalog/bindings/number.lm2#L853) — Записать в `ipart` целую часть `r`, а в `fpart` — разность `r - ipart`.
- [`number\bigint\mp_rat_denom`](../../docs/core_catalog/bindings/number.lm2#L887) — Записать в `z` копию знаменателя `r`.
- [`number\bigint\mp_rat_denom_ref`](../../docs/core_catalog/bindings/number.lm2#L806)
- [`number\bigint\mp_rat_numer`](../../docs/core_catalog/bindings/number.lm2#L892) — Записать в `z` копию числителя `r`.
- [`number\bigint\mp_rat_numer_ref`](../../docs/core_catalog/bindings/number.lm2#L826)
- [`number\bigint\mp_rat_read_cdecimal`](../../docs/core_catalog/bindings/number.lm2#L368) — Прочитать в `r` число из строки `str` с завершающим нулём в формате `"z.ffff"`, включая знак.
- [`number\bigint\mp_rat_read_cstring`](../../docs/core_catalog/bindings/number.lm2#L373) — Прочитать в `r` число из строки `str` с завершающим нулём в формате `"n/d"`, включая знак.
- [`number\bigint\mp_rat_read_decimal`](../../docs/core_catalog/bindings/number.lm2#L404) — Прочитать в `r` число из строки `str` с завершающим нулём в формате `"z.ffff"`, включая знак.
- [`number\bigint\mp_rat_read_string`](../../docs/core_catalog/bindings/number.lm2#L409) — Прочитать в `r` число из строки `str` с завершающим нулём в формате `"n/d"`, включая знак.
- [`number\bigint\mp_rat_read_ustring`](../../docs/core_catalog/bindings/number.lm2#L378) — Прочитать в `r` число из строки `str` с завершающим нулём: целое `n`, дробь `n/d` или число `z.ffff`; перед числом допустим знак.
- [`number\bigint\mp_rat_set`](../../docs/core_catalog/bindings/number.lm2#L865) — Записать в `r` отношение знаковых `numer` и `denom`.
- [`number\bigint\mp_rat_set_uvalue`](../../docs/core_catalog/bindings/number.lm2#L320) — Записать в `r` отношение беззнаковых `numer` и `denom`.
- [`number\bigint\mp_rat_set_value`](../../docs/core_catalog/bindings/number.lm2#L103) — Записать в `r` отношение знаковых `numer` и `denom`.
- [`number\bigint\mp_rat_string_len`](../../docs/core_catalog/bindings/number.lm2#L332) — Получить минимальное число символов для записи `r` строкой с основанием `radix` и завершающим нулём.
- [`number\bigint\mp_rat_to_decimal`](../../docs/core_catalog/bindings/number.lm2#L489) — Преобразовать `r` в позиционную запись с дробной частью и заданным основанием, записав в выходной буфер не более `limit` байтов.
- [`number\bigint\mp_rat_to_ints`](../../docs/core_catalog/bindings/number.lm2#L279) — Проверить, представимы ли числитель и знаменатель `r` малыми знаковыми целыми; если да, записать их в `num` и `den`.
- [`number\bigint\mp_rat_to_string`](../../docs/core_catalog/bindings/number.lm2#L435) — Преобразовать `r` в строку `"n/d"` с завершающим нулём, записав в `str` не более `limit` байтов; `n` и `d` записываются в заданной системе счисления.


<a id="family-integers"></a>
### Целые числа

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `z`, `rop`, `op` | Многоточное число: чтение заполняет его, запись/получение малого целого читает. |
| `str`, `buf`, `size`, `maxlen`, `limit`, `written` | Текстовый/двоичный буфер, его вместимость и фактически записанный размер. |
| `radix`, `order`, `endian`, `nails`, `count` | Основание текста либо порядок слов/байтов, пропускаемые старшие биты слова и число слов двоичного представления. |
| `stream` | Поток для чтения или записи текстового представления. |

- [`number\bigint\mp_error_string`](../../docs/core_catalog/bindings/number.lm2#L12)
- [`number\bigint\error_to_string`](../../docs/core_catalog/bindings/number.lm2#L1993)
- [`number\bigint\export`](../../docs/core_catalog/bindings/number.lm2#L2010)
- [`number\bigint\fread`](../../docs/core_catalog/bindings/number.lm2#L2263)
- [`number\bigint\from_sbin`](../../docs/core_catalog/bindings/number.lm2#L2591)
- [`number\bigint\from_ubin`](../../docs/core_catalog/bindings/number.lm2#L2596)
- [`number\bigint\fwrite`](../../docs/core_catalog/bindings/number.lm2#L2268)
- [`number\bigint\get_bit`](../../docs/core_catalog/bindings/number.lm2#L2103)
- [`number\bigint\get_double`](../../docs/core_catalog/bindings/number.lm2#L2929)
- [`number\bigint\get_i32`](../../docs/core_catalog/bindings/number.lm2#L2934)
- [`number\bigint\get_i64`](../../docs/core_catalog/bindings/number.lm2#L2939)
- [`number\bigint\get_int`](../../docs/core_catalog/bindings/number.lm2#L2944)
- [`number\bigint\get_l`](../../docs/core_catalog/bindings/number.lm2#L2949)
- [`number\bigint\get_ll`](../../docs/core_catalog/bindings/number.lm2#L2954)
- [`number\bigint\get_long`](../../docs/core_catalog/bindings/number.lm2#L2959)
- [`number\bigint\get_long_long`](../../docs/core_catalog/bindings/number.lm2#L2964)
- [`number\bigint\get_mag_u32`](../../docs/core_catalog/bindings/number.lm2#L2969)
- [`number\bigint\get_mag_u64`](../../docs/core_catalog/bindings/number.lm2#L2974)
- [`number\bigint\get_mag_ul`](../../docs/core_catalog/bindings/number.lm2#L2979)
- [`number\bigint\get_mag_ull`](../../docs/core_catalog/bindings/number.lm2#L2984)
- [`number\bigint\import`](../../docs/core_catalog/bindings/number.lm2#L2738)
- [`number\bigint\mp_int_binary_len`](../../docs/core_catalog/bindings/number.lm2#L902)
- [`number\bigint\mp_int_read_binary`](../../docs/core_catalog/bindings/number.lm2#L244) — Прочитать из `buf` длиной `len` двоичное число в дополнительном коде и записать в `z`.
- [`number\bigint\mp_int_read_cstring`](../../docs/core_catalog/bindings/number.lm2#L391) — Прочитать в `z` ASCII-цифры с основанием `radix` из строки `str` с завершающим нулём.
- [`number\bigint\mp_int_read_string`](../../docs/core_catalog/bindings/number.lm2#L421) — Прочитать в `z` ASCII-цифры с основанием `radix` из строки `str` с завершающим нулём.
- [`number\bigint\mp_int_read_unsigned`](../../docs/core_catalog/bindings/number.lm2#L249) — Прочитать из `buf` длиной `len` беззнаковое двоичное число и записать в `z`.
- [`number\bigint\mp_int_set_uvalue`](../../docs/core_catalog/bindings/number.lm2#L307) — Записать в `z` заданное беззнаковое `value`.
- [`number\bigint\mp_int_set_value`](../../docs/core_catalog/bindings/number.lm2#L78) — Записать в `z` заданное знаковое `value`.
- [`number\bigint\mp_int_string_len`](../../docs/core_catalog/bindings/number.lm2#L354) — Получить минимальное число символов для записи `z` строкой с основанием `radix` и завершающим нулём.
- [`number\bigint\mp_int_to_binary`](../../docs/core_catalog/bindings/number.lm2#L261) — Преобразовать `z` в двоичное представление в дополнительном коде, записав в `buf` не более `limit` байтов.
- [`number\bigint\mp_int_to_int`](../../docs/core_catalog/bindings/number.lm2#L226)
- [`number\bigint\mp_int_to_string`](../../docs/core_catalog/bindings/number.lm2#L448) — Преобразовать `z` в строку с основанием `radix`, записав в `str` не более `limit` символов, включая завершающий `NUL`.
- [`number\bigint\mp_int_to_uint`](../../docs/core_catalog/bindings/number.lm2#L231)
- [`number\bigint\mp_int_to_unsigned`](../../docs/core_catalog/bindings/number.lm2#L266) — Преобразовать модуль `z` в беззнаковое двоичное представление, записав в `buf` не более `limit` байтов.
- [`number\bigint\mp_int_unsigned_len`](../../docs/core_catalog/bindings/number.lm2#L947)
- [`number\bigint\pack`](../../docs/core_catalog/bindings/number.lm2#L2028)
- [`number\bigint\pack_count`](../../docs/core_catalog/bindings/number.lm2#L2756)
- [`number\bigint\read_radix`](../../docs/core_catalog/bindings/number.lm2#L2541)
- [`number\bigint\read_signed_bin`](../../docs/core_catalog/bindings/number.lm2#L2524)
- [`number\bigint\read_unsigned_bin`](../../docs/core_catalog/bindings/number.lm2#L2529)
- [`number\bigint\set`](../../docs/core_catalog/bindings/number.lm2#L2350)
- [`number\bigint\set_double`](../../docs/core_catalog/bindings/number.lm2#L2057)
- [`number\bigint\set_i32`](../../docs/core_catalog/bindings/number.lm2#L2074)
- [`number\bigint\set_i64`](../../docs/core_catalog/bindings/number.lm2#L2091)
- [`number\bigint\set_int`](../../docs/core_catalog/bindings/number.lm2#L2865)
- [`number\bigint\set_l`](../../docs/core_catalog/bindings/number.lm2#L2328)
- [`number\bigint\set_ll`](../../docs/core_catalog/bindings/number.lm2#L2311)
- [`number\bigint\set_long`](../../docs/core_catalog/bindings/number.lm2#L2870)
- [`number\bigint\set_long_long`](../../docs/core_catalog/bindings/number.lm2#L2838)
- [`number\bigint\set_u32`](../../docs/core_catalog/bindings/number.lm2#L2773)
- [`number\bigint\set_u64`](../../docs/core_catalog/bindings/number.lm2#L2821)
- [`number\bigint\set_ul`](../../docs/core_catalog/bindings/number.lm2#L2875)
- [`number\bigint\set_ull`](../../docs/core_catalog/bindings/number.lm2#L2843)
- [`number\bigint\to_radix`](../../docs/core_catalog/bindings/number.lm2#L2630)
- [`number\bigint\to_sbin`](../../docs/core_catalog/bindings/number.lm2#L2610)
- [`number\bigint\to_signed_bin`](../../docs/core_catalog/bindings/number.lm2#L2452)
- [`number\bigint\to_signed_bin_n`](../../docs/core_catalog/bindings/number.lm2#L2573)
- [`number\bigint\to_ubin`](../../docs/core_catalog/bindings/number.lm2#L2615)
- [`number\bigint\to_unsigned_bin`](../../docs/core_catalog/bindings/number.lm2#L2457)
- [`number\bigint\to_unsigned_bin_n`](../../docs/core_catalog/bindings/number.lm2#L2578)
- [`number\bigint\toradix`](../../docs/core_catalog/bindings/number.lm2#L2546)
- [`number\bigint\toradix_n`](../../docs/core_catalog/bindings/number.lm2#L2560)
- [`number\bigint\unpack`](../../docs/core_catalog/bindings/number.lm2#L2743)


<a id="purpose-comparison"></a>
## Сравнение и классификация чисел

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b`, `z`, `Z`, `r` | Сравниваемые целые/рациональные значения; одно значение для предиката. |
| `uv`, `v`, `n`, `d` | Малое целое либо числитель/знаменатель для сравнения с рациональным числом. |
| `ret` | Место для результата проверки в формах с отдельным выходом. |

- [`number\bigint\MP_SIGN`](../../docs/core_catalog/bindings/number.lm2#L540)
- [`number\bigint\clamp`](../../docs/core_catalog/bindings/number.lm2#L2899)
- [`number\bigint\cmp`](../../docs/core_catalog/bindings/number.lm2#L3060)
- [`number\bigint\cmp_d`](../../docs/core_catalog/bindings/number.lm2#L2340)
- [`number\bigint\cmp_mag`](../../docs/core_catalog/bindings/number.lm2#L3065)
- [`number\bigint\mp_int_compare`](../../docs/core_catalog/bindings/number.lm2#L556)
- [`number\bigint\mp_int_compare_unsigned`](../../docs/core_catalog/bindings/number.lm2#L561)
- [`number\bigint\mp_int_compare_uvalue`](../../docs/core_catalog/bindings/number.lm2#L291)
- [`number\bigint\mp_int_compare_value`](../../docs/core_catalog/bindings/number.lm2#L62)
- [`number\bigint\mp_int_compare_zero`](../../docs/core_catalog/bindings/number.lm2#L912)
- [`number\bigint\mp_int_is_even`](../../docs/core_catalog/bindings/number.lm2#L932) — Проверить, является ли `z` чётным: остаток от деления на 2 равен 0.
- [`number\bigint\mp_int_is_odd`](../../docs/core_catalog/bindings/number.lm2#L937) — Проверить, является ли `z` нечётным: остаток от деления на 2 равен 1.
- [`number\bigint\mp_int_is_pow2`](../../docs/core_catalog/bindings/number.lm2#L942)
- [`number\bigint\is_square`](../../docs/core_catalog/bindings/number.lm2#L2500)
- [`number\bigint\iseven`](../../docs/core_catalog/bindings/number.lm2#L2999)
- [`number\bigint\isodd`](../../docs/core_catalog/bindings/number.lm2#L3004)
- [`number\bigint\mp_rat_compare`](../../docs/core_catalog/bindings/number.lm2#L566)
- [`number\bigint\mp_rat_compare_unsigned`](../../docs/core_catalog/bindings/number.lm2#L571)
- [`number\bigint\mp_rat_compare_value`](../../docs/core_catalog/bindings/number.lm2#L91)
- [`number\bigint\mp_rat_compare_zero`](../../docs/core_catalog/bindings/number.lm2#L801)
- [`number\bigint\mp_rat_is_integer`](../../docs/core_catalog/bindings/number.lm2#L821) — Проверить, является ли `r` целым числом с каноническим знаменателем 1.
- [`number\bigint\mp_rat_sign`](../../docs/core_catalog/bindings/number.lm2#L836) — Получить знак `r`.
- [`number\bigint\signed_bin_size`](../../docs/core_catalog/bindings/number.lm2#L3029)
- [`number\bigint\signed_rsh`](../../docs/core_catalog/bindings/number.lm2#L2221)

<a id="example-capi_c005a5e48cc4df6e"></a>
### Пример: `number\bigint\mp_int_compare_zero`

Сравнение инициализированного целого произвольной точности со значением 42 с нулём.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: number\bigint\imath\prepared\mp_int_compare_zero(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `arg_z` | Инициализированный `mp_int` с числовым значением `+42`, например после успешного `mp_int_init_value`. |

Условия примера:

- Пример владеет инициализированным `mpz_t` и очищает его после сравнения с заимствованием. `mp_int` не является простым машинным целым.

В проверке примера ожидается: `1`.

[Пример на LMX](../../docs/core_catalog/bindings/numeric_extra_imath.help.lmx#L46) · [Тест на LMX](../../docs/core_catalog/bindings/numeric_extra_imath.help.lmx#L62)


<a id="purpose-arithmetic"></a>
## Арифметика

Целочисленные операции возвращают целый результат или пару частного и остатка. Рациональные операции работают с числителем и знаменателем; их назначение имеет соответствующий рациональный тип.


<a id="family-integers-2"></a>
### Целые числа

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b`, `z` | Входные многоточные числа; операции `set`, `read`, `zero` изменяют указанное число. |
| `c`, `q`, `r` | Обычное назначение `c`; деление отдельно записывает частное `q` и остаток `r`. |
| `value`, `p2` | Малое целое значение либо степень двойки для смешанной арифметики. |

- [`number\bigint\abs`](../../docs/core_catalog/bindings/number.lm2#L3055)
- [`number\bigint\add`](../../docs/core_catalog/bindings/number.lm2#L3141)
- [`number\bigint\add_d`](../../docs/core_catalog/bindings/number.lm2#L2363)
- [`number\bigint\addmod`](../../docs/core_catalog/bindings/number.lm2#L3219)
- [`number\bigint\decr`](../../docs/core_catalog/bindings/number.lm2#L2919)
- [`number\bigint\div`](../../docs/core_catalog/bindings/number.lm2#L3224)
- [`number\bigint\div_2`](../../docs/core_catalog/bindings/number.lm2#L3080)
- [`number\bigint\div_2d`](../../docs/core_catalog/bindings/number.lm2#L2294)
- [`number\bigint\div_3`](../../docs/core_catalog/bindings/number.lm2#L2697)
- [`number\bigint\div_d`](../../docs/core_catalog/bindings/number.lm2#L2429)
- [`number\bigint\incr`](../../docs/core_catalog/bindings/number.lm2#L2989)
- [`number\bigint\mp_int_abs`](../../docs/core_catalog/bindings/number.lm2#L713) — Записать в `c` модуль `a`.
- [`number\bigint\mp_int_add`](../../docs/core_catalog/bindings/number.lm2#L583) — Записать в `c` сумму `a` и `b`.
- [`number\bigint\mp_int_add_value`](../../docs/core_catalog/bindings/number.lm2#L191) — Записать в `c` сумму `a` и `value`.
- [`number\bigint\mp_int_div`](../../docs/core_catalog/bindings/number.lm2#L702) — Записать в `q` и `r` частное и остаток от `a / b`, так что `a == b*q + r` и `0 <= \|r\| < \|b\|`.
- [`number\bigint\mp_int_div_pow2`](../../docs/core_catalog/bindings/number.lm2#L131) — Записать в `q` и `r` частное и остаток от `a / 2^p2`.
- [`number\bigint\mp_int_div_value`](../../docs/core_catalog/bindings/number.lm2#L117) — Записать в `q` и `*r` частное и остаток от `a / value`.
- [`number\bigint\mp_int_mod`](../../docs/core_catalog/bindings/number.lm2#L775) — Записать в `c` остаток от `a / m`.
- [`number\bigint\mp_int_mod_value`](../../docs/core_catalog/bindings/number.lm2#L214) — Записать в `*r` остаток от `a / value`.
- [`number\bigint\mp_int_mul`](../../docs/core_catalog/bindings/number.lm2#L603) — Записать в `c` произведение `a` и `b`.
- [`number\bigint\mp_int_mul_pow2`](../../docs/core_catalog/bindings/number.lm2#L179) — Записать в `c` произведение `a` и `2^p2`.
- [`number\bigint\mp_int_mul_value`](../../docs/core_catalog/bindings/number.lm2#L196) — Записать в `c` произведение `a` и `value`.
- [`number\bigint\mp_int_multiply_threshold`](../../docs/core_catalog/bindings/number.lm2#L979)
- [`number\bigint\mp_int_neg`](../../docs/core_catalog/bindings/number.lm2#L723) — Записать в `c` значение `a` с противоположным знаком.
- [`number\bigint\mp_int_sqr`](../../docs/core_catalog/bindings/number.lm2#L728) — Записать в `c` квадрат `a`.
- [`number\bigint\mp_int_sub`](../../docs/core_catalog/bindings/number.lm2#L608) — Записать в `c` разность `a` и `b`.
- [`number\bigint\mp_int_sub_value`](../../docs/core_catalog/bindings/number.lm2#L201) — Записать в `c` разность `a` и `value`.
- [`number\bigint\mp_int_zero`](../../docs/core_catalog/bindings/number.lm2#L952) — Установить `z` в ноль.
- [`number\bigint\mod`](../../docs/core_catalog/bindings/number.lm2#L3166)
- [`number\bigint\mod_2d`](../../docs/core_catalog/bindings/number.lm2#L2206)
- [`number\bigint\mod_d`](../../docs/core_catalog/bindings/number.lm2#L2396)
- [`number\bigint\mul`](../../docs/core_catalog/bindings/number.lm2#L3171)
- [`number\bigint\mul_2`](../../docs/core_catalog/bindings/number.lm2#L3100)
- [`number\bigint\mul_2d`](../../docs/core_catalog/bindings/number.lm2#L2211)
- [`number\bigint\mul_d`](../../docs/core_catalog/bindings/number.lm2#L2373)
- [`number\bigint\mulmod`](../../docs/core_catalog/bindings/number.lm2#L3229)
- [`number\bigint\neg`](../../docs/core_catalog/bindings/number.lm2#L3105)
- [`number\bigint\sqr`](../../docs/core_catalog/bindings/number.lm2#L3115)
- [`number\bigint\sub`](../../docs/core_catalog/bindings/number.lm2#L3186)
- [`number\bigint\sub_d`](../../docs/core_catalog/bindings/number.lm2#L2383)
- [`number\bigint\submod`](../../docs/core_catalog/bindings/number.lm2#L3234)
- [`number\bigint\tc_div_2d`](../../docs/core_catalog/bindings/number.lm2#L2226)
- [`number\bigint\zero`](../../docs/core_catalog/bindings/number.lm2#L3044)


<a id="family-rational-2"></a>
### Рациональные числа

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b` | Входные рациональные числа; в формах `_int` второй операнд — целое число. |
| `c`, `r` | Результат арифметики; `reduce` сокращает `r` на месте. |

- [`number\bigint\mp_rat_abs`](../../docs/core_catalog/bindings/number.lm2#L743) — Записать в `c` модуль `a`.
- [`number\bigint\mp_rat_add`](../../docs/core_catalog/bindings/number.lm2#L613) — Записать в `c` сумму `a` и `b`.
- [`number\bigint\mp_rat_add_int`](../../docs/core_catalog/bindings/number.lm2#L618) — Записать в `c` сумму `a` и целого `b`.
- [`number\bigint\mp_rat_div`](../../docs/core_catalog/bindings/number.lm2#L623) — Записать в `c` отношение `a / b`, если оно определено.
- [`number\bigint\mp_rat_div_int`](../../docs/core_catalog/bindings/number.lm2#L628) — Записать в `c` отношение `a / b`, если оно определено.
- [`number\bigint\mp_rat_mul`](../../docs/core_catalog/bindings/number.lm2#L633) — Записать в `c` произведение `a` и `b`.
- [`number\bigint\mp_rat_mul_int`](../../docs/core_catalog/bindings/number.lm2#L638) — Записать в `c` произведение `a` и целого `b`.
- [`number\bigint\mp_rat_neg`](../../docs/core_catalog/bindings/number.lm2#L753) — Записать в `c` модуль `a`.
- [`number\bigint\mp_rat_recip`](../../docs/core_catalog/bindings/number.lm2#L758) — Записать в `c` величину, обратную `a`, если она определена.
- [`number\bigint\mp_rat_sub`](../../docs/core_catalog/bindings/number.lm2#L643) — Записать в `c` разность `a` и `b`.
- [`number\bigint\mp_rat_sub_int`](../../docs/core_catalog/bindings/number.lm2#L648) — Записать в `c` разность `a` и целого `b`.
- [`number\bigint\mp_rat_zero`](../../docs/core_catalog/bindings/number.lm2#L841) — Установить `r` в ноль.


<a id="purpose-bits"></a>
## Битовые операции и сдвиги

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b` | Целые операнды логической операции; в shift-формах `b` задаёт число битов. |
| `c`, `z` | Место для результата; операции без отдельного назначения меняют переданное число. |

- [`number\bigint\and`](../../docs/core_catalog/bindings/number.lm2#L3146)
- [`number\bigint\cnt_lsb`](../../docs/core_catalog/bindings/number.lm2#L2909)
- [`number\bigint\complement`](../../docs/core_catalog/bindings/number.lm2#L3070)
- [`number\bigint\count_bits`](../../docs/core_catalog/bindings/number.lm2#L2914)
- [`number\bigint\mp_int_count_bits`](../../docs/core_catalog/bindings/number.lm2#L917)
- [`number\bigint\lshd`](../../docs/core_catalog/bindings/number.lm2#L2108)
- [`number\bigint\or`](../../docs/core_catalog/bindings/number.lm2#L3176)
- [`number\bigint\rshd`](../../docs/core_catalog/bindings/number.lm2#L2118)
- [`number\bigint\tc_and`](../../docs/core_catalog/bindings/number.lm2#L3191)
- [`number\bigint\tc_or`](../../docs/core_catalog/bindings/number.lm2#L3196)
- [`number\bigint\tc_xor`](../../docs/core_catalog/bindings/number.lm2#L3201)
- [`number\bigint\xor`](../../docs/core_catalog/bindings/number.lm2#L3206)

<a id="purpose-rounding"></a>
## Округление и точность

**Аргументы:** `ndigits` — Число машинных цифр, задающее стандартную вместимость вновь создаваемых чисел imath.

- [`number\bigint\mp_int_default_precision`](../../docs/core_catalog/bindings/number.lm2#L974) — Задать число разрядов, выделяемых по умолчанию для `mp_int`, создаваемого через `mp_int_init_size()` при `prec == 0`.

<a id="purpose-transcendental"></a>
## Степени, корни и специальные функции

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b`, `base` | Основание и показатель степени либо степень извлекаемого корня. |
| `c`, `ret` | Место для результата. |
| `fast` | Выбор ускоренного алгоритма в форме, принимающей этот параметр. |

- [`number\bigint\op_2expt`](../../docs/core_catalog/bindings/number.lm2#L2113)
- [`number\bigint\expt_d`](../../docs/core_catalog/bindings/number.lm2#L2368)
- [`number\bigint\expt_d_ex`](../../docs/core_catalog/bindings/number.lm2#L2410)
- [`number\bigint\expt_n`](../../docs/core_catalog/bindings/number.lm2#L2201)
- [`number\bigint\expt_u32`](../../docs/core_catalog/bindings/number.lm2#L2786)
- [`number\bigint\mp_int_expt`](../../docs/core_catalog/bindings/number.lm2#L157) — Записать в `c` значение `a` в степени `b`.
- [`number\bigint\mp_int_expt_full`](../../docs/core_catalog/bindings/number.lm2#L588) — Записать в `c` значение `a` в степени `b`.
- [`number\bigint\mp_int_expt_value`](../../docs/core_catalog/bindings/number.lm2#L25) — Записать в `c` значение `a` в степени `b`.
- [`number\bigint\mp_int_root`](../../docs/core_catalog/bindings/number.lm2#L162) — Вычислить корень степени `b` из `a` методом Ньютона и записать в `c` результат с отсечением дробной части к нулю.
- [`number\bigint\mp_int_sqrt`](../../docs/core_catalog/bindings/number.lm2#L733) — Записать в `c` целую часть квадратного корня из `a`.
- [`number\bigint\log_n`](../../docs/core_catalog/bindings/number.lm2#L2239)
- [`number\bigint\log_u32`](../../docs/core_catalog/bindings/number.lm2#L2804)
- [`number\bigint\n_root`](../../docs/core_catalog/bindings/number.lm2#L2378)
- [`number\bigint\n_root_ex`](../../docs/core_catalog/bindings/number.lm2#L2415)
- [`number\bigint\mp_rat_expt`](../../docs/core_catalog/bindings/number.lm2#L167) — Записать в `c` значение `a` в степени `b`.
- [`number\bigint\root_n`](../../docs/core_catalog/bindings/number.lm2#L2216)
- [`number\bigint\root_u32`](../../docs/core_catalog/bindings/number.lm2#L2791)
- [`number\bigint\sqrt`](../../docs/core_catalog/bindings/number.lm2#L3268)

<a id="purpose-number-theory"></a>
## Делимость, простые числа и комбинаторика

Здесь находятся НОД, обратные элементы и арифметика по модулю, проверка простоты и выбор параметров вероятностных проверок. Модуль и число раундов передаются явно там, где этого требует метод.


<a id="family-integers-3"></a>
### Целые числа

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b`, `n`, `m` | Целые операнды; `n`/`m` в modular-операциях задают модуль. |
| `c`, `d`, `result`, `x` | Места для вычисленного числа, дополнительных коэффициентов либо результата проверки простоты согласно функции. |
| `t`, `size`, `flags` | Число раундов проверки простоты, требуемая разрядность и свойства генерируемого простого числа. |
| `mu`, `rho` | Заранее подготовленные коэффициенты редукции Barrett/Montgomery. |

- [`number\bigint\dr_is_modulus`](../../docs/core_catalog/bindings/number.lm2#L2924)
- [`number\bigint\dr_reduce`](../../docs/core_catalog/bindings/number.lm2#L2655)
- [`number\bigint\dr_setup`](../../docs/core_catalog/bindings/number.lm2#L2468)
- [`number\bigint\exptmod`](../../docs/core_catalog/bindings/number.lm2#L2889)
- [`number\bigint\exteuclid`](../../docs/core_catalog/bindings/number.lm2#L3129)
- [`number\bigint\gcd`](../../docs/core_catalog/bindings/number.lm2#L3151)
- [`number\bigint\mp_int_divisible_value`](../../docs/core_catalog/bindings/number.lm2#L51) — Проверить, делится ли `a` на `v` без остатка.
- [`number\bigint\mp_int_egcd`](../../docs/core_catalog/bindings/number.lm2#L662) — Записать в `c` наибольший общий делитель `a` и `b`, а в `x` и `y` — коэффициенты тождества Безу `gcd(a, b) = ax + by`.
- [`number\bigint\mp_int_exptmod`](../../docs/core_catalog/bindings/number.lm2#L675) — Записать в `c` значение `a` в степени `b` по модулю `m`.
- [`number\bigint\mp_int_exptmod_bvalue`](../../docs/core_catalog/bindings/number.lm2#L39) — Записать в `c` значение `value` в степени `b` по модулю `m`.
- [`number\bigint\mp_int_exptmod_evalue`](../../docs/core_catalog/bindings/number.lm2#L144) — Записать в `c` значение `a` в степени `value` по модулю `m`.
- [`number\bigint\mp_int_exptmod_known`](../../docs/core_catalog/bindings/number.lm2#L689) — Записать в `c` значение `a` в степени `b` по модулю `m`, используя заранее вычисленную константу редукции Барретта `mu`.
- [`number\bigint\mp_int_gcd`](../../docs/core_catalog/bindings/number.lm2#L593) — Записать в `c` наибольший общий делитель `a` и `b`.
- [`number\bigint\mp_int_invmod`](../../docs/core_catalog/bindings/number.lm2#L770) — Записать в `c` мультипликативную обратную величину для `a` по модулю `m`, если она существует.
- [`number\bigint\mp_int_lcm`](../../docs/core_catalog/bindings/number.lm2#L598) — Записать в `c` наименьшее общее кратное `a` и `b`.
- [`number\bigint\mp_int_redux_const`](../../docs/core_catalog/bindings/number.lm2#L786) — Записать в `c` константу редукции Барретта для модуля `m`.
- [`number\bigint\invmod`](../../docs/core_catalog/bindings/number.lm2#L3156)
- [`number\bigint\jacobi`](../../docs/core_catalog/bindings/number.lm2#L2709)
- [`number\bigint\kronecker`](../../docs/core_catalog/bindings/number.lm2#L2721)
- [`number\bigint\lcm`](../../docs/core_catalog/bindings/number.lm2#L3161)
- [`number\bigint\montgomery_calc_normalization`](../../docs/core_catalog/bindings/number.lm2#L3095)
- [`number\bigint\montgomery_reduce`](../../docs/core_catalog/bindings/number.lm2#L2667)
- [`number\bigint\montgomery_setup`](../../docs/core_catalog/bindings/number.lm2#L2511)
- [`number\bigint\prime_fermat`](../../docs/core_catalog/bindings/number.lm2#L2680)
- [`number\bigint\prime_frobenius_underwood`](../../docs/core_catalog/bindings/number.lm2#L2441)
- [`number\bigint\prime_is_divisible`](../../docs/core_catalog/bindings/number.lm2#L2484)
- [`number\bigint\prime_is_prime`](../../docs/core_catalog/bindings/number.lm2#L2280)
- [`number\bigint\prime_miller_rabin`](../../docs/core_catalog/bindings/number.lm2#L2685)
- [`number\bigint\prime_next_prime`](../../docs/core_catalog/bindings/number.lm2#L2158)
- [`number\bigint\prime_rabin_miller_trials`](../../docs/core_catalog/bindings/number.lm2#L3324)
- [`number\bigint\prime_rand`](../../docs/core_catalog/bindings/number.lm2#L2172)
- [`number\bigint\prime_random_ex`](../../docs/core_catalog/bindings/number.lm2#L2188)
- [`number\bigint\prime_strong_lucas_selfridge`](../../docs/core_catalog/bindings/number.lm2#L2489)
- [`number\bigint\reduce`](../../docs/core_catalog/bindings/number.lm2#L3292)
- [`number\bigint\reduce_2k`](../../docs/core_catalog/bindings/number.lm2#L2643)
- [`number\bigint\reduce_2k_l`](../../docs/core_catalog/bindings/number.lm2#L3257)
- [`number\bigint\reduce_2k_setup`](../../docs/core_catalog/bindings/number.lm2#L2473)
- [`number\bigint\reduce_2k_setup_l`](../../docs/core_catalog/bindings/number.lm2#L3245)
- [`number\bigint\reduce_is_2k`](../../docs/core_catalog/bindings/number.lm2#L3009)
- [`number\bigint\reduce_is_2k_l`](../../docs/core_catalog/bindings/number.lm2#L3014)
- [`number\bigint\reduce_setup`](../../docs/core_catalog/bindings/number.lm2#L3110)
- [`number\bigint\sqrmod`](../../docs/core_catalog/bindings/number.lm2#L3181)
- [`number\bigint\sqrtmod_prime`](../../docs/core_catalog/bindings/number.lm2#L3280)

<a id="example-capi_b86a2b9115a978ef"></a>
#### Пример: `number\bigint\prime_rabin_miller_trials`

Чтение рекомендуемого числа проверок Миллера — Рабина для 2048-битного числа.

```lmx
Examples:
    usage:
        int: size 2048
        return: int
        run:
            return: number\bigint\prime_rabin_miller_trials(size := size)
```

В CODE этот пример можно вызвать с конкретными аргументами:

```lmx
C99Help_base_libtommath\Examples\usage\run(2048)
```

Результаты по порядку: `6`.


В проверке примера ожидается: `6`.

[Пример на LMX](../../docs/core_catalog/bindings/base_libtommath.help.lmx#L45) · [Тест на LMX](../../docs/core_catalog/bindings/base_libtommath.help.lmx#L59)


<a id="family-rational-3"></a>
### Рациональные числа

**Аргументы:** `r` — Рациональное число, сокращаемое на месте до канонической формы.

- [`number\bigint\mp_rat_reduce`](../../docs/core_catalog/bindings/number.lm2#L831) — Сократить дробь `r` на месте и привести к каноническому виду.


<a id="purpose-random"></a>
## Случайные числа и распределения

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `digits` | Назначение для случайного целого и число машинных цифр результата. |
| `r`, `source` | Объект/функция источника случайных данных, выбираемые конкретной формой. |

- [`number\bigint\rand`](../../docs/core_catalog/bindings/number.lm2#L2129)
- [`number\bigint\rand_digit`](../../docs/core_catalog/bindings/number.lm2#L3314)
- [`number\bigint\rand_source`](../../docs/core_catalog/bindings/number.lm2#L3303)

<a id="purpose-context"></a>
## Контексты, память и диагностика


<a id="family-integers-4"></a>
### Целые числа

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `z`, `Z`, `mp` | Объект числа для инициализации, изменения или освобождения. |
| `old`, `b`, `c` | Источник копирования либо второе число при обмене; swap меняет оба объекта. |
| `size`, `prec` | Резервируемая вместимость в машинных цифрах, а не десятичных знаках. |
| `value`, `uvalue` | Начальное знаковое либо беззнаковое малое целое. |

- [`number\bigint\MP_ALLOC`](../../docs/core_catalog/bindings/number.lm2#L530)
- [`number\bigint\MP_DIGITS`](../../docs/core_catalog/bindings/number.lm2#L535)
- [`number\bigint\MP_USED`](../../docs/core_catalog/bindings/number.lm2#L545)
- [`number\bigint\clear`](../../docs/core_catalog/bindings/number.lm2#L2904)
- [`number\bigint\clear_multi`](../../docs/core_catalog/bindings/number.lm2#L2040)
- [`number\bigint\copy`](../../docs/core_catalog/bindings/number.lm2#L3075)
- [`number\bigint\exch`](../../docs/core_catalog/bindings/number.lm2#L3085)
- [`number\bigint\grow`](../../docs/core_catalog/bindings/number.lm2#L2140)
- [`number\bigint\init`](../../docs/core_catalog/bindings/number.lm2#L2994)
- [`number\bigint\init_copy`](../../docs/core_catalog/bindings/number.lm2#L3090)
- [`number\bigint\init_i32`](../../docs/core_catalog/bindings/number.lm2#L2069)
- [`number\bigint\init_i64`](../../docs/core_catalog/bindings/number.lm2#L2086)
- [`number\bigint\init_l`](../../docs/core_catalog/bindings/number.lm2#L2323)
- [`number\bigint\init_ll`](../../docs/core_catalog/bindings/number.lm2#L2306)
- [`number\bigint\init_multi`](../../docs/core_catalog/bindings/number.lm2#L2045)
- [`number\bigint\init_set`](../../docs/core_catalog/bindings/number.lm2#L2345)
- [`number\bigint\init_set_int`](../../docs/core_catalog/bindings/number.lm2#L2855)
- [`number\bigint\init_size`](../../docs/core_catalog/bindings/number.lm2#L2145)
- [`number\bigint\init_u32`](../../docs/core_catalog/bindings/number.lm2#L2768)
- [`number\bigint\init_u64`](../../docs/core_catalog/bindings/number.lm2#L2816)
- [`number\bigint\init_ul`](../../docs/core_catalog/bindings/number.lm2#L2860)
- [`number\bigint\init_ull`](../../docs/core_catalog/bindings/number.lm2#L2833)
- [`number\bigint\mp_int_alloc`](../../docs/core_catalog/bindings/number.lm2#L499) — Выделить в куче новый `mpz_t` с нулевым значением; при ошибке вернуть `NULL`.
- [`number\bigint\mp_int_clear`](../../docs/core_catalog/bindings/number.lm2#L907) — Освободить память, используемую `z`.
- [`number\bigint\mp_int_copy`](../../docs/core_catalog/bindings/number.lm2#L718) — Заменить `c` копией значения `a`.
- [`number\bigint\mp_int_free`](../../docs/core_catalog/bindings/number.lm2#L922) — Освободить память `z` и сам объект `z`.
- [`number\bigint\mp_int_init`](../../docs/core_catalog/bindings/number.lm2#L927) — Инициализировать `z` с точностью в 1 разряд и нулевым значением.
- [`number\bigint\mp_int_init_copy`](../../docs/core_catalog/bindings/number.lm2#L963) — Инициализировать `z` копией уже инициализированного `old`.
- [`number\bigint\mp_int_init_size`](../../docs/core_catalog/bindings/number.lm2#L343) — Инициализировать `z` нулём, выделив не менее `prec` разрядов.
- [`number\bigint\mp_int_init_uvalue`](../../docs/core_catalog/bindings/number.lm2#L302) — Инициализировать `z` указанным беззнаковым `value` с точностью по умолчанию.
- [`number\bigint\mp_int_init_value`](../../docs/core_catalog/bindings/number.lm2#L73) — Инициализировать `z` указанным знаковым `value` с точностью по умолчанию.
- [`number\bigint\mp_int_swap`](../../docs/core_catalog/bindings/number.lm2#L738) — Обменять значения и память `a` и `c`.
- [`number\bigint\radix_size`](../../docs/core_catalog/bindings/number.lm2#L2251)
- [`number\bigint\sbin_size`](../../docs/core_catalog/bindings/number.lm2#L3019)
- [`number\bigint\shrink`](../../docs/core_catalog/bindings/number.lm2#L3024)
- [`number\bigint\ubin_size`](../../docs/core_catalog/bindings/number.lm2#L3034)
- [`number\bigint\unsigned_bin_size`](../../docs/core_catalog/bindings/number.lm2#L3039)


<a id="family-rational-4"></a>
### Рациональные числа

| Аргументы | Назначение и использование |
| --- | --- |
| `r`, `a`, `c`, `old` | Рациональное число для управления памятью, источник копирования или два обмениваемых объекта. |
| `n_prec`, `d_prec` | Резервируемое число машинных цифр числителя и знаменателя. |

- [`number\bigint\mp_rat_alloc`](../../docs/core_catalog/bindings/number.lm2#L504) — Выделить в куче новый `mpq_t` с нулевым значением; при ошибке вернуть `NULL`.
- [`number\bigint\mp_rat_clear`](../../docs/core_catalog/bindings/number.lm2#L796) — Освободить память, используемую `r`.
- [`number\bigint\mp_rat_copy`](../../docs/core_catalog/bindings/number.lm2#L748) — Записать в `c` копию значения `a`.
- [`number\bigint\mp_rat_free`](../../docs/core_catalog/bindings/number.lm2#L811) — Освободить память `r` и сам объект `r`.
- [`number\bigint\mp_rat_init`](../../docs/core_catalog/bindings/number.lm2#L816) — Инициализировать `r` с точностью в 1 разряд и нулевым значением.
- [`number\bigint\mp_rat_init_copy`](../../docs/core_catalog/bindings/number.lm2#L876) — Инициализировать `r` копией уже инициализированного `old`.
- [`number\bigint\mp_rat_init_size`](../../docs/core_catalog/bindings/number.lm2#L461) — Инициализировать `r` нулём, выделив не менее `n_prec` разрядов для числителя и `d_prec` для знаменателя.


[Все группы операторов](../operators.ru.md)
