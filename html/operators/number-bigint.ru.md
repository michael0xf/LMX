# Целые произвольной точности

Целые произвольной точности — библиотеки imath и LibTomMath.

[Все группы операторов](../operators.ru.md)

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

- `number\bigint\MP_DENOM_P`
- `number\bigint\MP_NUMER_P`
- `number\bigint\mp_rat_decimal_len` — Получить требуемый размер буфера в байтах для преобразования `r` через `mp_rat_to_decimal()` с заданными `radix` и `prec`.
- `number\bigint\mp_rat_decompose` — Записать в `ipart` целую часть `r`, а в `fpart` — разность `r - ipart`.
- `number\bigint\mp_rat_denom` — Записать в `z` копию знаменателя `r`.
- `number\bigint\mp_rat_denom_ref`
- `number\bigint\mp_rat_numer` — Записать в `z` копию числителя `r`.
- `number\bigint\mp_rat_numer_ref`
- `number\bigint\mp_rat_read_cdecimal` — Прочитать в `r` число из строки `str` с завершающим нулём в формате `"z.ffff"`, включая знак.
- `number\bigint\mp_rat_read_cstring` — Прочитать в `r` число из строки `str` с завершающим нулём в формате `"n/d"`, включая знак.
- `number\bigint\mp_rat_read_decimal` — Прочитать в `r` число из строки `str` с завершающим нулём в формате `"z.ffff"`, включая знак.
- `number\bigint\mp_rat_read_string` — Прочитать в `r` число из строки `str` с завершающим нулём в формате `"n/d"`, включая знак.
- `number\bigint\mp_rat_read_ustring` — Прочитать в `r` число из строки `str` с завершающим нулём: целое `n`, дробь `n/d` или число `z.ffff`; перед числом допустим знак.
- `number\bigint\mp_rat_set` — Записать в `r` отношение знаковых `numer` и `denom`.
- `number\bigint\mp_rat_set_uvalue` — Записать в `r` отношение беззнаковых `numer` и `denom`.
- `number\bigint\mp_rat_set_value` — Записать в `r` отношение знаковых `numer` и `denom`.
- `number\bigint\mp_rat_string_len` — Получить минимальное число символов для записи `r` строкой с основанием `radix` и завершающим нулём.
- `number\bigint\mp_rat_to_decimal` — Преобразовать `r` в позиционную запись с дробной частью и заданным основанием, записав в выходной буфер не более `limit` байтов.
- `number\bigint\mp_rat_to_ints` — Проверить, представимы ли числитель и знаменатель `r` малыми знаковыми целыми; если да, записать их в `num` и `den`.
- `number\bigint\mp_rat_to_string` — Преобразовать `r` в строку `"n/d"` с завершающим нулём, записав в `str` не более `limit` байтов; `n` и `d` записываются в заданной системе счисления.


<a id="family-integers"></a>
### Целые числа

- `number\bigint\mp_error_string`
- `number\bigint\mp_error_to_string`
- `number\bigint\mp_export`
- `number\bigint\mp_fread`
- `number\bigint\mp_from_sbin`
- `number\bigint\mp_from_ubin`
- `number\bigint\mp_fwrite`
- `number\bigint\mp_get_bit`
- `number\bigint\mp_get_double`
- `number\bigint\mp_get_i32`
- `number\bigint\mp_get_i64`
- `number\bigint\mp_get_int`
- `number\bigint\mp_get_l`
- `number\bigint\mp_get_ll`
- `number\bigint\mp_get_long`
- `number\bigint\mp_get_long_long`
- `number\bigint\mp_get_mag_u32`
- `number\bigint\mp_get_mag_u64`
- `number\bigint\mp_get_mag_ul`
- `number\bigint\mp_get_mag_ull`
- `number\bigint\mp_import`
- `number\bigint\mp_int_binary_len`
- `number\bigint\mp_int_read_binary` — Прочитать из `buf` длиной `len` двоичное число в дополнительном коде и записать в `z`.
- `number\bigint\mp_int_read_cstring` — Прочитать в `z` ASCII-цифры с основанием `radix` из строки `str` с завершающим нулём.
- `number\bigint\mp_int_read_string` — Прочитать в `z` ASCII-цифры с основанием `radix` из строки `str` с завершающим нулём.
- `number\bigint\mp_int_read_unsigned` — Прочитать из `buf` длиной `len` беззнаковое двоичное число и записать в `z`.
- `number\bigint\mp_int_set_uvalue` — Записать в `z` заданное беззнаковое `value`.
- `number\bigint\mp_int_set_value` — Записать в `z` заданное знаковое `value`.
- `number\bigint\mp_int_string_len` — Получить минимальное число символов для записи `z` строкой с основанием `radix` и завершающим нулём.
- `number\bigint\mp_int_to_binary` — Преобразовать `z` в двоичное представление в дополнительном коде, записав в `buf` не более `limit` байтов.
- `number\bigint\mp_int_to_int`
- `number\bigint\mp_int_to_string` — Преобразовать `z` в строку с основанием `radix`, записав в `str` не более `limit` символов, включая завершающий `NUL`.
- `number\bigint\mp_int_to_uint`
- `number\bigint\mp_int_to_unsigned` — Преобразовать модуль `z` в беззнаковое двоичное представление, записав в `buf` не более `limit` байтов.
- `number\bigint\mp_int_unsigned_len`
- `number\bigint\mp_pack`
- `number\bigint\mp_pack_count`
- `number\bigint\mp_read_radix`
- `number\bigint\mp_read_signed_bin`
- `number\bigint\mp_read_unsigned_bin`
- `number\bigint\mp_set`
- `number\bigint\mp_set_double`
- `number\bigint\mp_set_i32`
- `number\bigint\mp_set_i64`
- `number\bigint\mp_set_int`
- `number\bigint\mp_set_l`
- `number\bigint\mp_set_ll`
- `number\bigint\mp_set_long`
- `number\bigint\mp_set_long_long`
- `number\bigint\mp_set_u32`
- `number\bigint\mp_set_u64`
- `number\bigint\mp_set_ul`
- `number\bigint\mp_set_ull`
- `number\bigint\mp_to_radix`
- `number\bigint\mp_to_sbin`
- `number\bigint\mp_to_signed_bin`
- `number\bigint\mp_to_signed_bin_n`
- `number\bigint\mp_to_ubin`
- `number\bigint\mp_to_unsigned_bin`
- `number\bigint\mp_to_unsigned_bin_n`
- `number\bigint\mp_toradix`
- `number\bigint\mp_toradix_n`
- `number\bigint\mp_unpack`


<a id="purpose-comparison"></a>
## Сравнение и классификация чисел

- `number\bigint\MP_SIGN`
- `number\bigint\mp_clamp`
- `number\bigint\mp_cmp`
- `number\bigint\mp_cmp_d`
- `number\bigint\mp_cmp_mag`
- `number\bigint\mp_int_compare`
- `number\bigint\mp_int_compare_unsigned`
- `number\bigint\mp_int_compare_uvalue`
- `number\bigint\mp_int_compare_value`
- `number\bigint\mp_int_compare_zero`
- `number\bigint\mp_int_is_even` — Проверить, является ли `z` чётным: остаток от деления на 2 равен 0.
- `number\bigint\mp_int_is_odd` — Проверить, является ли `z` нечётным: остаток от деления на 2 равен 1.
- `number\bigint\mp_int_is_pow2`
- `number\bigint\mp_is_square`
- `number\bigint\mp_iseven`
- `number\bigint\mp_isodd`
- `number\bigint\mp_rat_compare`
- `number\bigint\mp_rat_compare_unsigned`
- `number\bigint\mp_rat_compare_value`
- `number\bigint\mp_rat_compare_zero`
- `number\bigint\mp_rat_is_integer` — Проверить, является ли `r` целым числом с каноническим знаменателем 1.
- `number\bigint\mp_rat_sign` — Получить знак `r`.
- `number\bigint\mp_signed_bin_size`
- `number\bigint\mp_signed_rsh`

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

- `number\bigint\mp_abs`
- `number\bigint\mp_add`
- `number\bigint\mp_add_d`
- `number\bigint\mp_addmod`
- `number\bigint\mp_decr`
- `number\bigint\mp_div`
- `number\bigint\mp_div_2`
- `number\bigint\mp_div_2d`
- `number\bigint\mp_div_3`
- `number\bigint\mp_div_d`
- `number\bigint\mp_incr`
- `number\bigint\mp_int_abs` — Записать в `c` модуль `a`.
- `number\bigint\mp_int_add` — Записать в `c` сумму `a` и `b`.
- `number\bigint\mp_int_add_value` — Записать в `c` сумму `a` и `value`.
- `number\bigint\mp_int_div` — Записать в `q` и `r` частное и остаток от `a / b`, так что `a == b*q + r` и `0 <= \|r\| < \|b\|`.
- `number\bigint\mp_int_div_pow2` — Записать в `q` и `r` частное и остаток от `a / 2^p2`.
- `number\bigint\mp_int_div_value` — Записать в `q` и `*r` частное и остаток от `a / value`.
- `number\bigint\mp_int_mod` — Записать в `c` остаток от `a / m`.
- `number\bigint\mp_int_mod_value` — Записать в `*r` остаток от `a / value`.
- `number\bigint\mp_int_mul` — Записать в `c` произведение `a` и `b`.
- `number\bigint\mp_int_mul_pow2` — Записать в `c` произведение `a` и `2^p2`.
- `number\bigint\mp_int_mul_value` — Записать в `c` произведение `a` и `value`.
- `number\bigint\mp_int_multiply_threshold`
- `number\bigint\mp_int_neg` — Записать в `c` значение `a` с противоположным знаком.
- `number\bigint\mp_int_sqr` — Записать в `c` квадрат `a`.
- `number\bigint\mp_int_sub` — Записать в `c` разность `a` и `b`.
- `number\bigint\mp_int_sub_value` — Записать в `c` разность `a` и `value`.
- `number\bigint\mp_int_zero` — Установить `z` в ноль.
- `number\bigint\mp_mod`
- `number\bigint\mp_mod_2d`
- `number\bigint\mp_mod_d`
- `number\bigint\mp_mul`
- `number\bigint\mp_mul_2`
- `number\bigint\mp_mul_2d`
- `number\bigint\mp_mul_d`
- `number\bigint\mp_mulmod`
- `number\bigint\mp_neg`
- `number\bigint\mp_sqr`
- `number\bigint\mp_sub`
- `number\bigint\mp_sub_d`
- `number\bigint\mp_submod`
- `number\bigint\mp_tc_div_2d`
- `number\bigint\mp_zero`


<a id="family-rational-2"></a>
### Рациональные числа

- `number\bigint\mp_rat_abs` — Записать в `c` модуль `a`.
- `number\bigint\mp_rat_add` — Записать в `c` сумму `a` и `b`.
- `number\bigint\mp_rat_add_int` — Записать в `c` сумму `a` и целого `b`.
- `number\bigint\mp_rat_div` — Записать в `c` отношение `a / b`, если оно определено.
- `number\bigint\mp_rat_div_int` — Записать в `c` отношение `a / b`, если оно определено.
- `number\bigint\mp_rat_mul` — Записать в `c` произведение `a` и `b`.
- `number\bigint\mp_rat_mul_int` — Записать в `c` произведение `a` и целого `b`.
- `number\bigint\mp_rat_neg` — Записать в `c` модуль `a`.
- `number\bigint\mp_rat_recip` — Записать в `c` величину, обратную `a`, если она определена.
- `number\bigint\mp_rat_sub` — Записать в `c` разность `a` и `b`.
- `number\bigint\mp_rat_sub_int` — Записать в `c` разность `a` и целого `b`.
- `number\bigint\mp_rat_zero` — Установить `r` в ноль.


<a id="purpose-bits"></a>
## Битовые операции и сдвиги

- `number\bigint\mp_and`
- `number\bigint\mp_cnt_lsb`
- `number\bigint\mp_complement`
- `number\bigint\mp_count_bits`
- `number\bigint\mp_int_count_bits`
- `number\bigint\mp_lshd`
- `number\bigint\mp_or`
- `number\bigint\mp_rshd`
- `number\bigint\mp_tc_and`
- `number\bigint\mp_tc_or`
- `number\bigint\mp_tc_xor`
- `number\bigint\mp_xor`

<a id="purpose-rounding"></a>
## Округление и точность

- `number\bigint\mp_int_default_precision` — Задать число разрядов, выделяемых по умолчанию для `mp_int`, создаваемого через `mp_int_init_size()` при `prec == 0`.

<a id="purpose-transcendental"></a>
## Степени, корни и специальные функции

- `number\bigint\mp_2expt`
- `number\bigint\mp_expt_d`
- `number\bigint\mp_expt_d_ex`
- `number\bigint\mp_expt_n`
- `number\bigint\mp_expt_u32`
- `number\bigint\mp_int_expt` — Записать в `c` значение `a` в степени `b`.
- `number\bigint\mp_int_expt_full` — Записать в `c` значение `a` в степени `b`.
- `number\bigint\mp_int_expt_value` — Записать в `c` значение `a` в степени `b`.
- `number\bigint\mp_int_root` — Вычислить корень степени `b` из `a` методом Ньютона и записать в `c` результат с отсечением дробной части к нулю.
- `number\bigint\mp_int_sqrt` — Записать в `c` целую часть квадратного корня из `a`.
- `number\bigint\mp_log_n`
- `number\bigint\mp_log_u32`
- `number\bigint\mp_n_root`
- `number\bigint\mp_n_root_ex`
- `number\bigint\mp_rat_expt` — Записать в `c` значение `a` в степени `b`.
- `number\bigint\mp_root_n`
- `number\bigint\mp_root_u32`
- `number\bigint\mp_sqrt`

<a id="purpose-number-theory"></a>
## Делимость, простые числа и комбинаторика

Здесь находятся НОД, обратные элементы и арифметика по модулю, проверка простоты и выбор параметров вероятностных проверок. Модуль и число раундов передаются явно там, где этого требует метод.


<a id="family-integers-3"></a>
### Целые числа

- `number\bigint\mp_dr_is_modulus`
- `number\bigint\mp_dr_reduce`
- `number\bigint\mp_dr_setup`
- `number\bigint\mp_exptmod`
- `number\bigint\mp_exteuclid`
- `number\bigint\mp_gcd`
- `number\bigint\mp_int_divisible_value` — Проверить, делится ли `a` на `v` без остатка.
- `number\bigint\mp_int_egcd` — Записать в `c` наибольший общий делитель `a` и `b`, а в `x` и `y` — коэффициенты тождества Безу `gcd(a, b) = ax + by`.
- `number\bigint\mp_int_exptmod` — Записать в `c` значение `a` в степени `b` по модулю `m`.
- `number\bigint\mp_int_exptmod_bvalue` — Записать в `c` значение `value` в степени `b` по модулю `m`.
- `number\bigint\mp_int_exptmod_evalue` — Записать в `c` значение `a` в степени `value` по модулю `m`.
- `number\bigint\mp_int_exptmod_known` — Записать в `c` значение `a` в степени `b` по модулю `m`, используя заранее вычисленную константу редукции Барретта `mu`.
- `number\bigint\mp_int_gcd` — Записать в `c` наибольший общий делитель `a` и `b`.
- `number\bigint\mp_int_invmod` — Записать в `c` мультипликативную обратную величину для `a` по модулю `m`, если она существует.
- `number\bigint\mp_int_lcm` — Записать в `c` наименьшее общее кратное `a` и `b`.
- `number\bigint\mp_int_redux_const` — Записать в `c` константу редукции Барретта для модуля `m`.
- `number\bigint\mp_invmod`
- `number\bigint\mp_jacobi`
- `number\bigint\mp_kronecker`
- `number\bigint\mp_lcm`
- `number\bigint\mp_montgomery_calc_normalization`
- `number\bigint\mp_montgomery_reduce`
- `number\bigint\mp_montgomery_setup`
- `number\bigint\mp_prime_fermat`
- `number\bigint\mp_prime_frobenius_underwood`
- `number\bigint\mp_prime_is_divisible`
- `number\bigint\mp_prime_is_prime`
- `number\bigint\mp_prime_miller_rabin`
- `number\bigint\mp_prime_next_prime`
- `number\bigint\mp_prime_rabin_miller_trials`
- `number\bigint\mp_prime_rand`
- `number\bigint\mp_prime_random_ex`
- `number\bigint\mp_prime_strong_lucas_selfridge`
- `number\bigint\mp_reduce`
- `number\bigint\mp_reduce_2k`
- `number\bigint\mp_reduce_2k_l`
- `number\bigint\mp_reduce_2k_setup`
- `number\bigint\mp_reduce_2k_setup_l`
- `number\bigint\mp_reduce_is_2k`
- `number\bigint\mp_reduce_is_2k_l`
- `number\bigint\mp_reduce_setup`
- `number\bigint\mp_sqrmod`
- `number\bigint\mp_sqrtmod_prime`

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

- `number\bigint\mp_rat_reduce` — Сократить дробь `r` на месте и привести к каноническому виду.


<a id="purpose-random"></a>
## Случайные числа и распределения

- `number\bigint\mp_rand`
- `number\bigint\mp_rand_digit`
- `number\bigint\mp_rand_source`

<a id="purpose-context"></a>
## Контексты, память и диагностика


<a id="family-integers-4"></a>
### Целые числа

- `number\bigint\MP_ALLOC`
- `number\bigint\MP_DIGITS`
- `number\bigint\MP_USED`
- `number\bigint\mp_clear`
- `number\bigint\mp_clear_multi`
- `number\bigint\mp_copy`
- `number\bigint\mp_exch`
- `number\bigint\mp_grow`
- `number\bigint\mp_init`
- `number\bigint\mp_init_copy`
- `number\bigint\mp_init_i32`
- `number\bigint\mp_init_i64`
- `number\bigint\mp_init_l`
- `number\bigint\mp_init_ll`
- `number\bigint\mp_init_multi`
- `number\bigint\mp_init_set`
- `number\bigint\mp_init_set_int`
- `number\bigint\mp_init_size`
- `number\bigint\mp_init_u32`
- `number\bigint\mp_init_u64`
- `number\bigint\mp_init_ul`
- `number\bigint\mp_init_ull`
- `number\bigint\mp_int_alloc` — Выделить в куче новый `mpz_t` с нулевым значением; при ошибке вернуть `NULL`.
- `number\bigint\mp_int_clear` — Освободить память, используемую `z`.
- `number\bigint\mp_int_copy` — Заменить `c` копией значения `a`.
- `number\bigint\mp_int_free` — Освободить память `z` и сам объект `z`.
- `number\bigint\mp_int_init` — Инициализировать `z` с точностью в 1 разряд и нулевым значением.
- `number\bigint\mp_int_init_copy` — Инициализировать `z` копией уже инициализированного `old`.
- `number\bigint\mp_int_init_size` — Инициализировать `z` нулём, выделив не менее `prec` разрядов.
- `number\bigint\mp_int_init_uvalue` — Инициализировать `z` указанным беззнаковым `value` с точностью по умолчанию.
- `number\bigint\mp_int_init_value` — Инициализировать `z` указанным знаковым `value` с точностью по умолчанию.
- `number\bigint\mp_int_swap` — Обменять значения и память `a` и `c`.
- `number\bigint\mp_radix_size`
- `number\bigint\mp_sbin_size`
- `number\bigint\mp_shrink`
- `number\bigint\mp_ubin_size`
- `number\bigint\mp_unsigned_bin_size`


<a id="family-rational-4"></a>
### Рациональные числа

- `number\bigint\mp_rat_alloc` — Выделить в куче новый `mpq_t` с нулевым значением; при ошибке вернуть `NULL`.
- `number\bigint\mp_rat_clear` — Освободить память, используемую `r`.
- `number\bigint\mp_rat_copy` — Записать в `c` копию значения `a`.
- `number\bigint\mp_rat_free` — Освободить память `r` и сам объект `r`.
- `number\bigint\mp_rat_init` — Инициализировать `r` с точностью в 1 разряд и нулевым значением.
- `number\bigint\mp_rat_init_copy` — Инициализировать `r` копией уже инициализированного `old`.
- `number\bigint\mp_rat_init_size` — Инициализировать `r` нулём, выделив не менее `n_prec` разрядов для числителя и `d_prec` для знаменателя.


[Все группы операторов](../operators.ru.md)
