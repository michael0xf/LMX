# Arbitrary-precision integers

Arbitrary-precision integers — the imath and LibTomMath libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `number\bigint`.

Arbitrary-precision integers and rationals have their own storage. Initialize inputs and destinations, perform conversion or arithmetic, then clear each created object. Text-buffer size depends on the selected radix.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| LibTomMath | [Help](../../docs/core_catalog/bindings/base_libtommath.help.lmx) | [Adapters](../../docs/core_catalog/bindings/base_libtommath.lm3) | Arbitrary-precision signed integers with explicit initialization and cleanup. |
| imath | [Help](../../docs/core_catalog/bindings/numeric_extra_imath.help.lmx) | [Adapters](../../docs/core_catalog/bindings/numeric_extra_imath.lm3) | Arbitrary-precision integer and rational arithmetic with explicit native initialization and clearing. |

## Contents

- [Conversion and formatting](#purpose-conversion)
- [Comparison and number classification](#purpose-comparison)
- [Arithmetic](#purpose-arithmetic)
- [Bit operations and shifts](#purpose-bits)
- [Rounding and precision](#purpose-rounding)
- [Powers, roots and special functions](#purpose-transcendental)
- [Divisibility, primes and combinatorics](#purpose-number-theory)
- [Random numbers and distributions](#purpose-random)
- [Contexts, memory and diagnostics](#purpose-context)

<a id="purpose-conversion"></a>
## Conversion and formatting


<a id="family-rational"></a>
### Rational numbers

| Arguments | Meaning and use |
| --- | --- |
| `r`, `Q` | Rational number with an integer numerator and a nonzero denominator. |
| `numer`, `denom`, `num`, `den`, `ipart`, `fpart`, `z` | Numerator/denominator or decimal parts; getters copy the selected part into `z`, while `_ref` returns the internal number’s address. |
| `str`, `end`, `radix`, `limit` | Text, parse-end position, numeral radix and output-buffer capacity. |
| `prec`, `round` | Fractional decimal places and rounding mode for decimal representation. |

- [`number\bigint\MP_DENOM_P`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1083)
- [`number\bigint\MP_NUMER_P`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1107)
- [`number\bigint\mp_rat_decimal_len`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L2170) — Reports the length in bytes of the buffer needed to convert `r` using the `mp_rat_to_decimal()` function with the specified `radix` and `prec`.
- [`number\bigint\mp_rat_decompose`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L2184) — Sets `ipart` to the integer part of `r` and `fpart` to the difference of `r - ipart`.
- [`number\bigint\mp_rat_denom`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L2198) — Sets `z` to a copy of the denominator of `r`.
- [`number\bigint\mp_rat_denom_ref`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L2211)
- [`number\bigint\mp_rat_numer`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L2369) — Sets `z` to a copy of the numerator of `r`.
- [`number\bigint\mp_rat_numer_ref`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L2382)
- [`number\bigint\mp_rat_read_cdecimal`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L2394) — Sets `r` to the value represented by a zero-terminated string `str` in the format `"z.ffff"` including a sign flag.
- [`number\bigint\mp_rat_read_cstring`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L2409) — Sets `r` to the value represented by a zero-terminated string `str` in the format `"n/d"` including a sign flag.
- [`number\bigint\mp_rat_read_decimal`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L2424) — Sets `r` to the value represented by a zero-terminated string `str` in the format `"z.ffff"` including a sign flag.
- [`number\bigint\mp_rat_read_string`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L2438) — Sets `r` to the value represented by a zero-terminated string `str` in the format `"n/d"` including a sign flag.
- [`number\bigint\mp_rat_read_ustring`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L2452) — Read `r` from the NUL-terminated string `str`: an integer `n`, a ratio `n/d`, or a number `z.ffff`, each with an optional leading sign.
- [`number\bigint\mp_rat_set`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L2492) — Sets the value of `r` to the ratio of signed `numer` to signed `denom`.
- [`number\bigint\mp_rat_set_uvalue`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L2506) — Sets the value of `r` to the ratio of unsigned `numer` to unsigned `denom`.
- [`number\bigint\mp_rat_set_value`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L2520) — Sets the value of `r` to the ratio of signed `numer` to signed `denom`.
- [`number\bigint\mp_rat_string_len`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L2546) — Reports the minimum number of characters required to represent `r` as a zero-terminated string in the given `radix`.
- [`number\bigint\mp_rat_to_decimal`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L2587) — Converts the value of `r` to a string in decimal-point notation with the specified radix, writing no more than `limit` bytes of data to the given output buffer.
- [`number\bigint\mp_rat_to_ints`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L2604) — Reports whether the numerator and denominator of `r` can be represented as small signed integers, and if so stores the corresponding values to `num` and `den`.
- [`number\bigint\mp_rat_to_string`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L2618) — Converts `r` to a zero-terminated string of the format `"n/d"` with `n` and `d` in the specified radix and writing no more than `limit` bytes to the given output buffer `str`.


<a id="family-integers"></a>
### Integers

| Arguments | Meaning and use |
| --- | --- |
| `a`, `z`, `rop`, `op` | Multiprecision number: reading populates it, writing or extracting a small integer reads it. |
| `str`, `buf`, `size`, `maxlen`, `limit`, `written` | Text/binary buffer, capacity and actual size written. |
| `radix`, `order`, `endian`, `nails`, `count` | Text radix, or word/byte order, skipped high bits per word and binary word count. |
| `stream` | Stream for reading/writing the textual representation. |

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
- [`number\bigint\mp_int_read_binary`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1758) — Reads a 2's complement binary value from `buf` into `z`, where `len` is the length of the buffer.
- [`number\bigint\mp_int_read_cstring`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1772) — Reads a string of ASCII digits in the specified `radix` from the zero terminated `str` provided into `z`.
- [`number\bigint\mp_int_read_string`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1787) — Reads a string of ASCII digits in the specified `radix` from the zero terminated `str` provided into `z`.
- [`number\bigint\mp_int_read_unsigned`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1801) — Reads an unsigned binary value from `buf` into `z`, where `len` is the length of the buffer.
- [`number\bigint\mp_int_set_uvalue`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1842) — Sets `z` to the value of the specified unsigned `value`.
- [`number\bigint\mp_int_set_value`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1855) — Sets `z` to the value of the specified signed `value`.
- [`number\bigint\mp_int_string_len`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1894) — Reports the minimum number of characters required to represent `z` as a zero-terminated string in the given `radix`.
- [`number\bigint\mp_int_to_binary`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1948) — Converts `z` to 2's complement binary, writing at most `limit` bytes into the given `buf`.
- [`number\bigint\mp_int_to_int`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1962)
- [`number\bigint\mp_int_to_string`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1975) — Converts `z` to a zero-terminated string of characters in the specified `radix`, writing at most `limit` characters to `str` including the terminating NUL value.
- [`number\bigint\mp_int_to_uint`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1990)
- [`number\bigint\mp_int_to_unsigned`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L2003) — Converts the magnitude of `z` to unsigned binary, writing at most `limit` bytes into the given `buf`.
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
## Comparison and number classification

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b`, `z`, `Z`, `r` | Integer/rational values being compared; one input for a predicate. |
| `uv`, `v`, `n`, `d` | Small integer or numerator/denominator for comparison with a rational. |
| `ret` | Predicate-result destination in forms with an explicit output. |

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
- [`number\bigint\mp_int_is_even`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1613) — Reports whether `z` is even, having remainder 0 when divided by 2.
- [`number\bigint\mp_int_is_odd`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1625) — Reports whether `z` is odd, having remainder 1 when divided by 2.
- [`number\bigint\mp_int_is_pow2`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1637)
- [`number\bigint\mp_is_square`](../../docs/core_catalog/bindings/base_libtommath.lm3#L2433)
- [`number\bigint\mp_iseven`](../../docs/core_catalog/bindings/base_libtommath.lm3#L2446)
- [`number\bigint\mp_isodd`](../../docs/core_catalog/bindings/base_libtommath.lm3#L2458)
- [`number\bigint\mp_rat_compare`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L2105)
- [`number\bigint\mp_rat_compare_unsigned`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L2118)
- [`number\bigint\mp_rat_compare_value`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L2131)
- [`number\bigint\mp_rat_compare_zero`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L2145)
- [`number\bigint\mp_rat_is_integer`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L2316) — Reports whether `r` is an integer, having canonical denominator 1.
- [`number\bigint\mp_rat_sign`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L2534) — Reports the sign of `r`.
- [`number\bigint\mp_signed_bin_size`](../../docs/core_catalog/bindings/base_libtommath.lm3#L3353)
- [`number\bigint\mp_signed_rsh`](../../docs/core_catalog/bindings/base_libtommath.lm3#L3365)

<a id="example-capi_c005a5e48cc4df6e"></a>
### Example: `number\bigint\mp_int_compare_zero`

Compare an initialized arbitrary-precision integer containing 42 with zero.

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

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `arg_z` | An initialized mp_int whose numeric value is +42, for example from successful mp_int_init_value. |

Conditions of this example:

- The fixture owns the initialized mpz_t and clears it after the borrowed comparison; an mp_int is not a raw machine integer.

The example check expects: `1`.

[LMX example](../../docs/core_catalog/bindings/numeric_extra_imath.help.lmx#L44) · [LMX test](../../docs/core_catalog/bindings/numeric_extra_imath.help.lmx#L61)


<a id="purpose-arithmetic"></a>
## Arithmetic

Integer operations produce an integer or a quotient–remainder pair. Rational operations work with numerator and denominator and require a rational destination type.


<a id="family-integers-2"></a>
### Integers

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b`, `z` | Multiprecision inputs; `set`, `read` and `zero` modify the specified number. |
| `c`, `q`, `r` | Usual destination `c`; division separately writes quotient `q` and remainder `r`. |
| `value`, `p2` | Small integer value or power of two for mixed arithmetic. |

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
- [`number\bigint\mp_int_abs`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1155) — Sets `c` to the absolute value of `a`.
- [`number\bigint\mp_int_add`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1168) — Sets `c` to the sum of `a` and `b`.
- [`number\bigint\mp_int_add_value`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1182) — Sets `c` to the sum of `a` and `value`.
- [`number\bigint\mp_int_div`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1332) — Sets `q` and `r` to the quotient and remainder of `a / b`, so that the equation `a == b*q + r` is satisfied and `0 <= \|r\| < \|b\|`.
- [`number\bigint\mp_int_div_pow2`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1347) — Sets `q` and `r` to the quotient and remainder of `a / 2^p2`.
- [`number\bigint\mp_int_div_value`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1362) — Sets `q` and `*r` to the quotient and remainder of `a / value`.
- [`number\bigint\mp_int_mod`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1663) — Sets `c` to the remainder of `a / m`.
- [`number\bigint\mp_int_mod_value`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1677) — Sets `*r` to the remainder of `a / value`.
- [`number\bigint\mp_int_mul`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1691) — Sets `c` to the product of `a` and `b`.
- [`number\bigint\mp_int_mul_pow2`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1705) — Sets `c` to the product of `a` and `2^p2`.
- [`number\bigint\mp_int_mul_value`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1719) — Sets `c` to the product of `a` and `value`.
- [`number\bigint\mp_int_multiply_threshold`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1733)
- [`number\bigint\mp_int_neg`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1745) — Sets `c` to the additive inverse (negation) of `a`.
- [`number\bigint\mp_int_sqr`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1868) — Sets `c` to the square of `a`.
- [`number\bigint\mp_int_sub`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1907) — Sets `c` to the difference of `a` less `b`.
- [`number\bigint\mp_int_sub_value`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1921) — Sets `c` to the difference of `a` less `value`.
- [`number\bigint\mp_int_zero`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L2029) — Sets `z` to zero.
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
### Rational numbers

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b` | Input rational numbers; in `_int` forms, the second operand is an integer. |
| `c`, `r` | Arithmetic destination; `reduce` reduces `r` in place. |

- [`number\bigint\mp_rat_abs`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L2041) — Sets `c` to the absolute value of `a`.
- [`number\bigint\mp_rat_add`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L2054) — Sets `c` to the sum of `a` and `b`.
- [`number\bigint\mp_rat_add_int`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L2068) — Sets `c` to the sum of `a` and integer `b`.
- [`number\bigint\mp_rat_div`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L2223) — Sets `c` to the ratio `a / b` if that ratio is defined.
- [`number\bigint\mp_rat_div_int`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L2237) — Sets `c` to the ratio `a / b` if that ratio is defined.
- [`number\bigint\mp_rat_mul`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L2328) — Sets `c` to the product of `a` and `b`.
- [`number\bigint\mp_rat_mul_int`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L2342) — Sets `c` to the product of `a` and integer `b`.
- [`number\bigint\mp_rat_neg`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L2356) — Sets `c` to the absolute value of `a`.
- [`number\bigint\mp_rat_recip`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L2467) — Sets `c` to the reciprocal of `a` if the reciprocal is defined.
- [`number\bigint\mp_rat_sub`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L2559) — Sets `c` to the difference of `a` less `b`.
- [`number\bigint\mp_rat_sub_int`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L2573) — Sets `c` to the difference of `a` less integer `b`.
- [`number\bigint\mp_rat_zero`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L2633) — Sets `r` to zero.


<a id="purpose-bits"></a>
## Bit operations and shifts

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b` | Integer bitwise operands; in shift forms, `b` gives the bit count. |
| `c`, `z` | Destination; operations without a separate destination modify the supplied number. |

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
## Rounding and precision

**Arguments:** `ndigits` — Machine-digit count specifying the default storage capacity for newly created imath numbers.

- [`number\bigint\mp_int_default_precision`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1320) — Sets the default number of digits allocated to an `mp_int` constructed by `mp_int_init_size()` with `prec == 0`.

<a id="purpose-transcendental"></a>
## Powers, roots and special functions

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b`, `base` | Base and exponent, or the root degree. |
| `c`, `ret` | Result destination. |
| `fast` | Selects the accelerated algorithm in the form accepting this parameter. |

- [`number\bigint\mp_2expt`](../../docs/core_catalog/bindings/base_libtommath.lm3#L1505)
- [`number\bigint\mp_expt_d`](../../docs/core_catalog/bindings/base_libtommath.lm3#L1880)
- [`number\bigint\mp_expt_d_ex`](../../docs/core_catalog/bindings/base_libtommath.lm3#L1894)
- [`number\bigint\mp_expt_n`](../../docs/core_catalog/bindings/base_libtommath.lm3#L1909)
- [`number\bigint\mp_expt_u32`](../../docs/core_catalog/bindings/base_libtommath.lm3#L1923)
- [`number\bigint\mp_int_expt`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1406) — Sets `c` to the value of `a` raised to the `b` power.
- [`number\bigint\mp_int_expt_full`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1420) — Sets `c` to the value of `a` raised to the `b` power.
- [`number\bigint\mp_int_expt_value`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1434) — Sets `c` to the value of `a` raised to the `b` power.
- [`number\bigint\mp_int_root`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1828) — Set `c` to the `b`th root of `a`, truncated toward zero, using Newton's root-finding algorithm.
- [`number\bigint\mp_int_sqrt`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1881) — Set `c` to the integer part of the square root of `a`.
- [`number\bigint\mp_log_n`](../../docs/core_catalog/bindings/base_libtommath.lm3#L2512)
- [`number\bigint\mp_log_u32`](../../docs/core_catalog/bindings/base_libtommath.lm3#L2526)
- [`number\bigint\mp_n_root`](../../docs/core_catalog/bindings/base_libtommath.lm3#L2705)
- [`number\bigint\mp_n_root_ex`](../../docs/core_catalog/bindings/base_libtommath.lm3#L2719)
- [`number\bigint\mp_rat_expt`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L2251) — Sets `c` to the value of `a` raised to the `b` power.
- [`number\bigint\mp_root_n`](../../docs/core_catalog/bindings/base_libtommath.lm3#L3119)
- [`number\bigint\mp_root_u32`](../../docs/core_catalog/bindings/base_libtommath.lm3#L3133)
- [`number\bigint\mp_sqrt`](../../docs/core_catalog/bindings/base_libtommath.lm3#L3406)

<a id="purpose-number-theory"></a>
## Divisibility, primes and combinatorics

This section covers GCD, inverses and modular arithmetic, primality testing and parameters for probabilistic tests. The modulus and round count are explicit where required by the method.


<a id="family-integers-3"></a>
### Integers

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b`, `n`, `m` | Integer operands; `n`/`m` in modular operations specify the modulus. |
| `c`, `d`, `result`, `x` | Destinations for the computed number, auxiliary coefficients or primality result, as specified by the function. |
| `t`, `size`, `flags` | Primality-test rounds, requested bit width and properties of a generated prime. |
| `mu`, `rho` | Precomputed Barrett/Montgomery reduction coefficients. |

- [`number\bigint\mp_dr_is_modulus`](../../docs/core_catalog/bindings/base_libtommath.lm3#L1798)
- [`number\bigint\mp_dr_reduce`](../../docs/core_catalog/bindings/base_libtommath.lm3#L1810)
- [`number\bigint\mp_dr_setup`](../../docs/core_catalog/bindings/base_libtommath.lm3#L1824)
- [`number\bigint\mp_exptmod`](../../docs/core_catalog/bindings/base_libtommath.lm3#L1937)
- [`number\bigint\mp_exteuclid`](../../docs/core_catalog/bindings/base_libtommath.lm3#L1952)
- [`number\bigint\mp_gcd`](../../docs/core_catalog/bindings/base_libtommath.lm3#L2024)
- [`number\bigint\mp_int_divisible_value`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1377) — Reports whether `a` is divisible by `v`.
- [`number\bigint\mp_int_egcd`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1390) — Sets `c` to the greatest common divisor of `a` and `b`, and sets `x` and `y` to values satisfying Bezout's identity `gcd(a, b) = ax + by`.
- [`number\bigint\mp_int_exptmod`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1448) — Sets `c` to the value of `a` raised to the `b` power, reduced modulo `m`.
- [`number\bigint\mp_int_exptmod_bvalue`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1463) — Sets `c` to the value of `value` raised to the `b` power, modulo `m`.
- [`number\bigint\mp_int_exptmod_evalue`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1478) — Sets `c` to the value of `a` raised to the `value` power, modulo `m`.
- [`number\bigint\mp_int_exptmod_known`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1493) — Sets `c` to the value of `a` raised to the `b` power, reduced modulo `m`, given a precomputed reduction constant `mu` defined for Barrett's modular reduction algorithm.
- [`number\bigint\mp_int_gcd`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1521) — Sets `c` to the greatest common divisor of `a` and `b`.
- [`number\bigint\mp_int_invmod`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1599) — Sets `c` to the multiplicative inverse of `a` modulo `m`, if it exists.
- [`number\bigint\mp_int_lcm`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1649) — Sets `c` to the least common multiple of `a` and `b`.
- [`number\bigint\mp_int_redux_const`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1815) — Sets `c` to the reduction constant for Barrett reduction by modulus `m`.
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
#### Example: `number\bigint\mp_prime_rabin_miller_trials`

Look up the recommended Miller-Rabin trial count for a 2048-bit input.

```lmx
Examples:
    usage:
        int: size 2048
        return: int
        run:
            return: C99Direct_capi_b86a2b9115a978ef\invoke(size := size)
```

In CODE, call this example with concrete arguments:

```lmx
C99Help_base_libtommath\Examples\usage\run(2048)
```

Results in order: `6`.


The example check expects: `6`.

[LMX example](../../docs/core_catalog/bindings/base_libtommath.help.lmx#L43) · [LMX test](../../docs/core_catalog/bindings/base_libtommath.help.lmx#L57)


<a id="family-rational-3"></a>
### Rational numbers

**Arguments:** `r` — Rational number reduced in place to canonical form.

- [`number\bigint\mp_rat_reduce`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L2480) — Reduces `r` in-place to lowest terms and canonical form.


<a id="purpose-random"></a>
## Random numbers and distributions

| Arguments | Meaning and use |
| --- | --- |
| `a`, `digits` | Random-integer destination and result size in machine digits. |
| `r`, `source` | Random-data source object/function selected by the particular form. |

- [`number\bigint\mp_rand`](../../docs/core_catalog/bindings/base_libtommath.lm3#L2935)
- [`number\bigint\mp_rand_digit`](../../docs/core_catalog/bindings/base_libtommath.lm3#L2948)
- [`number\bigint\mp_rand_source`](../../docs/core_catalog/bindings/base_libtommath.lm3#L2960)

<a id="purpose-context"></a>
## Contexts, memory and diagnostics


<a id="family-integers-4"></a>
### Integers

| Arguments | Meaning and use |
| --- | --- |
| `a`, `z`, `Z`, `mp` | Number object to initialize, modify or release. |
| `old`, `b`, `c` | Copy source or the other number in a swap; swapping modifies both objects. |
| `size`, `prec` | Reserved capacity in machine digits, not decimal places. |
| `value`, `uvalue` | Initial signed or unsigned small integer. |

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
- [`number\bigint\mp_int_alloc`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1196) — Allocates a fresh zero-valued `mpz_t` on the heap, returning NULL in case of error.
- [`number\bigint\mp_int_clear`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1219) — Releases the storage used by `z`.
- [`number\bigint\mp_int_copy`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1295) — Replaces the value of `c` with a copy of the value of `a`.
- [`number\bigint\mp_int_free`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1509) — Releases the storage used by `z` and also `z` itself.
- [`number\bigint\mp_int_init`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1535) — Initializes `z` with 1-digit precision and sets it to zero.
- [`number\bigint\mp_int_init_copy`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1547) — Initializes `z` to be a copy of an already-initialized value in `old`.
- [`number\bigint\mp_int_init_size`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1560) — Initializes `z` with at least `prec` digits of storage, and sets it to zero.
- [`number\bigint\mp_int_init_uvalue`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1573) — Initializes `z` to the specified unsigned `value` at default precision.
- [`number\bigint\mp_int_init_value`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1586) — Initializes `z` to the specified signed `value` at default precision.
- [`number\bigint\mp_int_swap`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L1935) — Swaps the values and storage between `a` and `c`.
- [`number\bigint\mp_radix_size`](../../docs/core_catalog/bindings/base_libtommath.lm3#L2921)
- [`number\bigint\mp_sbin_size`](../../docs/core_catalog/bindings/base_libtommath.lm3#L3160)
- [`number\bigint\mp_shrink`](../../docs/core_catalog/bindings/base_libtommath.lm3#L3341)
- [`number\bigint\mp_ubin_size`](../../docs/core_catalog/bindings/base_libtommath.lm3#L3661)
- [`number\bigint\mp_unsigned_bin_size`](../../docs/core_catalog/bindings/base_libtommath.lm3#L3691)


<a id="family-rational-4"></a>
### Rational numbers

| Arguments | Meaning and use |
| --- | --- |
| `r`, `a`, `c`, `old` | Rational number for memory management, copy source or two objects being swapped. |
| `n_prec`, `d_prec` | Reserved machine-digit counts for numerator and denominator. |

- [`number\bigint\mp_rat_alloc`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L2082) — Allocates a fresh zero-valued `mpq_t` on the heap, returning NULL in case of error.
- [`number\bigint\mp_rat_clear`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L2093) — Releases the storage used by `r`.
- [`number\bigint\mp_rat_copy`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L2157) — Sets `c` to a copy of the value of `a`.
- [`number\bigint\mp_rat_free`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L2265) — Releases the storage used by `r` and also `r` itself.
- [`number\bigint\mp_rat_init`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L2277) — Initializes `r` with 1-digit precision and sets it to zero.
- [`number\bigint\mp_rat_init_copy`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L2289) — Initializes `r` to be a copy of an already-initialized value in `old`.
- [`number\bigint\mp_rat_init_size`](../../docs/core_catalog/bindings/numeric_extra_imath.lm3#L2302) — Initializes `r` with at least `n_prec` digits of storage for the numerator and `d_prec` digits of storage for the denominator, and value zero.


[All operator groups](../operators.en.md)
