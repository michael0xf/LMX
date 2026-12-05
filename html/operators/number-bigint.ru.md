# Целые произвольной точности

Целые произвольной точности — библиотеки imath и LibTomMath.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `number\bigint`.

Длинные целые и рациональные числа имеют собственное хранилище. Инициализируйте входы и назначение, выполните преобразование или арифметику, затем освободите каждый созданный объект. Размер текстового буфера определяется выбранным основанием записи.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| LibTomMath | [Справка](../../docs/core_catalog/bindings/base_libtommath.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/number.lm2#L2226) | Знаковые целые произвольной точности с явной инициализацией и освобождением. |
| imath | [Справка](../../docs/core_catalog/bindings/numeric_extra_imath.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/number.lm2#L9) | Целая и рациональная арифметика произвольной точности с явной нативной инициализацией и освобождением. |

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

- [`number\bigint\MP_DENOM_P`](../../docs/core_catalog/bindings/number.lm2#L5291)
- [`number\bigint\MP_NUMER_P`](../../docs/core_catalog/bindings/number.lm2#L5293)
- [`number\bigint\mp_rat_decimal_len`](../../docs/core_catalog/bindings/number.lm2#L5457) — Получить требуемый размер буфера в байтах для преобразования `r` через `mp_rat_to_decimal()` с заданными `radix` и `prec`.
- [`number\bigint\mp_rat_decompose`](../../docs/core_catalog/bindings/number.lm2#L5458) — Записать в `ipart` целую часть `r`, а в `fpart` — разность `r - ipart`.
- [`number\bigint\mp_rat_denom`](../../docs/core_catalog/bindings/number.lm2#L5459) — Записать в `z` копию знаменателя `r`.
- [`number\bigint\mp_rat_denom_ref`](../../docs/core_catalog/bindings/number.lm2#L5460)
- [`number\bigint\mp_rat_numer`](../../docs/core_catalog/bindings/number.lm2#L5472) — Записать в `z` копию числителя `r`.
- [`number\bigint\mp_rat_numer_ref`](../../docs/core_catalog/bindings/number.lm2#L5473)
- [`number\bigint\mp_rat_read_cdecimal`](../../docs/core_catalog/bindings/number.lm2#L5474) — Прочитать в `r` число из строки `str` с завершающим нулём в формате `"z.ffff"`, включая знак.
- [`number\bigint\mp_rat_read_cstring`](../../docs/core_catalog/bindings/number.lm2#L5475) — Прочитать в `r` число из строки `str` с завершающим нулём в формате `"n/d"`, включая знак.
- [`number\bigint\mp_rat_read_decimal`](../../docs/core_catalog/bindings/number.lm2#L5476) — Прочитать в `r` число из строки `str` с завершающим нулём в формате `"z.ffff"`, включая знак.
- [`number\bigint\mp_rat_read_string`](../../docs/core_catalog/bindings/number.lm2#L5477) — Прочитать в `r` число из строки `str` с завершающим нулём в формате `"n/d"`, включая знак.
- [`number\bigint\mp_rat_read_ustring`](../../docs/core_catalog/bindings/number.lm2#L5478) — Прочитать в `r` число из строки `str` с завершающим нулём: целое `n`, дробь `n/d` или число `z.ffff`; перед числом допустим знак.
- [`number\bigint\mp_rat_set`](../../docs/core_catalog/bindings/number.lm2#L5481) — Записать в `r` отношение знаковых `numer` и `denom`.
- [`number\bigint\mp_rat_set_uvalue`](../../docs/core_catalog/bindings/number.lm2#L5482) — Записать в `r` отношение беззнаковых `numer` и `denom`.
- [`number\bigint\mp_rat_set_value`](../../docs/core_catalog/bindings/number.lm2#L5483) — Записать в `r` отношение знаковых `numer` и `denom`.
- [`number\bigint\mp_rat_string_len`](../../docs/core_catalog/bindings/number.lm2#L5485) — Получить минимальное число символов для записи `r` строкой с основанием `radix` и завершающим нулём.
- [`number\bigint\mp_rat_to_decimal`](../../docs/core_catalog/bindings/number.lm2#L5488) — Преобразовать `r` в позиционную запись с дробной частью и заданным основанием, записав в выходной буфер не более `limit` байтов.
- [`number\bigint\mp_rat_to_ints`](../../docs/core_catalog/bindings/number.lm2#L5489) — Проверить, представимы ли числитель и знаменатель `r` малыми знаковыми целыми; если да, записать их в `num` и `den`.
- [`number\bigint\mp_rat_to_string`](../../docs/core_catalog/bindings/number.lm2#L5490) — Преобразовать `r` в строку `"n/d"` с завершающим нулём, записав в `str` не более `limit` байтов; `n` и `d` записываются в заданной системе счисления.


<a id="family-integers"></a>
### Целые числа

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `z`, `rop`, `op` | Многоточное число: чтение заполняет его, запись/получение малого целого читает. |
| `str`, `buf`, `size`, `maxlen`, `limit`, `written` | Текстовый/двоичный буфер, его вместимость и фактически записанный размер. |
| `radix`, `order`, `endian`, `nails`, `count` | Основание текста либо порядок слов/байтов, пропускаемые старшие биты слова и число слов двоичного представления. |
| `stream` | Поток для чтения или записи текстового представления. |

- [`number\bigint\mp_error_string`](../../docs/core_catalog/bindings/number.lm2#L5380)
- [`number\bigint\error_to_string`](../../docs/core_catalog/bindings/number.lm2#L5320)
- [`number\bigint\export`](../../docs/core_catalog/bindings/number.lm2#L5322)
- [`number\bigint\fread`](../../docs/core_catalog/bindings/number.lm2#L5329)
- [`number\bigint\from_sbin`](../../docs/core_catalog/bindings/number.lm2#L5330)
- [`number\bigint\from_ubin`](../../docs/core_catalog/bindings/number.lm2#L5331)
- [`number\bigint\fwrite`](../../docs/core_catalog/bindings/number.lm2#L5332)
- [`number\bigint\get_bit`](../../docs/core_catalog/bindings/number.lm2#L5334)
- [`number\bigint\get_double`](../../docs/core_catalog/bindings/number.lm2#L5335)
- [`number\bigint\get_i32`](../../docs/core_catalog/bindings/number.lm2#L5336)
- [`number\bigint\get_i64`](../../docs/core_catalog/bindings/number.lm2#L5337)
- [`number\bigint\get_int`](../../docs/core_catalog/bindings/number.lm2#L5338)
- [`number\bigint\get_l`](../../docs/core_catalog/bindings/number.lm2#L5339)
- [`number\bigint\get_ll`](../../docs/core_catalog/bindings/number.lm2#L5340)
- [`number\bigint\get_long`](../../docs/core_catalog/bindings/number.lm2#L5341)
- [`number\bigint\get_long_long`](../../docs/core_catalog/bindings/number.lm2#L5342)
- [`number\bigint\get_mag_u32`](../../docs/core_catalog/bindings/number.lm2#L5343)
- [`number\bigint\get_mag_u64`](../../docs/core_catalog/bindings/number.lm2#L5344)
- [`number\bigint\get_mag_ul`](../../docs/core_catalog/bindings/number.lm2#L5345)
- [`number\bigint\get_mag_ull`](../../docs/core_catalog/bindings/number.lm2#L5346)
- [`number\bigint\import`](../../docs/core_catalog/bindings/number.lm2#L5348)
- [`number\bigint\mp_int_binary_len`](../../docs/core_catalog/bindings/number.lm2#L5385)
- [`number\bigint\mp_int_read_binary`](../../docs/core_catalog/bindings/number.lm2#L5426) — Прочитать из `buf` длиной `len` двоичное число в дополнительном коде и записать в `z`.
- [`number\bigint\mp_int_read_cstring`](../../docs/core_catalog/bindings/number.lm2#L5427) — Прочитать в `z` ASCII-цифры с основанием `radix` из строки `str` с завершающим нулём.
- [`number\bigint\mp_int_read_string`](../../docs/core_catalog/bindings/number.lm2#L5428) — Прочитать в `z` ASCII-цифры с основанием `radix` из строки `str` с завершающим нулём.
- [`number\bigint\mp_int_read_unsigned`](../../docs/core_catalog/bindings/number.lm2#L5429) — Прочитать из `buf` длиной `len` беззнаковое двоичное число и записать в `z`.
- [`number\bigint\mp_int_set_uvalue`](../../docs/core_catalog/bindings/number.lm2#L5432) — Записать в `z` заданное беззнаковое `value`.
- [`number\bigint\mp_int_set_value`](../../docs/core_catalog/bindings/number.lm2#L5433) — Записать в `z` заданное знаковое `value`.
- [`number\bigint\mp_int_string_len`](../../docs/core_catalog/bindings/number.lm2#L5436) — Получить минимальное число символов для записи `z` строкой с основанием `radix` и завершающим нулём.
- [`number\bigint\mp_int_to_binary`](../../docs/core_catalog/bindings/number.lm2#L5440) — Преобразовать `z` в двоичное представление в дополнительном коде, записав в `buf` не более `limit` байтов.
- [`number\bigint\mp_int_to_int`](../../docs/core_catalog/bindings/number.lm2#L5441)
- [`number\bigint\mp_int_to_string`](../../docs/core_catalog/bindings/number.lm2#L5442) — Преобразовать `z` в строку с основанием `radix`, записав в `str` не более `limit` символов, включая завершающий `NUL`.
- [`number\bigint\mp_int_to_uint`](../../docs/core_catalog/bindings/number.lm2#L5443)
- [`number\bigint\mp_int_to_unsigned`](../../docs/core_catalog/bindings/number.lm2#L5444) — Преобразовать модуль `z` в беззнаковое двоичное представление, записав в `buf` не более `limit` байтов.
- [`number\bigint\mp_int_unsigned_len`](../../docs/core_catalog/bindings/number.lm2#L5445)
- [`number\bigint\pack`](../../docs/core_catalog/bindings/number.lm2#L5502)
- [`number\bigint\pack_count`](../../docs/core_catalog/bindings/number.lm2#L5503)
- [`number\bigint\read_radix`](../../docs/core_catalog/bindings/number.lm2#L5518)
- [`number\bigint\read_signed_bin`](../../docs/core_catalog/bindings/number.lm2#L5519)
- [`number\bigint\read_unsigned_bin`](../../docs/core_catalog/bindings/number.lm2#L5520)
- [`number\bigint\set`](../../docs/core_catalog/bindings/number.lm2#L5533)
- [`number\bigint\set_double`](../../docs/core_catalog/bindings/number.lm2#L5534)
- [`number\bigint\set_i32`](../../docs/core_catalog/bindings/number.lm2#L5535)
- [`number\bigint\set_i64`](../../docs/core_catalog/bindings/number.lm2#L5536)
- [`number\bigint\set_int`](../../docs/core_catalog/bindings/number.lm2#L5537)
- [`number\bigint\set_l`](../../docs/core_catalog/bindings/number.lm2#L5538)
- [`number\bigint\set_ll`](../../docs/core_catalog/bindings/number.lm2#L5539)
- [`number\bigint\set_long`](../../docs/core_catalog/bindings/number.lm2#L5540)
- [`number\bigint\set_long_long`](../../docs/core_catalog/bindings/number.lm2#L5541)
- [`number\bigint\set_u32`](../../docs/core_catalog/bindings/number.lm2#L5542)
- [`number\bigint\set_u64`](../../docs/core_catalog/bindings/number.lm2#L5543)
- [`number\bigint\set_ul`](../../docs/core_catalog/bindings/number.lm2#L5544)
- [`number\bigint\set_ull`](../../docs/core_catalog/bindings/number.lm2#L5545)
- [`number\bigint\to_radix`](../../docs/core_catalog/bindings/number.lm2#L5560)
- [`number\bigint\to_sbin`](../../docs/core_catalog/bindings/number.lm2#L5561)
- [`number\bigint\to_signed_bin`](../../docs/core_catalog/bindings/number.lm2#L5562)
- [`number\bigint\to_signed_bin_n`](../../docs/core_catalog/bindings/number.lm2#L5563)
- [`number\bigint\to_ubin`](../../docs/core_catalog/bindings/number.lm2#L5564)
- [`number\bigint\to_unsigned_bin`](../../docs/core_catalog/bindings/number.lm2#L5565)
- [`number\bigint\to_unsigned_bin_n`](../../docs/core_catalog/bindings/number.lm2#L5566)
- [`number\bigint\toradix`](../../docs/core_catalog/bindings/number.lm2#L5567)
- [`number\bigint\toradix_n`](../../docs/core_catalog/bindings/number.lm2#L5568)
- [`number\bigint\unpack`](../../docs/core_catalog/bindings/number.lm2#L5570)


<a id="purpose-comparison"></a>
## Сравнение и классификация чисел

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b`, `z`, `Z`, `r` | Сравниваемые целые/рациональные значения; одно значение для предиката. |
| `uv`, `v`, `n`, `d` | Малое целое либо числитель/знаменатель для сравнения с рациональным числом. |
| `ret` | Место для результата проверки в формах с отдельным выходом. |

- [`number\bigint\MP_SIGN`](../../docs/core_catalog/bindings/number.lm2#L5294)
- [`number\bigint\clamp`](../../docs/core_catalog/bindings/number.lm2#L5301)
- [`number\bigint\cmp`](../../docs/core_catalog/bindings/number.lm2#L5304)
- [`number\bigint\cmp_d`](../../docs/core_catalog/bindings/number.lm2#L5305)
- [`number\bigint\cmp_mag`](../../docs/core_catalog/bindings/number.lm2#L5306)
- [`number\bigint\mp_int_compare`](../../docs/core_catalog/bindings/number.lm2#L5387)
- [`number\bigint\mp_int_compare_unsigned`](../../docs/core_catalog/bindings/number.lm2#L5388)
- [`number\bigint\mp_int_compare_uvalue`](../../docs/core_catalog/bindings/number.lm2#L5389)
- [`number\bigint\mp_int_compare_value`](../../docs/core_catalog/bindings/number.lm2#L5390)
- [`number\bigint\mp_int_compare_zero`](../../docs/core_catalog/bindings/number.lm2#L5391)
- [`number\bigint\mp_int_is_even`](../../docs/core_catalog/bindings/number.lm2#L5415) — Проверить, является ли `z` чётным: остаток от деления на 2 равен 0.
- [`number\bigint\mp_int_is_odd`](../../docs/core_catalog/bindings/number.lm2#L5416) — Проверить, является ли `z` нечётным: остаток от деления на 2 равен 1.
- [`number\bigint\mp_int_is_pow2`](../../docs/core_catalog/bindings/number.lm2#L5417)
- [`number\bigint\is_square`](../../docs/core_catalog/bindings/number.lm2#L5365)
- [`number\bigint\iseven`](../../docs/core_catalog/bindings/number.lm2#L5366)
- [`number\bigint\isodd`](../../docs/core_catalog/bindings/number.lm2#L5367)
- [`number\bigint\mp_rat_compare`](../../docs/core_catalog/bindings/number.lm2#L5452)
- [`number\bigint\mp_rat_compare_unsigned`](../../docs/core_catalog/bindings/number.lm2#L5453)
- [`number\bigint\mp_rat_compare_value`](../../docs/core_catalog/bindings/number.lm2#L5454)
- [`number\bigint\mp_rat_compare_zero`](../../docs/core_catalog/bindings/number.lm2#L5455)
- [`number\bigint\mp_rat_is_integer`](../../docs/core_catalog/bindings/number.lm2#L5468) — Проверить, является ли `r` целым числом с каноническим знаменателем 1.
- [`number\bigint\mp_rat_sign`](../../docs/core_catalog/bindings/number.lm2#L5484) — Получить знак `r`.
- [`number\bigint\signed_bin_size`](../../docs/core_catalog/bindings/number.lm2#L5547)
- [`number\bigint\signed_rsh`](../../docs/core_catalog/bindings/number.lm2#L5548)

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

- [`number\bigint\abs`](../../docs/core_catalog/bindings/number.lm2#L5296)
- [`number\bigint\add`](../../docs/core_catalog/bindings/number.lm2#L5297)
- [`number\bigint\add_d`](../../docs/core_catalog/bindings/number.lm2#L5298)
- [`number\bigint\addmod`](../../docs/core_catalog/bindings/number.lm2#L5299)
- [`number\bigint\decr`](../../docs/core_catalog/bindings/number.lm2#L5311)
- [`number\bigint\div`](../../docs/core_catalog/bindings/number.lm2#L5312)
- [`number\bigint\div_2`](../../docs/core_catalog/bindings/number.lm2#L5313)
- [`number\bigint\div_2d`](../../docs/core_catalog/bindings/number.lm2#L5314)
- [`number\bigint\div_3`](../../docs/core_catalog/bindings/number.lm2#L5315)
- [`number\bigint\div_d`](../../docs/core_catalog/bindings/number.lm2#L5316)
- [`number\bigint\incr`](../../docs/core_catalog/bindings/number.lm2#L5349)
- [`number\bigint\mp_int_abs`](../../docs/core_catalog/bindings/number.lm2#L5381) — Записать в `c` модуль `a`.
- [`number\bigint\mp_int_add`](../../docs/core_catalog/bindings/number.lm2#L5382) — Записать в `c` сумму `a` и `b`.
- [`number\bigint\mp_int_add_value`](../../docs/core_catalog/bindings/number.lm2#L5383) — Записать в `c` сумму `a` и `value`.
- [`number\bigint\mp_int_div`](../../docs/core_catalog/bindings/number.lm2#L5395) — Записать в `q` и `r` частное и остаток от `a / b`, так что `a == b*q + r` и `0 <= \|r\| < \|b\|`.
- [`number\bigint\mp_int_div_pow2`](../../docs/core_catalog/bindings/number.lm2#L5396) — Записать в `q` и `r` частное и остаток от `a / 2^p2`.
- [`number\bigint\mp_int_div_value`](../../docs/core_catalog/bindings/number.lm2#L5397) — Записать в `q` и `*r` частное и остаток от `a / value`.
- [`number\bigint\mp_int_mod`](../../docs/core_catalog/bindings/number.lm2#L5419) — Записать в `c` остаток от `a / m`.
- [`number\bigint\mp_int_mod_value`](../../docs/core_catalog/bindings/number.lm2#L5420) — Записать в `*r` остаток от `a / value`.
- [`number\bigint\mp_int_mul`](../../docs/core_catalog/bindings/number.lm2#L5421) — Записать в `c` произведение `a` и `b`.
- [`number\bigint\mp_int_mul_pow2`](../../docs/core_catalog/bindings/number.lm2#L5422) — Записать в `c` произведение `a` и `2^p2`.
- [`number\bigint\mp_int_mul_value`](../../docs/core_catalog/bindings/number.lm2#L5423) — Записать в `c` произведение `a` и `value`.
- [`number\bigint\mp_int_multiply_threshold`](../../docs/core_catalog/bindings/number.lm2#L5424)
- [`number\bigint\mp_int_neg`](../../docs/core_catalog/bindings/number.lm2#L5425) — Записать в `c` значение `a` с противоположным знаком.
- [`number\bigint\mp_int_sqr`](../../docs/core_catalog/bindings/number.lm2#L5434) — Записать в `c` квадрат `a`.
- [`number\bigint\mp_int_sub`](../../docs/core_catalog/bindings/number.lm2#L5437) — Записать в `c` разность `a` и `b`.
- [`number\bigint\mp_int_sub_value`](../../docs/core_catalog/bindings/number.lm2#L5438) — Записать в `c` разность `a` и `value`.
- [`number\bigint\mp_int_zero`](../../docs/core_catalog/bindings/number.lm2#L5446) — Установить `z` в ноль.
- [`number\bigint\mod`](../../docs/core_catalog/bindings/number.lm2#L5374)
- [`number\bigint\mod_2d`](../../docs/core_catalog/bindings/number.lm2#L5375)
- [`number\bigint\mod_d`](../../docs/core_catalog/bindings/number.lm2#L5376)
- [`number\bigint\mul`](../../docs/core_catalog/bindings/number.lm2#L5492)
- [`number\bigint\mul_2`](../../docs/core_catalog/bindings/number.lm2#L5493)
- [`number\bigint\mul_2d`](../../docs/core_catalog/bindings/number.lm2#L5494)
- [`number\bigint\mul_d`](../../docs/core_catalog/bindings/number.lm2#L5495)
- [`number\bigint\mulmod`](../../docs/core_catalog/bindings/number.lm2#L5496)
- [`number\bigint\neg`](../../docs/core_catalog/bindings/number.lm2#L5499)
- [`number\bigint\sqr`](../../docs/core_catalog/bindings/number.lm2#L5549)
- [`number\bigint\sub`](../../docs/core_catalog/bindings/number.lm2#L5553)
- [`number\bigint\sub_d`](../../docs/core_catalog/bindings/number.lm2#L5554)
- [`number\bigint\submod`](../../docs/core_catalog/bindings/number.lm2#L5555)
- [`number\bigint\tc_div_2d`](../../docs/core_catalog/bindings/number.lm2#L5557)
- [`number\bigint\zero`](../../docs/core_catalog/bindings/number.lm2#L5573)


<a id="family-rational-2"></a>
### Рациональные числа

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b` | Входные рациональные числа; в формах `_int` второй операнд — целое число. |
| `c`, `r` | Результат арифметики; `reduce` сокращает `r` на месте. |

- [`number\bigint\mp_rat_abs`](../../docs/core_catalog/bindings/number.lm2#L5447) — Записать в `c` модуль `a`.
- [`number\bigint\mp_rat_add`](../../docs/core_catalog/bindings/number.lm2#L5448) — Записать в `c` сумму `a` и `b`.
- [`number\bigint\mp_rat_add_int`](../../docs/core_catalog/bindings/number.lm2#L5449) — Записать в `c` сумму `a` и целого `b`.
- [`number\bigint\mp_rat_div`](../../docs/core_catalog/bindings/number.lm2#L5461) — Записать в `c` отношение `a / b`, если оно определено.
- [`number\bigint\mp_rat_div_int`](../../docs/core_catalog/bindings/number.lm2#L5462) — Записать в `c` отношение `a / b`, если оно определено.
- [`number\bigint\mp_rat_mul`](../../docs/core_catalog/bindings/number.lm2#L5469) — Записать в `c` произведение `a` и `b`.
- [`number\bigint\mp_rat_mul_int`](../../docs/core_catalog/bindings/number.lm2#L5470) — Записать в `c` произведение `a` и целого `b`.
- [`number\bigint\mp_rat_neg`](../../docs/core_catalog/bindings/number.lm2#L5471) — Записать в `c` модуль `a`.
- [`number\bigint\mp_rat_recip`](../../docs/core_catalog/bindings/number.lm2#L5479) — Записать в `c` величину, обратную `a`, если она определена.
- [`number\bigint\mp_rat_sub`](../../docs/core_catalog/bindings/number.lm2#L5486) — Записать в `c` разность `a` и `b`.
- [`number\bigint\mp_rat_sub_int`](../../docs/core_catalog/bindings/number.lm2#L5487) — Записать в `c` разность `a` и целого `b`.
- [`number\bigint\mp_rat_zero`](../../docs/core_catalog/bindings/number.lm2#L5491) — Установить `r` в ноль.


<a id="purpose-bits"></a>
## Битовые операции и сдвиги

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b` | Целые операнды логической операции; в shift-формах `b` задаёт число битов. |
| `c`, `z` | Место для результата; операции без отдельного назначения меняют переданное число. |

- [`number\bigint\and`](../../docs/core_catalog/bindings/number.lm2#L5300)
- [`number\bigint\cnt_lsb`](../../docs/core_catalog/bindings/number.lm2#L5307)
- [`number\bigint\complement`](../../docs/core_catalog/bindings/number.lm2#L5308)
- [`number\bigint\count_bits`](../../docs/core_catalog/bindings/number.lm2#L5310)
- [`number\bigint\mp_int_count_bits`](../../docs/core_catalog/bindings/number.lm2#L5393)
- [`number\bigint\lshd`](../../docs/core_catalog/bindings/number.lm2#L5373)
- [`number\bigint\or`](../../docs/core_catalog/bindings/number.lm2#L5501)
- [`number\bigint\rshd`](../../docs/core_catalog/bindings/number.lm2#L5531)
- [`number\bigint\tc_and`](../../docs/core_catalog/bindings/number.lm2#L5556)
- [`number\bigint\tc_or`](../../docs/core_catalog/bindings/number.lm2#L5558)
- [`number\bigint\tc_xor`](../../docs/core_catalog/bindings/number.lm2#L5559)
- [`number\bigint\xor`](../../docs/core_catalog/bindings/number.lm2#L5572)

<a id="purpose-rounding"></a>
## Округление и точность

**Аргументы:** `ndigits` — Число машинных цифр, задающее стандартную вместимость вновь создаваемых чисел imath.

- [`number\bigint\mp_int_default_precision`](../../docs/core_catalog/bindings/number.lm2#L5394) — Задать число разрядов, выделяемых по умолчанию для `mp_int`, создаваемого через `mp_int_init_size()` при `prec == 0`.

<a id="purpose-transcendental"></a>
## Степени, корни и специальные функции

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b`, `base` | Основание и показатель степени либо степень извлекаемого корня. |
| `c`, `ret` | Место для результата. |
| `fast` | Выбор ускоренного алгоритма в форме, принимающей этот параметр. |

- [`number\bigint\op_2expt`](../../docs/core_catalog/bindings/number.lm2#L5500)
- [`number\bigint\expt_d`](../../docs/core_catalog/bindings/number.lm2#L5323)
- [`number\bigint\expt_d_ex`](../../docs/core_catalog/bindings/number.lm2#L5324)
- [`number\bigint\expt_n`](../../docs/core_catalog/bindings/number.lm2#L5325)
- [`number\bigint\expt_u32`](../../docs/core_catalog/bindings/number.lm2#L5326)
- [`number\bigint\mp_int_expt`](../../docs/core_catalog/bindings/number.lm2#L5400) — Записать в `c` значение `a` в степени `b`.
- [`number\bigint\mp_int_expt_full`](../../docs/core_catalog/bindings/number.lm2#L5401) — Записать в `c` значение `a` в степени `b`.
- [`number\bigint\mp_int_expt_value`](../../docs/core_catalog/bindings/number.lm2#L5402) — Записать в `c` значение `a` в степени `b`.
- [`number\bigint\mp_int_root`](../../docs/core_catalog/bindings/number.lm2#L5431) — Вычислить корень степени `b` из `a` методом Ньютона и записать в `c` результат с отсечением дробной части к нулю.
- [`number\bigint\mp_int_sqrt`](../../docs/core_catalog/bindings/number.lm2#L5435) — Записать в `c` целую часть квадратного корня из `a`.
- [`number\bigint\log_n`](../../docs/core_catalog/bindings/number.lm2#L5371)
- [`number\bigint\log_u32`](../../docs/core_catalog/bindings/number.lm2#L5372)
- [`number\bigint\n_root`](../../docs/core_catalog/bindings/number.lm2#L5497)
- [`number\bigint\n_root_ex`](../../docs/core_catalog/bindings/number.lm2#L5498)
- [`number\bigint\mp_rat_expt`](../../docs/core_catalog/bindings/number.lm2#L5463) — Записать в `c` значение `a` в степени `b`.
- [`number\bigint\root_n`](../../docs/core_catalog/bindings/number.lm2#L5529)
- [`number\bigint\root_u32`](../../docs/core_catalog/bindings/number.lm2#L5530)
- [`number\bigint\sqrt`](../../docs/core_catalog/bindings/number.lm2#L5551)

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

- [`number\bigint\dr_is_modulus`](../../docs/core_catalog/bindings/number.lm2#L5317)
- [`number\bigint\dr_reduce`](../../docs/core_catalog/bindings/number.lm2#L5318)
- [`number\bigint\dr_setup`](../../docs/core_catalog/bindings/number.lm2#L5319)
- [`number\bigint\exptmod`](../../docs/core_catalog/bindings/number.lm2#L5327)
- [`number\bigint\exteuclid`](../../docs/core_catalog/bindings/number.lm2#L5328)
- [`number\bigint\gcd`](../../docs/core_catalog/bindings/number.lm2#L5333)
- [`number\bigint\mp_int_divisible_value`](../../docs/core_catalog/bindings/number.lm2#L5398) — Проверить, делится ли `a` на `v` без остатка.
- [`number\bigint\mp_int_egcd`](../../docs/core_catalog/bindings/number.lm2#L5399) — Записать в `c` наибольший общий делитель `a` и `b`, а в `x` и `y` — коэффициенты тождества Безу `gcd(a, b) = ax + by`.
- [`number\bigint\mp_int_exptmod`](../../docs/core_catalog/bindings/number.lm2#L5403) — Записать в `c` значение `a` в степени `b` по модулю `m`.
- [`number\bigint\mp_int_exptmod_bvalue`](../../docs/core_catalog/bindings/number.lm2#L5404) — Записать в `c` значение `value` в степени `b` по модулю `m`.
- [`number\bigint\mp_int_exptmod_evalue`](../../docs/core_catalog/bindings/number.lm2#L5405) — Записать в `c` значение `a` в степени `value` по модулю `m`.
- [`number\bigint\mp_int_exptmod_known`](../../docs/core_catalog/bindings/number.lm2#L5406) — Записать в `c` значение `a` в степени `b` по модулю `m`, используя заранее вычисленную константу редукции Барретта `mu`.
- [`number\bigint\mp_int_gcd`](../../docs/core_catalog/bindings/number.lm2#L5408) — Записать в `c` наибольший общий делитель `a` и `b`.
- [`number\bigint\mp_int_invmod`](../../docs/core_catalog/bindings/number.lm2#L5414) — Записать в `c` мультипликативную обратную величину для `a` по модулю `m`, если она существует.
- [`number\bigint\mp_int_lcm`](../../docs/core_catalog/bindings/number.lm2#L5418) — Записать в `c` наименьшее общее кратное `a` и `b`.
- [`number\bigint\mp_int_redux_const`](../../docs/core_catalog/bindings/number.lm2#L5430) — Записать в `c` константу редукции Барретта для модуля `m`.
- [`number\bigint\invmod`](../../docs/core_catalog/bindings/number.lm2#L5364)
- [`number\bigint\jacobi`](../../docs/core_catalog/bindings/number.lm2#L5368)
- [`number\bigint\kronecker`](../../docs/core_catalog/bindings/number.lm2#L5369)
- [`number\bigint\lcm`](../../docs/core_catalog/bindings/number.lm2#L5370)
- [`number\bigint\montgomery_calc_normalization`](../../docs/core_catalog/bindings/number.lm2#L5377)
- [`number\bigint\montgomery_reduce`](../../docs/core_catalog/bindings/number.lm2#L5378)
- [`number\bigint\montgomery_setup`](../../docs/core_catalog/bindings/number.lm2#L5379)
- [`number\bigint\prime_fermat`](../../docs/core_catalog/bindings/number.lm2#L5504)
- [`number\bigint\prime_frobenius_underwood`](../../docs/core_catalog/bindings/number.lm2#L5505)
- [`number\bigint\prime_is_divisible`](../../docs/core_catalog/bindings/number.lm2#L5506)
- [`number\bigint\prime_is_prime`](../../docs/core_catalog/bindings/number.lm2#L5507)
- [`number\bigint\prime_miller_rabin`](../../docs/core_catalog/bindings/number.lm2#L5508)
- [`number\bigint\prime_next_prime`](../../docs/core_catalog/bindings/number.lm2#L5509)
- [`number\bigint\prime_rabin_miller_trials`](../../docs/core_catalog/bindings/number.lm2#L5510)
- [`number\bigint\prime_rand`](../../docs/core_catalog/bindings/number.lm2#L5511)
- [`number\bigint\prime_random_ex`](../../docs/core_catalog/bindings/number.lm2#L5512)
- [`number\bigint\prime_strong_lucas_selfridge`](../../docs/core_catalog/bindings/number.lm2#L5513)
- [`number\bigint\reduce`](../../docs/core_catalog/bindings/number.lm2#L5521)
- [`number\bigint\reduce_2k`](../../docs/core_catalog/bindings/number.lm2#L5522)
- [`number\bigint\reduce_2k_l`](../../docs/core_catalog/bindings/number.lm2#L5523)
- [`number\bigint\reduce_2k_setup`](../../docs/core_catalog/bindings/number.lm2#L5524)
- [`number\bigint\reduce_2k_setup_l`](../../docs/core_catalog/bindings/number.lm2#L5525)
- [`number\bigint\reduce_is_2k`](../../docs/core_catalog/bindings/number.lm2#L5526)
- [`number\bigint\reduce_is_2k_l`](../../docs/core_catalog/bindings/number.lm2#L5527)
- [`number\bigint\reduce_setup`](../../docs/core_catalog/bindings/number.lm2#L5528)
- [`number\bigint\sqrmod`](../../docs/core_catalog/bindings/number.lm2#L5550)
- [`number\bigint\sqrtmod_prime`](../../docs/core_catalog/bindings/number.lm2#L5552)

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

- [`number\bigint\mp_rat_reduce`](../../docs/core_catalog/bindings/number.lm2#L5480) — Сократить дробь `r` на месте и привести к каноническому виду.


<a id="purpose-random"></a>
## Случайные числа и распределения

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `digits` | Назначение для случайного целого и число машинных цифр результата. |
| `r`, `source` | Объект/функция источника случайных данных, выбираемые конкретной формой. |

- [`number\bigint\rand`](../../docs/core_catalog/bindings/number.lm2#L5515)
- [`number\bigint\rand_digit`](../../docs/core_catalog/bindings/number.lm2#L5516)
- [`number\bigint\rand_source`](../../docs/core_catalog/bindings/number.lm2#L5517)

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

- [`number\bigint\MP_ALLOC`](../../docs/core_catalog/bindings/number.lm2#L5290)
- [`number\bigint\MP_DIGITS`](../../docs/core_catalog/bindings/number.lm2#L5292)
- [`number\bigint\MP_USED`](../../docs/core_catalog/bindings/number.lm2#L5295)
- [`number\bigint\clear`](../../docs/core_catalog/bindings/number.lm2#L5302)
- [`number\bigint\clear_multi`](../../docs/core_catalog/bindings/number.lm2#L5303)
- [`number\bigint\copy`](../../docs/core_catalog/bindings/number.lm2#L5309)
- [`number\bigint\exch`](../../docs/core_catalog/bindings/number.lm2#L5321)
- [`number\bigint\grow`](../../docs/core_catalog/bindings/number.lm2#L5347)
- [`number\bigint\init`](../../docs/core_catalog/bindings/number.lm2#L5350)
- [`number\bigint\init_copy`](../../docs/core_catalog/bindings/number.lm2#L5351)
- [`number\bigint\init_i32`](../../docs/core_catalog/bindings/number.lm2#L5352)
- [`number\bigint\init_i64`](../../docs/core_catalog/bindings/number.lm2#L5353)
- [`number\bigint\init_l`](../../docs/core_catalog/bindings/number.lm2#L5354)
- [`number\bigint\init_ll`](../../docs/core_catalog/bindings/number.lm2#L5355)
- [`number\bigint\init_multi`](../../docs/core_catalog/bindings/number.lm2#L5356)
- [`number\bigint\init_set`](../../docs/core_catalog/bindings/number.lm2#L5357)
- [`number\bigint\init_set_int`](../../docs/core_catalog/bindings/number.lm2#L5358)
- [`number\bigint\init_size`](../../docs/core_catalog/bindings/number.lm2#L5359)
- [`number\bigint\init_u32`](../../docs/core_catalog/bindings/number.lm2#L5360)
- [`number\bigint\init_u64`](../../docs/core_catalog/bindings/number.lm2#L5361)
- [`number\bigint\init_ul`](../../docs/core_catalog/bindings/number.lm2#L5362)
- [`number\bigint\init_ull`](../../docs/core_catalog/bindings/number.lm2#L5363)
- [`number\bigint\mp_int_alloc`](../../docs/core_catalog/bindings/number.lm2#L5384) — Выделить в куче новый `mpz_t` с нулевым значением; при ошибке вернуть `NULL`.
- [`number\bigint\mp_int_clear`](../../docs/core_catalog/bindings/number.lm2#L5386) — Освободить память, используемую `z`.
- [`number\bigint\mp_int_copy`](../../docs/core_catalog/bindings/number.lm2#L5392) — Заменить `c` копией значения `a`.
- [`number\bigint\mp_int_free`](../../docs/core_catalog/bindings/number.lm2#L5407) — Освободить память `z` и сам объект `z`.
- [`number\bigint\mp_int_init`](../../docs/core_catalog/bindings/number.lm2#L5409) — Инициализировать `z` с точностью в 1 разряд и нулевым значением.
- [`number\bigint\mp_int_init_copy`](../../docs/core_catalog/bindings/number.lm2#L5410) — Инициализировать `z` копией уже инициализированного `old`.
- [`number\bigint\mp_int_init_size`](../../docs/core_catalog/bindings/number.lm2#L5411) — Инициализировать `z` нулём, выделив не менее `prec` разрядов.
- [`number\bigint\mp_int_init_uvalue`](../../docs/core_catalog/bindings/number.lm2#L5412) — Инициализировать `z` указанным беззнаковым `value` с точностью по умолчанию.
- [`number\bigint\mp_int_init_value`](../../docs/core_catalog/bindings/number.lm2#L5413) — Инициализировать `z` указанным знаковым `value` с точностью по умолчанию.
- [`number\bigint\mp_int_swap`](../../docs/core_catalog/bindings/number.lm2#L5439) — Обменять значения и память `a` и `c`.
- [`number\bigint\radix_size`](../../docs/core_catalog/bindings/number.lm2#L5514)
- [`number\bigint\sbin_size`](../../docs/core_catalog/bindings/number.lm2#L5532)
- [`number\bigint\shrink`](../../docs/core_catalog/bindings/number.lm2#L5546)
- [`number\bigint\ubin_size`](../../docs/core_catalog/bindings/number.lm2#L5569)
- [`number\bigint\unsigned_bin_size`](../../docs/core_catalog/bindings/number.lm2#L5571)


<a id="family-rational-4"></a>
### Рациональные числа

| Аргументы | Назначение и использование |
| --- | --- |
| `r`, `a`, `c`, `old` | Рациональное число для управления памятью, источник копирования или два обмениваемых объекта. |
| `n_prec`, `d_prec` | Резервируемое число машинных цифр числителя и знаменателя. |

- [`number\bigint\mp_rat_alloc`](../../docs/core_catalog/bindings/number.lm2#L5450) — Выделить в куче новый `mpq_t` с нулевым значением; при ошибке вернуть `NULL`.
- [`number\bigint\mp_rat_clear`](../../docs/core_catalog/bindings/number.lm2#L5451) — Освободить память, используемую `r`.
- [`number\bigint\mp_rat_copy`](../../docs/core_catalog/bindings/number.lm2#L5456) — Записать в `c` копию значения `a`.
- [`number\bigint\mp_rat_free`](../../docs/core_catalog/bindings/number.lm2#L5464) — Освободить память `r` и сам объект `r`.
- [`number\bigint\mp_rat_init`](../../docs/core_catalog/bindings/number.lm2#L5465) — Инициализировать `r` с точностью в 1 разряд и нулевым значением.
- [`number\bigint\mp_rat_init_copy`](../../docs/core_catalog/bindings/number.lm2#L5466) — Инициализировать `r` копией уже инициализированного `old`.
- [`number\bigint\mp_rat_init_size`](../../docs/core_catalog/bindings/number.lm2#L5467) — Инициализировать `r` нулём, выделив не менее `n_prec` разрядов для числителя и `d_prec` для знаменателя.


[Все группы операторов](../operators.ru.md)
