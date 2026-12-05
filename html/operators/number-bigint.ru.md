# Целые произвольной точности

Целые произвольной точности — библиотеки imath и LibTomMath.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `number\bigint`.

Длинные целые и рациональные числа имеют собственное хранилище. Инициализируйте входы и назначение, выполните преобразование или арифметику, затем освободите каждый созданный объект. Размер текстового буфера определяется выбранным основанием записи.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| LibTomMath | [Справка](../../docs/core_catalog/bindings/base_libtommath.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_libtommath.lm3) | Знаковые целые произвольной точности с явной инициализацией и освобождением. |
| imath | [Справка](../../docs/core_catalog/bindings/numeric_extra_imath.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/numeric_extra_imath.lm3) | Целая и рациональная арифметика произвольной точности с явной нативной инициализацией и освобождением. |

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

- [`number\bigint\MP_DENOM_P`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1083)
- [`number\bigint\MP_NUMER_P`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1107)
- [`number\bigint\mp_rat_decimal_len`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L2170) — Получить требуемый размер буфера в байтах для преобразования `r` через `mp_rat_to_decimal()` с заданными `radix` и `prec`.
- [`number\bigint\mp_rat_decompose`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L2184) — Записать в `ipart` целую часть `r`, а в `fpart` — разность `r - ipart`.
- [`number\bigint\mp_rat_denom`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L2198) — Записать в `z` копию знаменателя `r`.
- [`number\bigint\mp_rat_denom_ref`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L2211)
- [`number\bigint\mp_rat_numer`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L2369) — Записать в `z` копию числителя `r`.
- [`number\bigint\mp_rat_numer_ref`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L2382)
- [`number\bigint\mp_rat_read_cdecimal`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L2394) — Прочитать в `r` число из строки `str` с завершающим нулём в формате `"z.ffff"`, включая знак.
- [`number\bigint\mp_rat_read_cstring`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L2409) — Прочитать в `r` число из строки `str` с завершающим нулём в формате `"n/d"`, включая знак.
- [`number\bigint\mp_rat_read_decimal`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L2424) — Прочитать в `r` число из строки `str` с завершающим нулём в формате `"z.ffff"`, включая знак.
- [`number\bigint\mp_rat_read_string`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L2438) — Прочитать в `r` число из строки `str` с завершающим нулём в формате `"n/d"`, включая знак.
- [`number\bigint\mp_rat_read_ustring`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L2452) — Прочитать в `r` число из строки `str` с завершающим нулём: целое `n`, дробь `n/d` или число `z.ffff`; перед числом допустим знак.
- [`number\bigint\mp_rat_set`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L2492) — Записать в `r` отношение знаковых `numer` и `denom`.
- [`number\bigint\mp_rat_set_uvalue`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L2506) — Записать в `r` отношение беззнаковых `numer` и `denom`.
- [`number\bigint\mp_rat_set_value`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L2520) — Записать в `r` отношение знаковых `numer` и `denom`.
- [`number\bigint\mp_rat_string_len`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L2546) — Получить минимальное число символов для записи `r` строкой с основанием `radix` и завершающим нулём.
- [`number\bigint\mp_rat_to_decimal`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L2587) — Преобразовать `r` в позиционную запись с дробной частью и заданным основанием, записав в выходной буфер не более `limit` байтов.
- [`number\bigint\mp_rat_to_ints`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L2604) — Проверить, представимы ли числитель и знаменатель `r` малыми знаковыми целыми; если да, записать их в `num` и `den`.
- [`number\bigint\mp_rat_to_string`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L2618) — Преобразовать `r` в строку `"n/d"` с завершающим нулём, записав в `str` не более `limit` байтов; `n` и `d` записываются в заданной системе счисления.


<a id="family-integers"></a>
### Целые числа

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `z`, `rop`, `op` | Многоточное число: чтение заполняет его, запись/получение малого целого читает. |
| `str`, `buf`, `size`, `maxlen`, `limit`, `written` | Текстовый/двоичный буфер, его вместимость и фактически записанный размер. |
| `radix`, `order`, `endian`, `nails`, `count` | Основание текста либо порядок слов/байтов, пропускаемые старшие биты слова и число слов двоичного представления. |
| `stream` | Поток для чтения или записи текстового представления. |

- [`number\bigint\mp_error_string`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1143)
- [`number\bigint\mp_error_to_string`](../../docs/core_catalog/bindings/base_libtommath.lm3#L1837)
- [`number\bigint\mp_export`](../../docs/core_catalog/bindings/base_libtommath.lm3#L1862)
- [`number\bigint\mp_fread`](../../docs/core_catalog/bindings/base_libtommath.lm3#L1968)
- [`number\bigint\mp_from_sbin`](../../docs/core_catalog/bindings/base_libtommath.lm3#L1982)
- [`number\bigint\mp_from_ubin`](../../docs/core_catalog/bindings/base_libtommath.lm3#L1996)
- [`number\bigint\mp_fwrite`](../../docs/core_catalog/bindings/base_libtommath.lm3#L2010)
- [`number\bigint\mp_get_bit`](../../docs/core_catalog/bindings/base_libtommath.lm3#L2038)
- [`number\bigint\mp_get_double`](../../docs/core_catalog/bindings/base_libtommath.lm3#L2051)
- [`number\bigint\mp_get_i32`](../../docs/core_catalog/bindings/base_libtommath.lm3#L2063)
- [`number\bigint\mp_get_i64`](../../docs/core_catalog/bindings/base_libtommath.lm3#L2075)
- [`number\bigint\mp_get_int`](../../docs/core_catalog/bindings/base_libtommath.lm3#L2087)
- [`number\bigint\mp_get_l`](../../docs/core_catalog/bindings/base_libtommath.lm3#L2099)
- [`number\bigint\mp_get_ll`](../../docs/core_catalog/bindings/base_libtommath.lm3#L2111)
- [`number\bigint\mp_get_long`](../../docs/core_catalog/bindings/base_libtommath.lm3#L2123)
- [`number\bigint\mp_get_long_long`](../../docs/core_catalog/bindings/base_libtommath.lm3#L2135)
- [`number\bigint\mp_get_mag_u32`](../../docs/core_catalog/bindings/base_libtommath.lm3#L2147)
- [`number\bigint\mp_get_mag_u64`](../../docs/core_catalog/bindings/base_libtommath.lm3#L2159)
- [`number\bigint\mp_get_mag_ul`](../../docs/core_catalog/bindings/base_libtommath.lm3#L2171)
- [`number\bigint\mp_get_mag_ull`](../../docs/core_catalog/bindings/base_libtommath.lm3#L2183)
- [`number\bigint\mp_import`](../../docs/core_catalog/bindings/base_libtommath.lm3#L2208)
- [`number\bigint\mp_int_binary_len`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1207)
- [`number\bigint\mp_int_read_binary`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1758) — Прочитать из `buf` длиной `len` двоичное число в дополнительном коде и записать в `z`.
- [`number\bigint\mp_int_read_cstring`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1772) — Прочитать в `z` ASCII-цифры с основанием `radix` из строки `str` с завершающим нулём.
- [`number\bigint\mp_int_read_string`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1787) — Прочитать в `z` ASCII-цифры с основанием `radix` из строки `str` с завершающим нулём.
- [`number\bigint\mp_int_read_unsigned`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1801) — Прочитать из `buf` длиной `len` беззнаковое двоичное число и записать в `z`.
- [`number\bigint\mp_int_set_uvalue`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1842) — Записать в `z` заданное беззнаковое `value`.
- [`number\bigint\mp_int_set_value`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1855) — Записать в `z` заданное знаковое `value`.
- [`number\bigint\mp_int_string_len`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1894) — Получить минимальное число символов для записи `z` строкой с основанием `radix` и завершающим нулём.
- [`number\bigint\mp_int_to_binary`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1948) — Преобразовать `z` в двоичное представление в дополнительном коде, записав в `buf` не более `limit` байтов.
- [`number\bigint\mp_int_to_int`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1962)
- [`number\bigint\mp_int_to_string`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1975) — Преобразовать `z` в строку с основанием `radix`, записав в `str` не более `limit` символов, включая завершающий `NUL`.
- [`number\bigint\mp_int_to_uint`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1990)
- [`number\bigint\mp_int_to_unsigned`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L2003) — Преобразовать модуль `z` в беззнаковое двоичное представление, записав в `buf` не более `limit` байтов.
- [`number\bigint\mp_int_unsigned_len`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L2017)
- [`number\bigint\mp_pack`](../../docs/core_catalog/bindings/base_libtommath.lm3#L2761)
- [`number\bigint\mp_pack_count`](../../docs/core_catalog/bindings/base_libtommath.lm3#L2780)
- [`number\bigint\mp_read_radix`](../../docs/core_catalog/bindings/base_libtommath.lm3#L2972)
- [`number\bigint\mp_read_signed_bin`](../../docs/core_catalog/bindings/base_libtommath.lm3#L2986)
- [`number\bigint\mp_read_unsigned_bin`](../../docs/core_catalog/bindings/base_libtommath.lm3#L3000)
- [`number\bigint\mp_set`](../../docs/core_catalog/bindings/base_libtommath.lm3#L3172)
- [`number\bigint\mp_set_double`](../../docs/core_catalog/bindings/base_libtommath.lm3#L3185)
- [`number\bigint\mp_set_i32`](../../docs/core_catalog/bindings/base_libtommath.lm3#L3198)
- [`number\bigint\mp_set_i64`](../../docs/core_catalog/bindings/base_libtommath.lm3#L3211)
- [`number\bigint\mp_set_int`](../../docs/core_catalog/bindings/base_libtommath.lm3#L3224)
- [`number\bigint\mp_set_l`](../../docs/core_catalog/bindings/base_libtommath.lm3#L3237)
- [`number\bigint\mp_set_ll`](../../docs/core_catalog/bindings/base_libtommath.lm3#L3250)
- [`number\bigint\mp_set_long`](../../docs/core_catalog/bindings/base_libtommath.lm3#L3263)
- [`number\bigint\mp_set_long_long`](../../docs/core_catalog/bindings/base_libtommath.lm3#L3276)
- [`number\bigint\mp_set_u32`](../../docs/core_catalog/bindings/base_libtommath.lm3#L3289)
- [`number\bigint\mp_set_u64`](../../docs/core_catalog/bindings/base_libtommath.lm3#L3302)
- [`number\bigint\mp_set_ul`](../../docs/core_catalog/bindings/base_libtommath.lm3#L3315)
- [`number\bigint\mp_set_ull`](../../docs/core_catalog/bindings/base_libtommath.lm3#L3328)
- [`number\bigint\mp_to_radix`](../../docs/core_catalog/bindings/base_libtommath.lm3#L3532)
- [`number\bigint\mp_to_sbin`](../../docs/core_catalog/bindings/base_libtommath.lm3#L3548)
- [`number\bigint\mp_to_signed_bin`](../../docs/core_catalog/bindings/base_libtommath.lm3#L3563)
- [`number\bigint\mp_to_signed_bin_n`](../../docs/core_catalog/bindings/base_libtommath.lm3#L3576)
- [`number\bigint\mp_to_ubin`](../../docs/core_catalog/bindings/base_libtommath.lm3#L3590)
- [`number\bigint\mp_to_unsigned_bin`](../../docs/core_catalog/bindings/base_libtommath.lm3#L3605)
- [`number\bigint\mp_to_unsigned_bin_n`](../../docs/core_catalog/bindings/base_libtommath.lm3#L3618)
- [`number\bigint\mp_toradix`](../../docs/core_catalog/bindings/base_libtommath.lm3#L3632)
- [`number\bigint\mp_toradix_n`](../../docs/core_catalog/bindings/base_libtommath.lm3#L3646)
- [`number\bigint\mp_unpack`](../../docs/core_catalog/bindings/base_libtommath.lm3#L3673)


<a id="purpose-comparison"></a>
## Сравнение и классификация чисел

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b`, `z`, `Z`, `r` | Сравниваемые целые/рациональные значения; одно значение для предиката. |
| `uv`, `v`, `n`, `d` | Малое целое либо числитель/знаменатель для сравнения с рациональным числом. |
| `ret` | Место для результата проверки в формах с отдельным выходом. |

- [`number\bigint\MP_SIGN`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1119)
- [`number\bigint\mp_clamp`](../../docs/core_catalog/bindings/base_libtommath.lm3#L1588)
- [`number\bigint\mp_cmp`](../../docs/core_catalog/bindings/base_libtommath.lm3#L1625)
- [`number\bigint\mp_cmp_d`](../../docs/core_catalog/bindings/base_libtommath.lm3#L1638)
- [`number\bigint\mp_cmp_mag`](../../docs/core_catalog/bindings/base_libtommath.lm3#L1651)
- [`number\bigint\mp_int_compare`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1231)
- [`number\bigint\mp_int_compare_unsigned`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1244)
- [`number\bigint\mp_int_compare_uvalue`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1257)
- [`number\bigint\mp_int_compare_value`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1270)
- [`number\bigint\mp_int_compare_zero`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1283)
- [`number\bigint\mp_int_is_even`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1613) — Проверить, является ли `z` чётным: остаток от деления на 2 равен 0.
- [`number\bigint\mp_int_is_odd`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1625) — Проверить, является ли `z` нечётным: остаток от деления на 2 равен 1.
- [`number\bigint\mp_int_is_pow2`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1637)
- [`number\bigint\mp_is_square`](../../docs/core_catalog/bindings/base_libtommath.lm3#L2433)
- [`number\bigint\mp_iseven`](../../docs/core_catalog/bindings/base_libtommath.lm3#L2446)
- [`number\bigint\mp_isodd`](../../docs/core_catalog/bindings/base_libtommath.lm3#L2458)
- [`number\bigint\mp_rat_compare`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L2105)
- [`number\bigint\mp_rat_compare_unsigned`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L2118)
- [`number\bigint\mp_rat_compare_value`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L2131)
- [`number\bigint\mp_rat_compare_zero`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L2145)
- [`number\bigint\mp_rat_is_integer`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L2316) — Проверить, является ли `r` целым числом с каноническим знаменателем 1.
- [`number\bigint\mp_rat_sign`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L2534) — Получить знак `r`.
- [`number\bigint\mp_signed_bin_size`](../../docs/core_catalog/bindings/base_libtommath.lm3#L3353)
- [`number\bigint\mp_signed_rsh`](../../docs/core_catalog/bindings/base_libtommath.lm3#L3365)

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

[Пример на LMX](../../docs/core_catalog/bindings/numeric_extra_imath.help.lmx#L44) · [Тест на LMX](../../docs/core_catalog/bindings/numeric_extra_imath.help.lmx#L61)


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

- [`number\bigint\mp_abs`](../../docs/core_catalog/bindings/base_libtommath.lm3#L1518)
- [`number\bigint\mp_add`](../../docs/core_catalog/bindings/base_libtommath.lm3#L1531)
- [`number\bigint\mp_add_d`](../../docs/core_catalog/bindings/base_libtommath.lm3#L1545)
- [`number\bigint\mp_addmod`](../../docs/core_catalog/bindings/base_libtommath.lm3#L1559)
- [`number\bigint\mp_decr`](../../docs/core_catalog/bindings/base_libtommath.lm3#L1714)
- [`number\bigint\mp_div`](../../docs/core_catalog/bindings/base_libtommath.lm3#L1726)
- [`number\bigint\mp_div_2`](../../docs/core_catalog/bindings/base_libtommath.lm3#L1741)
- [`number\bigint\mp_div_2d`](../../docs/core_catalog/bindings/base_libtommath.lm3#L1754)
- [`number\bigint\mp_div_3`](../../docs/core_catalog/bindings/base_libtommath.lm3#L1769)
- [`number\bigint\mp_div_d`](../../docs/core_catalog/bindings/base_libtommath.lm3#L1783)
- [`number\bigint\mp_incr`](../../docs/core_catalog/bindings/base_libtommath.lm3#L2226)
- [`number\bigint\mp_int_abs`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1155) — Записать в `c` модуль `a`.
- [`number\bigint\mp_int_add`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1168) — Записать в `c` сумму `a` и `b`.
- [`number\bigint\mp_int_add_value`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1182) — Записать в `c` сумму `a` и `value`.
- [`number\bigint\mp_int_div`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1332) — Записать в `q` и `r` частное и остаток от `a / b`, так что `a == b*q + r` и `0 <= \|r\| < \|b\|`.
- [`number\bigint\mp_int_div_pow2`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1347) — Записать в `q` и `r` частное и остаток от `a / 2^p2`.
- [`number\bigint\mp_int_div_value`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1362) — Записать в `q` и `*r` частное и остаток от `a / value`.
- [`number\bigint\mp_int_mod`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1663) — Записать в `c` остаток от `a / m`.
- [`number\bigint\mp_int_mod_value`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1677) — Записать в `*r` остаток от `a / value`.
- [`number\bigint\mp_int_mul`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1691) — Записать в `c` произведение `a` и `b`.
- [`number\bigint\mp_int_mul_pow2`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1705) — Записать в `c` произведение `a` и `2^p2`.
- [`number\bigint\mp_int_mul_value`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1719) — Записать в `c` произведение `a` и `value`.
- [`number\bigint\mp_int_multiply_threshold`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1733)
- [`number\bigint\mp_int_neg`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1745) — Записать в `c` значение `a` с противоположным знаком.
- [`number\bigint\mp_int_sqr`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1868) — Записать в `c` квадрат `a`.
- [`number\bigint\mp_int_sub`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1907) — Записать в `c` разность `a` и `b`.
- [`number\bigint\mp_int_sub_value`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1921) — Записать в `c` разность `a` и `value`.
- [`number\bigint\mp_int_zero`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L2029) — Установить `z` в ноль.
- [`number\bigint\mp_mod`](../../docs/core_catalog/bindings/base_libtommath.lm3#L2553)
- [`number\bigint\mp_mod_2d`](../../docs/core_catalog/bindings/base_libtommath.lm3#L2567)
- [`number\bigint\mp_mod_d`](../../docs/core_catalog/bindings/base_libtommath.lm3#L2581)
- [`number\bigint\mp_mul`](../../docs/core_catalog/bindings/base_libtommath.lm3#L2635)
- [`number\bigint\mp_mul_2`](../../docs/core_catalog/bindings/base_libtommath.lm3#L2649)
- [`number\bigint\mp_mul_2d`](../../docs/core_catalog/bindings/base_libtommath.lm3#L2662)
- [`number\bigint\mp_mul_d`](../../docs/core_catalog/bindings/base_libtommath.lm3#L2676)
- [`number\bigint\mp_mulmod`](../../docs/core_catalog/bindings/base_libtommath.lm3#L2690)
- [`number\bigint\mp_neg`](../../docs/core_catalog/bindings/base_libtommath.lm3#L2734)
- [`number\bigint\mp_sqr`](../../docs/core_catalog/bindings/base_libtommath.lm3#L3379)
- [`number\bigint\mp_sub`](../../docs/core_catalog/bindings/base_libtommath.lm3#L3433)
- [`number\bigint\mp_sub_d`](../../docs/core_catalog/bindings/base_libtommath.lm3#L3447)
- [`number\bigint\mp_submod`](../../docs/core_catalog/bindings/base_libtommath.lm3#L3461)
- [`number\bigint\mp_tc_div_2d`](../../docs/core_catalog/bindings/base_libtommath.lm3#L3490)
- [`number\bigint\mp_zero`](../../docs/core_catalog/bindings/base_libtommath.lm3#L3717)


<a id="family-rational-2"></a>
### Рациональные числа

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b` | Входные рациональные числа; в формах `_int` второй операнд — целое число. |
| `c`, `r` | Результат арифметики; `reduce` сокращает `r` на месте. |

- [`number\bigint\mp_rat_abs`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L2041) — Записать в `c` модуль `a`.
- [`number\bigint\mp_rat_add`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L2054) — Записать в `c` сумму `a` и `b`.
- [`number\bigint\mp_rat_add_int`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L2068) — Записать в `c` сумму `a` и целого `b`.
- [`number\bigint\mp_rat_div`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L2223) — Записать в `c` отношение `a / b`, если оно определено.
- [`number\bigint\mp_rat_div_int`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L2237) — Записать в `c` отношение `a / b`, если оно определено.
- [`number\bigint\mp_rat_mul`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L2328) — Записать в `c` произведение `a` и `b`.
- [`number\bigint\mp_rat_mul_int`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L2342) — Записать в `c` произведение `a` и целого `b`.
- [`number\bigint\mp_rat_neg`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L2356) — Записать в `c` модуль `a`.
- [`number\bigint\mp_rat_recip`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L2467) — Записать в `c` величину, обратную `a`, если она определена.
- [`number\bigint\mp_rat_sub`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L2559) — Записать в `c` разность `a` и `b`.
- [`number\bigint\mp_rat_sub_int`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L2573) — Записать в `c` разность `a` и целого `b`.
- [`number\bigint\mp_rat_zero`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L2633) — Установить `r` в ноль.


<a id="purpose-bits"></a>
## Битовые операции и сдвиги

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b` | Целые операнды логической операции; в shift-формах `b` задаёт число битов. |
| `c`, `z` | Место для результата; операции без отдельного назначения меняют переданное число. |

- [`number\bigint\mp_and`](../../docs/core_catalog/bindings/base_libtommath.lm3#L1574)
- [`number\bigint\mp_cnt_lsb`](../../docs/core_catalog/bindings/base_libtommath.lm3#L1664)
- [`number\bigint\mp_complement`](../../docs/core_catalog/bindings/base_libtommath.lm3#L1676)
- [`number\bigint\mp_count_bits`](../../docs/core_catalog/bindings/base_libtommath.lm3#L1702)
- [`number\bigint\mp_int_count_bits`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1308)
- [`number\bigint\mp_lshd`](../../docs/core_catalog/bindings/base_libtommath.lm3#L2540)
- [`number\bigint\mp_or`](../../docs/core_catalog/bindings/base_libtommath.lm3#L2747)
- [`number\bigint\mp_rshd`](../../docs/core_catalog/bindings/base_libtommath.lm3#L3147)
- [`number\bigint\mp_tc_and`](../../docs/core_catalog/bindings/base_libtommath.lm3#L3476)
- [`number\bigint\mp_tc_or`](../../docs/core_catalog/bindings/base_libtommath.lm3#L3504)
- [`number\bigint\mp_tc_xor`](../../docs/core_catalog/bindings/base_libtommath.lm3#L3518)
- [`number\bigint\mp_xor`](../../docs/core_catalog/bindings/base_libtommath.lm3#L3703)

<a id="purpose-rounding"></a>
## Округление и точность

**Аргументы:** `ndigits` — Число машинных цифр, задающее стандартную вместимость вновь создаваемых чисел imath.

- [`number\bigint\mp_int_default_precision`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1320) — Задать число разрядов, выделяемых по умолчанию для `mp_int`, создаваемого через `mp_int_init_size()` при `prec == 0`.

<a id="purpose-transcendental"></a>
## Степени, корни и специальные функции

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b`, `base` | Основание и показатель степени либо степень извлекаемого корня. |
| `c`, `ret` | Место для результата. |
| `fast` | Выбор ускоренного алгоритма в форме, принимающей этот параметр. |

- [`number\bigint\mp_2expt`](../../docs/core_catalog/bindings/base_libtommath.lm3#L1505)
- [`number\bigint\mp_expt_d`](../../docs/core_catalog/bindings/base_libtommath.lm3#L1880)
- [`number\bigint\mp_expt_d_ex`](../../docs/core_catalog/bindings/base_libtommath.lm3#L1894)
- [`number\bigint\mp_expt_n`](../../docs/core_catalog/bindings/base_libtommath.lm3#L1909)
- [`number\bigint\mp_expt_u32`](../../docs/core_catalog/bindings/base_libtommath.lm3#L1923)
- [`number\bigint\mp_int_expt`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1406) — Записать в `c` значение `a` в степени `b`.
- [`number\bigint\mp_int_expt_full`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1420) — Записать в `c` значение `a` в степени `b`.
- [`number\bigint\mp_int_expt_value`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1434) — Записать в `c` значение `a` в степени `b`.
- [`number\bigint\mp_int_root`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1828) — Вычислить корень степени `b` из `a` методом Ньютона и записать в `c` результат с отсечением дробной части к нулю.
- [`number\bigint\mp_int_sqrt`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1881) — Записать в `c` целую часть квадратного корня из `a`.
- [`number\bigint\mp_log_n`](../../docs/core_catalog/bindings/base_libtommath.lm3#L2512)
- [`number\bigint\mp_log_u32`](../../docs/core_catalog/bindings/base_libtommath.lm3#L2526)
- [`number\bigint\mp_n_root`](../../docs/core_catalog/bindings/base_libtommath.lm3#L2705)
- [`number\bigint\mp_n_root_ex`](../../docs/core_catalog/bindings/base_libtommath.lm3#L2719)
- [`number\bigint\mp_rat_expt`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L2251) — Записать в `c` значение `a` в степени `b`.
- [`number\bigint\mp_root_n`](../../docs/core_catalog/bindings/base_libtommath.lm3#L3119)
- [`number\bigint\mp_root_u32`](../../docs/core_catalog/bindings/base_libtommath.lm3#L3133)
- [`number\bigint\mp_sqrt`](../../docs/core_catalog/bindings/base_libtommath.lm3#L3406)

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

- [`number\bigint\mp_dr_is_modulus`](../../docs/core_catalog/bindings/base_libtommath.lm3#L1798)
- [`number\bigint\mp_dr_reduce`](../../docs/core_catalog/bindings/base_libtommath.lm3#L1810)
- [`number\bigint\mp_dr_setup`](../../docs/core_catalog/bindings/base_libtommath.lm3#L1824)
- [`number\bigint\mp_exptmod`](../../docs/core_catalog/bindings/base_libtommath.lm3#L1937)
- [`number\bigint\mp_exteuclid`](../../docs/core_catalog/bindings/base_libtommath.lm3#L1952)
- [`number\bigint\mp_gcd`](../../docs/core_catalog/bindings/base_libtommath.lm3#L2024)
- [`number\bigint\mp_int_divisible_value`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1377) — Проверить, делится ли `a` на `v` без остатка.
- [`number\bigint\mp_int_egcd`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1390) — Записать в `c` наибольший общий делитель `a` и `b`, а в `x` и `y` — коэффициенты тождества Безу `gcd(a, b) = ax + by`.
- [`number\bigint\mp_int_exptmod`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1448) — Записать в `c` значение `a` в степени `b` по модулю `m`.
- [`number\bigint\mp_int_exptmod_bvalue`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1463) — Записать в `c` значение `value` в степени `b` по модулю `m`.
- [`number\bigint\mp_int_exptmod_evalue`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1478) — Записать в `c` значение `a` в степени `value` по модулю `m`.
- [`number\bigint\mp_int_exptmod_known`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1493) — Записать в `c` значение `a` в степени `b` по модулю `m`, используя заранее вычисленную константу редукции Барретта `mu`.
- [`number\bigint\mp_int_gcd`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1521) — Записать в `c` наибольший общий делитель `a` и `b`.
- [`number\bigint\mp_int_invmod`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1599) — Записать в `c` мультипликативную обратную величину для `a` по модулю `m`, если она существует.
- [`number\bigint\mp_int_lcm`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1649) — Записать в `c` наименьшее общее кратное `a` и `b`.
- [`number\bigint\mp_int_redux_const`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1815) — Записать в `c` константу редукции Барретта для модуля `m`.
- [`number\bigint\mp_invmod`](../../docs/core_catalog/bindings/base_libtommath.lm3#L2419)
- [`number\bigint\mp_jacobi`](../../docs/core_catalog/bindings/base_libtommath.lm3#L2470)
- [`number\bigint\mp_kronecker`](../../docs/core_catalog/bindings/base_libtommath.lm3#L2484)
- [`number\bigint\mp_lcm`](../../docs/core_catalog/bindings/base_libtommath.lm3#L2498)
- [`number\bigint\mp_montgomery_calc_normalization`](../../docs/core_catalog/bindings/base_libtommath.lm3#L2595)
- [`number\bigint\mp_montgomery_reduce`](../../docs/core_catalog/bindings/base_libtommath.lm3#L2608)
- [`number\bigint\mp_montgomery_setup`](../../docs/core_catalog/bindings/base_libtommath.lm3#L2622)
- [`number\bigint\mp_prime_fermat`](../../docs/core_catalog/bindings/base_libtommath.lm3#L2794)
- [`number\bigint\mp_prime_frobenius_underwood`](../../docs/core_catalog/bindings/base_libtommath.lm3#L2808)
- [`number\bigint\mp_prime_is_divisible`](../../docs/core_catalog/bindings/base_libtommath.lm3#L2821)
- [`number\bigint\mp_prime_is_prime`](../../docs/core_catalog/bindings/base_libtommath.lm3#L2834)
- [`number\bigint\mp_prime_miller_rabin`](../../docs/core_catalog/bindings/base_libtommath.lm3#L2848)
- [`number\bigint\mp_prime_next_prime`](../../docs/core_catalog/bindings/base_libtommath.lm3#L2862)
- [`number\bigint\mp_prime_rabin_miller_trials`](../../docs/core_catalog/bindings/base_libtommath.lm3#L1495)
- [`number\bigint\mp_prime_rand`](../../docs/core_catalog/bindings/base_libtommath.lm3#L2876)
- [`number\bigint\mp_prime_random_ex`](../../docs/core_catalog/bindings/base_libtommath.lm3#L2891)
- [`number\bigint\mp_prime_strong_lucas_selfridge`](../../docs/core_catalog/bindings/base_libtommath.lm3#L2908)
- [`number\bigint\mp_reduce`](../../docs/core_catalog/bindings/base_libtommath.lm3#L3014)
- [`number\bigint\mp_reduce_2k`](../../docs/core_catalog/bindings/base_libtommath.lm3#L3028)
- [`number\bigint\mp_reduce_2k_l`](../../docs/core_catalog/bindings/base_libtommath.lm3#L3042)
- [`number\bigint\mp_reduce_2k_setup`](../../docs/core_catalog/bindings/base_libtommath.lm3#L3056)
- [`number\bigint\mp_reduce_2k_setup_l`](../../docs/core_catalog/bindings/base_libtommath.lm3#L3069)
- [`number\bigint\mp_reduce_is_2k`](../../docs/core_catalog/bindings/base_libtommath.lm3#L3082)
- [`number\bigint\mp_reduce_is_2k_l`](../../docs/core_catalog/bindings/base_libtommath.lm3#L3094)
- [`number\bigint\mp_reduce_setup`](../../docs/core_catalog/bindings/base_libtommath.lm3#L3106)
- [`number\bigint\mp_sqrmod`](../../docs/core_catalog/bindings/base_libtommath.lm3#L3392)
- [`number\bigint\mp_sqrtmod_prime`](../../docs/core_catalog/bindings/base_libtommath.lm3#L3419)

<a id="example-capi_b86a2b9115a978ef"></a>
#### Пример: `number\bigint\mp_prime_rabin_miller_trials`

Чтение рекомендуемого числа проверок Миллера — Рабина для 2048-битного числа.

```lmx
Examples:
    usage:
        int: size 2048
        return: int
        run:
            return: C99Direct_capi_b86a2b9115a978ef\invoke(size := size)
```

В CODE этот пример можно вызвать с конкретными аргументами:

```lmx
C99Help_base_libtommath\Examples\usage\run(2048)
```

Результаты по порядку: `6`.


В проверке примера ожидается: `6`.

[Пример на LMX](../../docs/core_catalog/bindings/base_libtommath.help.lmx#L43) · [Тест на LMX](../../docs/core_catalog/bindings/base_libtommath.help.lmx#L57)


<a id="family-rational-3"></a>
### Рациональные числа

**Аргументы:** `r` — Рациональное число, сокращаемое на месте до канонической формы.

- [`number\bigint\mp_rat_reduce`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L2480) — Сократить дробь `r` на месте и привести к каноническому виду.


<a id="purpose-random"></a>
## Случайные числа и распределения

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `digits` | Назначение для случайного целого и число машинных цифр результата. |
| `r`, `source` | Объект/функция источника случайных данных, выбираемые конкретной формой. |

- [`number\bigint\mp_rand`](../../docs/core_catalog/bindings/base_libtommath.lm3#L2935)
- [`number\bigint\mp_rand_digit`](../../docs/core_catalog/bindings/base_libtommath.lm3#L2948)
- [`number\bigint\mp_rand_source`](../../docs/core_catalog/bindings/base_libtommath.lm3#L2960)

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

- [`number\bigint\MP_ALLOC`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1071)
- [`number\bigint\MP_DIGITS`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1095)
- [`number\bigint\MP_USED`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1131)
- [`number\bigint\mp_clear`](../../docs/core_catalog/bindings/base_libtommath.lm3#L1600)
- [`number\bigint\mp_clear_multi`](../../docs/core_catalog/bindings/base_libtommath.lm3#L1612)
- [`number\bigint\mp_copy`](../../docs/core_catalog/bindings/base_libtommath.lm3#L1689)
- [`number\bigint\mp_exch`](../../docs/core_catalog/bindings/base_libtommath.lm3#L1849)
- [`number\bigint\mp_grow`](../../docs/core_catalog/bindings/base_libtommath.lm3#L2195)
- [`number\bigint\mp_init`](../../docs/core_catalog/bindings/base_libtommath.lm3#L2238)
- [`number\bigint\mp_init_copy`](../../docs/core_catalog/bindings/base_libtommath.lm3#L2250)
- [`number\bigint\mp_init_i32`](../../docs/core_catalog/bindings/base_libtommath.lm3#L2263)
- [`number\bigint\mp_init_i64`](../../docs/core_catalog/bindings/base_libtommath.lm3#L2276)
- [`number\bigint\mp_init_l`](../../docs/core_catalog/bindings/base_libtommath.lm3#L2289)
- [`number\bigint\mp_init_ll`](../../docs/core_catalog/bindings/base_libtommath.lm3#L2302)
- [`number\bigint\mp_init_multi`](../../docs/core_catalog/bindings/base_libtommath.lm3#L2315)
- [`number\bigint\mp_init_set`](../../docs/core_catalog/bindings/base_libtommath.lm3#L2328)
- [`number\bigint\mp_init_set_int`](../../docs/core_catalog/bindings/base_libtommath.lm3#L2341)
- [`number\bigint\mp_init_size`](../../docs/core_catalog/bindings/base_libtommath.lm3#L2354)
- [`number\bigint\mp_init_u32`](../../docs/core_catalog/bindings/base_libtommath.lm3#L2367)
- [`number\bigint\mp_init_u64`](../../docs/core_catalog/bindings/base_libtommath.lm3#L2380)
- [`number\bigint\mp_init_ul`](../../docs/core_catalog/bindings/base_libtommath.lm3#L2393)
- [`number\bigint\mp_init_ull`](../../docs/core_catalog/bindings/base_libtommath.lm3#L2406)
- [`number\bigint\mp_int_alloc`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1196) — Выделить в куче новый `mpz_t` с нулевым значением; при ошибке вернуть `NULL`.
- [`number\bigint\mp_int_clear`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1219) — Освободить память, используемую `z`.
- [`number\bigint\mp_int_copy`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1295) — Заменить `c` копией значения `a`.
- [`number\bigint\mp_int_free`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1509) — Освободить память `z` и сам объект `z`.
- [`number\bigint\mp_int_init`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1535) — Инициализировать `z` с точностью в 1 разряд и нулевым значением.
- [`number\bigint\mp_int_init_copy`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1547) — Инициализировать `z` копией уже инициализированного `old`.
- [`number\bigint\mp_int_init_size`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1560) — Инициализировать `z` нулём, выделив не менее `prec` разрядов.
- [`number\bigint\mp_int_init_uvalue`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1573) — Инициализировать `z` указанным беззнаковым `value` с точностью по умолчанию.
- [`number\bigint\mp_int_init_value`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1586) — Инициализировать `z` указанным знаковым `value` с точностью по умолчанию.
- [`number\bigint\mp_int_swap`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1935) — Обменять значения и память `a` и `c`.
- [`number\bigint\mp_radix_size`](../../docs/core_catalog/bindings/base_libtommath.lm3#L2921)
- [`number\bigint\mp_sbin_size`](../../docs/core_catalog/bindings/base_libtommath.lm3#L3160)
- [`number\bigint\mp_shrink`](../../docs/core_catalog/bindings/base_libtommath.lm3#L3341)
- [`number\bigint\mp_ubin_size`](../../docs/core_catalog/bindings/base_libtommath.lm3#L3661)
- [`number\bigint\mp_unsigned_bin_size`](../../docs/core_catalog/bindings/base_libtommath.lm3#L3691)


<a id="family-rational-4"></a>
### Рациональные числа

| Аргументы | Назначение и использование |
| --- | --- |
| `r`, `a`, `c`, `old` | Рациональное число для управления памятью, источник копирования или два обмениваемых объекта. |
| `n_prec`, `d_prec` | Резервируемое число машинных цифр числителя и знаменателя. |

- [`number\bigint\mp_rat_alloc`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L2082) — Выделить в куче новый `mpq_t` с нулевым значением; при ошибке вернуть `NULL`.
- [`number\bigint\mp_rat_clear`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L2093) — Освободить память, используемую `r`.
- [`number\bigint\mp_rat_copy`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L2157) — Записать в `c` копию значения `a`.
- [`number\bigint\mp_rat_free`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L2265) — Освободить память `r` и сам объект `r`.
- [`number\bigint\mp_rat_init`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L2277) — Инициализировать `r` с точностью в 1 разряд и нулевым значением.
- [`number\bigint\mp_rat_init_copy`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L2289) — Инициализировать `r` копией уже инициализированного `old`.
- [`number\bigint\mp_rat_init_size`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L2302) — Инициализировать `r` нулём, выделив не менее `n_prec` разрядов для числителя и `d_prec` для знаменателя.


[Все группы операторов](../operators.ru.md)
