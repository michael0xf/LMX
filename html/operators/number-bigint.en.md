# Arbitrary-precision integers

Arbitrary-precision integers — the imath and LibTomMath libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `number\bigint`.

Arbitrary-precision integers and rationals have their own storage. Initialize inputs and destinations, perform conversion or arithmetic, then clear each created object. Text-buffer size depends on the selected radix.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| LibTomMath | [Help](../../docs/core_catalog/bindings/base_libtommath.help.lmx) | [Adapters](../../docs/core_catalog/bindings/number.lm2#L2226) | Arbitrary-precision signed integers with explicit initialization and cleanup. |
| imath | [Help](../../docs/core_catalog/bindings/numeric_extra_imath.help.lmx) | [Adapters](../../docs/core_catalog/bindings/number.lm2#L9) | Arbitrary-precision integer and rational arithmetic with explicit native initialization and clearing. |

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

- [`number\bigint\MP_DENOM_P`](../../docs/core_catalog/bindings/number.lm2#L5291)
- [`number\bigint\MP_NUMER_P`](../../docs/core_catalog/bindings/number.lm2#L5293)
- [`number\bigint\mp_rat_decimal_len`](../../docs/core_catalog/bindings/number.lm2#L5457) — Reports the length in bytes of the buffer needed to convert `r` using the `mp_rat_to_decimal()` function with the specified `radix` and `prec`.
- [`number\bigint\mp_rat_decompose`](../../docs/core_catalog/bindings/number.lm2#L5458) — Sets `ipart` to the integer part of `r` and `fpart` to the difference of `r - ipart`.
- [`number\bigint\mp_rat_denom`](../../docs/core_catalog/bindings/number.lm2#L5459) — Sets `z` to a copy of the denominator of `r`.
- [`number\bigint\mp_rat_denom_ref`](../../docs/core_catalog/bindings/number.lm2#L5460)
- [`number\bigint\mp_rat_numer`](../../docs/core_catalog/bindings/number.lm2#L5472) — Sets `z` to a copy of the numerator of `r`.
- [`number\bigint\mp_rat_numer_ref`](../../docs/core_catalog/bindings/number.lm2#L5473)
- [`number\bigint\mp_rat_read_cdecimal`](../../docs/core_catalog/bindings/number.lm2#L5474) — Sets `r` to the value represented by a zero-terminated string `str` in the format `"z.ffff"` including a sign flag.
- [`number\bigint\mp_rat_read_cstring`](../../docs/core_catalog/bindings/number.lm2#L5475) — Sets `r` to the value represented by a zero-terminated string `str` in the format `"n/d"` including a sign flag.
- [`number\bigint\mp_rat_read_decimal`](../../docs/core_catalog/bindings/number.lm2#L5476) — Sets `r` to the value represented by a zero-terminated string `str` in the format `"z.ffff"` including a sign flag.
- [`number\bigint\mp_rat_read_string`](../../docs/core_catalog/bindings/number.lm2#L5477) — Sets `r` to the value represented by a zero-terminated string `str` in the format `"n/d"` including a sign flag.
- [`number\bigint\mp_rat_read_ustring`](../../docs/core_catalog/bindings/number.lm2#L5478) — Read `r` from the NUL-terminated string `str`: an integer `n`, a ratio `n/d`, or a number `z.ffff`, each with an optional leading sign.
- [`number\bigint\mp_rat_set`](../../docs/core_catalog/bindings/number.lm2#L5481) — Sets the value of `r` to the ratio of signed `numer` to signed `denom`.
- [`number\bigint\mp_rat_set_uvalue`](../../docs/core_catalog/bindings/number.lm2#L5482) — Sets the value of `r` to the ratio of unsigned `numer` to unsigned `denom`.
- [`number\bigint\mp_rat_set_value`](../../docs/core_catalog/bindings/number.lm2#L5483) — Sets the value of `r` to the ratio of signed `numer` to signed `denom`.
- [`number\bigint\mp_rat_string_len`](../../docs/core_catalog/bindings/number.lm2#L5485) — Reports the minimum number of characters required to represent `r` as a zero-terminated string in the given `radix`.
- [`number\bigint\mp_rat_to_decimal`](../../docs/core_catalog/bindings/number.lm2#L5488) — Converts the value of `r` to a string in decimal-point notation with the specified radix, writing no more than `limit` bytes of data to the given output buffer.
- [`number\bigint\mp_rat_to_ints`](../../docs/core_catalog/bindings/number.lm2#L5489) — Reports whether the numerator and denominator of `r` can be represented as small signed integers, and if so stores the corresponding values to `num` and `den`.
- [`number\bigint\mp_rat_to_string`](../../docs/core_catalog/bindings/number.lm2#L5490) — Converts `r` to a zero-terminated string of the format `"n/d"` with `n` and `d` in the specified radix and writing no more than `limit` bytes to the given output buffer `str`.


<a id="family-integers"></a>
### Integers

| Arguments | Meaning and use |
| --- | --- |
| `a`, `z`, `rop`, `op` | Multiprecision number: reading populates it, writing or extracting a small integer reads it. |
| `str`, `buf`, `size`, `maxlen`, `limit`, `written` | Text/binary buffer, capacity and actual size written. |
| `radix`, `order`, `endian`, `nails`, `count` | Text radix, or word/byte order, skipped high bits per word and binary word count. |
| `stream` | Stream for reading/writing the textual representation. |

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
- [`number\bigint\mp_int_read_binary`](../../docs/core_catalog/bindings/number.lm2#L5426) — Reads a 2's complement binary value from `buf` into `z`, where `len` is the length of the buffer.
- [`number\bigint\mp_int_read_cstring`](../../docs/core_catalog/bindings/number.lm2#L5427) — Reads a string of ASCII digits in the specified `radix` from the zero terminated `str` provided into `z`.
- [`number\bigint\mp_int_read_string`](../../docs/core_catalog/bindings/number.lm2#L5428) — Reads a string of ASCII digits in the specified `radix` from the zero terminated `str` provided into `z`.
- [`number\bigint\mp_int_read_unsigned`](../../docs/core_catalog/bindings/number.lm2#L5429) — Reads an unsigned binary value from `buf` into `z`, where `len` is the length of the buffer.
- [`number\bigint\mp_int_set_uvalue`](../../docs/core_catalog/bindings/number.lm2#L5432) — Sets `z` to the value of the specified unsigned `value`.
- [`number\bigint\mp_int_set_value`](../../docs/core_catalog/bindings/number.lm2#L5433) — Sets `z` to the value of the specified signed `value`.
- [`number\bigint\mp_int_string_len`](../../docs/core_catalog/bindings/number.lm2#L5436) — Reports the minimum number of characters required to represent `z` as a zero-terminated string in the given `radix`.
- [`number\bigint\mp_int_to_binary`](../../docs/core_catalog/bindings/number.lm2#L5440) — Converts `z` to 2's complement binary, writing at most `limit` bytes into the given `buf`.
- [`number\bigint\mp_int_to_int`](../../docs/core_catalog/bindings/number.lm2#L5441)
- [`number\bigint\mp_int_to_string`](../../docs/core_catalog/bindings/number.lm2#L5442) — Converts `z` to a zero-terminated string of characters in the specified `radix`, writing at most `limit` characters to `str` including the terminating NUL value.
- [`number\bigint\mp_int_to_uint`](../../docs/core_catalog/bindings/number.lm2#L5443)
- [`number\bigint\mp_int_to_unsigned`](../../docs/core_catalog/bindings/number.lm2#L5444) — Converts the magnitude of `z` to unsigned binary, writing at most `limit` bytes into the given `buf`.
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
## Comparison and number classification

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b`, `z`, `Z`, `r` | Integer/rational values being compared; one input for a predicate. |
| `uv`, `v`, `n`, `d` | Small integer or numerator/denominator for comparison with a rational. |
| `ret` | Predicate-result destination in forms with an explicit output. |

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
- [`number\bigint\mp_int_is_even`](../../docs/core_catalog/bindings/number.lm2#L5415) — Reports whether `z` is even, having remainder 0 when divided by 2.
- [`number\bigint\mp_int_is_odd`](../../docs/core_catalog/bindings/number.lm2#L5416) — Reports whether `z` is odd, having remainder 1 when divided by 2.
- [`number\bigint\mp_int_is_pow2`](../../docs/core_catalog/bindings/number.lm2#L5417)
- [`number\bigint\is_square`](../../docs/core_catalog/bindings/number.lm2#L5365)
- [`number\bigint\iseven`](../../docs/core_catalog/bindings/number.lm2#L5366)
- [`number\bigint\isodd`](../../docs/core_catalog/bindings/number.lm2#L5367)
- [`number\bigint\mp_rat_compare`](../../docs/core_catalog/bindings/number.lm2#L5452)
- [`number\bigint\mp_rat_compare_unsigned`](../../docs/core_catalog/bindings/number.lm2#L5453)
- [`number\bigint\mp_rat_compare_value`](../../docs/core_catalog/bindings/number.lm2#L5454)
- [`number\bigint\mp_rat_compare_zero`](../../docs/core_catalog/bindings/number.lm2#L5455)
- [`number\bigint\mp_rat_is_integer`](../../docs/core_catalog/bindings/number.lm2#L5468) — Reports whether `r` is an integer, having canonical denominator 1.
- [`number\bigint\mp_rat_sign`](../../docs/core_catalog/bindings/number.lm2#L5484) — Reports the sign of `r`.
- [`number\bigint\signed_bin_size`](../../docs/core_catalog/bindings/number.lm2#L5547)
- [`number\bigint\signed_rsh`](../../docs/core_catalog/bindings/number.lm2#L5548)

<a id="example-capi_c005a5e48cc4df6e"></a>
### Example: `number\bigint\mp_int_compare_zero`

Compare an initialized arbitrary-precision integer containing 42 with zero.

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

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `arg_z` | An initialized mp_int whose numeric value is +42, for example from successful mp_int_init_value. |

Conditions of this example:

- The fixture owns the initialized mpz_t and clears it after the borrowed comparison; an mp_int is not a raw machine integer.

The example check expects: `1`.

[LMX example](../../docs/core_catalog/bindings/numeric_extra_imath.help.lmx#L46) · [LMX test](../../docs/core_catalog/bindings/numeric_extra_imath.help.lmx#L62)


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
- [`number\bigint\mp_int_abs`](../../docs/core_catalog/bindings/number.lm2#L5381) — Sets `c` to the absolute value of `a`.
- [`number\bigint\mp_int_add`](../../docs/core_catalog/bindings/number.lm2#L5382) — Sets `c` to the sum of `a` and `b`.
- [`number\bigint\mp_int_add_value`](../../docs/core_catalog/bindings/number.lm2#L5383) — Sets `c` to the sum of `a` and `value`.
- [`number\bigint\mp_int_div`](../../docs/core_catalog/bindings/number.lm2#L5395) — Sets `q` and `r` to the quotient and remainder of `a / b`, so that the equation `a == b*q + r` is satisfied and `0 <= \|r\| < \|b\|`.
- [`number\bigint\mp_int_div_pow2`](../../docs/core_catalog/bindings/number.lm2#L5396) — Sets `q` and `r` to the quotient and remainder of `a / 2^p2`.
- [`number\bigint\mp_int_div_value`](../../docs/core_catalog/bindings/number.lm2#L5397) — Sets `q` and `*r` to the quotient and remainder of `a / value`.
- [`number\bigint\mp_int_mod`](../../docs/core_catalog/bindings/number.lm2#L5419) — Sets `c` to the remainder of `a / m`.
- [`number\bigint\mp_int_mod_value`](../../docs/core_catalog/bindings/number.lm2#L5420) — Sets `*r` to the remainder of `a / value`.
- [`number\bigint\mp_int_mul`](../../docs/core_catalog/bindings/number.lm2#L5421) — Sets `c` to the product of `a` and `b`.
- [`number\bigint\mp_int_mul_pow2`](../../docs/core_catalog/bindings/number.lm2#L5422) — Sets `c` to the product of `a` and `2^p2`.
- [`number\bigint\mp_int_mul_value`](../../docs/core_catalog/bindings/number.lm2#L5423) — Sets `c` to the product of `a` and `value`.
- [`number\bigint\mp_int_multiply_threshold`](../../docs/core_catalog/bindings/number.lm2#L5424)
- [`number\bigint\mp_int_neg`](../../docs/core_catalog/bindings/number.lm2#L5425) — Sets `c` to the additive inverse (negation) of `a`.
- [`number\bigint\mp_int_sqr`](../../docs/core_catalog/bindings/number.lm2#L5434) — Sets `c` to the square of `a`.
- [`number\bigint\mp_int_sub`](../../docs/core_catalog/bindings/number.lm2#L5437) — Sets `c` to the difference of `a` less `b`.
- [`number\bigint\mp_int_sub_value`](../../docs/core_catalog/bindings/number.lm2#L5438) — Sets `c` to the difference of `a` less `value`.
- [`number\bigint\mp_int_zero`](../../docs/core_catalog/bindings/number.lm2#L5446) — Sets `z` to zero.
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
### Rational numbers

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b` | Input rational numbers; in `_int` forms, the second operand is an integer. |
| `c`, `r` | Arithmetic destination; `reduce` reduces `r` in place. |

- [`number\bigint\mp_rat_abs`](../../docs/core_catalog/bindings/number.lm2#L5447) — Sets `c` to the absolute value of `a`.
- [`number\bigint\mp_rat_add`](../../docs/core_catalog/bindings/number.lm2#L5448) — Sets `c` to the sum of `a` and `b`.
- [`number\bigint\mp_rat_add_int`](../../docs/core_catalog/bindings/number.lm2#L5449) — Sets `c` to the sum of `a` and integer `b`.
- [`number\bigint\mp_rat_div`](../../docs/core_catalog/bindings/number.lm2#L5461) — Sets `c` to the ratio `a / b` if that ratio is defined.
- [`number\bigint\mp_rat_div_int`](../../docs/core_catalog/bindings/number.lm2#L5462) — Sets `c` to the ratio `a / b` if that ratio is defined.
- [`number\bigint\mp_rat_mul`](../../docs/core_catalog/bindings/number.lm2#L5469) — Sets `c` to the product of `a` and `b`.
- [`number\bigint\mp_rat_mul_int`](../../docs/core_catalog/bindings/number.lm2#L5470) — Sets `c` to the product of `a` and integer `b`.
- [`number\bigint\mp_rat_neg`](../../docs/core_catalog/bindings/number.lm2#L5471) — Sets `c` to the absolute value of `a`.
- [`number\bigint\mp_rat_recip`](../../docs/core_catalog/bindings/number.lm2#L5479) — Sets `c` to the reciprocal of `a` if the reciprocal is defined.
- [`number\bigint\mp_rat_sub`](../../docs/core_catalog/bindings/number.lm2#L5486) — Sets `c` to the difference of `a` less `b`.
- [`number\bigint\mp_rat_sub_int`](../../docs/core_catalog/bindings/number.lm2#L5487) — Sets `c` to the difference of `a` less integer `b`.
- [`number\bigint\mp_rat_zero`](../../docs/core_catalog/bindings/number.lm2#L5491) — Sets `r` to zero.


<a id="purpose-bits"></a>
## Bit operations and shifts

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b` | Integer bitwise operands; in shift forms, `b` gives the bit count. |
| `c`, `z` | Destination; operations without a separate destination modify the supplied number. |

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
## Rounding and precision

**Arguments:** `ndigits` — Machine-digit count specifying the default storage capacity for newly created imath numbers.

- [`number\bigint\mp_int_default_precision`](../../docs/core_catalog/bindings/number.lm2#L5394) — Sets the default number of digits allocated to an `mp_int` constructed by `mp_int_init_size()` with `prec == 0`.

<a id="purpose-transcendental"></a>
## Powers, roots and special functions

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b`, `base` | Base and exponent, or the root degree. |
| `c`, `ret` | Result destination. |
| `fast` | Selects the accelerated algorithm in the form accepting this parameter. |

- [`number\bigint\op_2expt`](../../docs/core_catalog/bindings/number.lm2#L5500)
- [`number\bigint\expt_d`](../../docs/core_catalog/bindings/number.lm2#L5323)
- [`number\bigint\expt_d_ex`](../../docs/core_catalog/bindings/number.lm2#L5324)
- [`number\bigint\expt_n`](../../docs/core_catalog/bindings/number.lm2#L5325)
- [`number\bigint\expt_u32`](../../docs/core_catalog/bindings/number.lm2#L5326)
- [`number\bigint\mp_int_expt`](../../docs/core_catalog/bindings/number.lm2#L5400) — Sets `c` to the value of `a` raised to the `b` power.
- [`number\bigint\mp_int_expt_full`](../../docs/core_catalog/bindings/number.lm2#L5401) — Sets `c` to the value of `a` raised to the `b` power.
- [`number\bigint\mp_int_expt_value`](../../docs/core_catalog/bindings/number.lm2#L5402) — Sets `c` to the value of `a` raised to the `b` power.
- [`number\bigint\mp_int_root`](../../docs/core_catalog/bindings/number.lm2#L5431) — Set `c` to the `b`th root of `a`, truncated toward zero, using Newton's root-finding algorithm.
- [`number\bigint\mp_int_sqrt`](../../docs/core_catalog/bindings/number.lm2#L5435) — Set `c` to the integer part of the square root of `a`.
- [`number\bigint\log_n`](../../docs/core_catalog/bindings/number.lm2#L5371)
- [`number\bigint\log_u32`](../../docs/core_catalog/bindings/number.lm2#L5372)
- [`number\bigint\n_root`](../../docs/core_catalog/bindings/number.lm2#L5497)
- [`number\bigint\n_root_ex`](../../docs/core_catalog/bindings/number.lm2#L5498)
- [`number\bigint\mp_rat_expt`](../../docs/core_catalog/bindings/number.lm2#L5463) — Sets `c` to the value of `a` raised to the `b` power.
- [`number\bigint\root_n`](../../docs/core_catalog/bindings/number.lm2#L5529)
- [`number\bigint\root_u32`](../../docs/core_catalog/bindings/number.lm2#L5530)
- [`number\bigint\sqrt`](../../docs/core_catalog/bindings/number.lm2#L5551)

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

- [`number\bigint\dr_is_modulus`](../../docs/core_catalog/bindings/number.lm2#L5317)
- [`number\bigint\dr_reduce`](../../docs/core_catalog/bindings/number.lm2#L5318)
- [`number\bigint\dr_setup`](../../docs/core_catalog/bindings/number.lm2#L5319)
- [`number\bigint\exptmod`](../../docs/core_catalog/bindings/number.lm2#L5327)
- [`number\bigint\exteuclid`](../../docs/core_catalog/bindings/number.lm2#L5328)
- [`number\bigint\gcd`](../../docs/core_catalog/bindings/number.lm2#L5333)
- [`number\bigint\mp_int_divisible_value`](../../docs/core_catalog/bindings/number.lm2#L5398) — Reports whether `a` is divisible by `v`.
- [`number\bigint\mp_int_egcd`](../../docs/core_catalog/bindings/number.lm2#L5399) — Sets `c` to the greatest common divisor of `a` and `b`, and sets `x` and `y` to values satisfying Bezout's identity `gcd(a, b) = ax + by`.
- [`number\bigint\mp_int_exptmod`](../../docs/core_catalog/bindings/number.lm2#L5403) — Sets `c` to the value of `a` raised to the `b` power, reduced modulo `m`.
- [`number\bigint\mp_int_exptmod_bvalue`](../../docs/core_catalog/bindings/number.lm2#L5404) — Sets `c` to the value of `value` raised to the `b` power, modulo `m`.
- [`number\bigint\mp_int_exptmod_evalue`](../../docs/core_catalog/bindings/number.lm2#L5405) — Sets `c` to the value of `a` raised to the `value` power, modulo `m`.
- [`number\bigint\mp_int_exptmod_known`](../../docs/core_catalog/bindings/number.lm2#L5406) — Sets `c` to the value of `a` raised to the `b` power, reduced modulo `m`, given a precomputed reduction constant `mu` defined for Barrett's modular reduction algorithm.
- [`number\bigint\mp_int_gcd`](../../docs/core_catalog/bindings/number.lm2#L5408) — Sets `c` to the greatest common divisor of `a` and `b`.
- [`number\bigint\mp_int_invmod`](../../docs/core_catalog/bindings/number.lm2#L5414) — Sets `c` to the multiplicative inverse of `a` modulo `m`, if it exists.
- [`number\bigint\mp_int_lcm`](../../docs/core_catalog/bindings/number.lm2#L5418) — Sets `c` to the least common multiple of `a` and `b`.
- [`number\bigint\mp_int_redux_const`](../../docs/core_catalog/bindings/number.lm2#L5430) — Sets `c` to the reduction constant for Barrett reduction by modulus `m`.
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
#### Example: `number\bigint\prime_rabin_miller_trials`

Look up the recommended Miller-Rabin trial count for a 2048-bit input.

```lmx
Examples:
    usage:
        int: size 2048
        return: int
        run:
            return: number\bigint\prime_rabin_miller_trials(size := size)
```

In CODE, call this example with concrete arguments:

```lmx
C99Help_base_libtommath\Examples\usage\run(2048)
```

Results in order: `6`.


The example check expects: `6`.

[LMX example](../../docs/core_catalog/bindings/base_libtommath.help.lmx#L45) · [LMX test](../../docs/core_catalog/bindings/base_libtommath.help.lmx#L59)


<a id="family-rational-3"></a>
### Rational numbers

**Arguments:** `r` — Rational number reduced in place to canonical form.

- [`number\bigint\mp_rat_reduce`](../../docs/core_catalog/bindings/number.lm2#L5480) — Reduces `r` in-place to lowest terms and canonical form.


<a id="purpose-random"></a>
## Random numbers and distributions

| Arguments | Meaning and use |
| --- | --- |
| `a`, `digits` | Random-integer destination and result size in machine digits. |
| `r`, `source` | Random-data source object/function selected by the particular form. |

- [`number\bigint\rand`](../../docs/core_catalog/bindings/number.lm2#L5515)
- [`number\bigint\rand_digit`](../../docs/core_catalog/bindings/number.lm2#L5516)
- [`number\bigint\rand_source`](../../docs/core_catalog/bindings/number.lm2#L5517)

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
- [`number\bigint\mp_int_alloc`](../../docs/core_catalog/bindings/number.lm2#L5384) — Allocates a fresh zero-valued `mpz_t` on the heap, returning NULL in case of error.
- [`number\bigint\mp_int_clear`](../../docs/core_catalog/bindings/number.lm2#L5386) — Releases the storage used by `z`.
- [`number\bigint\mp_int_copy`](../../docs/core_catalog/bindings/number.lm2#L5392) — Replaces the value of `c` with a copy of the value of `a`.
- [`number\bigint\mp_int_free`](../../docs/core_catalog/bindings/number.lm2#L5407) — Releases the storage used by `z` and also `z` itself.
- [`number\bigint\mp_int_init`](../../docs/core_catalog/bindings/number.lm2#L5409) — Initializes `z` with 1-digit precision and sets it to zero.
- [`number\bigint\mp_int_init_copy`](../../docs/core_catalog/bindings/number.lm2#L5410) — Initializes `z` to be a copy of an already-initialized value in `old`.
- [`number\bigint\mp_int_init_size`](../../docs/core_catalog/bindings/number.lm2#L5411) — Initializes `z` with at least `prec` digits of storage, and sets it to zero.
- [`number\bigint\mp_int_init_uvalue`](../../docs/core_catalog/bindings/number.lm2#L5412) — Initializes `z` to the specified unsigned `value` at default precision.
- [`number\bigint\mp_int_init_value`](../../docs/core_catalog/bindings/number.lm2#L5413) — Initializes `z` to the specified signed `value` at default precision.
- [`number\bigint\mp_int_swap`](../../docs/core_catalog/bindings/number.lm2#L5439) — Swaps the values and storage between `a` and `c`.
- [`number\bigint\radix_size`](../../docs/core_catalog/bindings/number.lm2#L5514)
- [`number\bigint\sbin_size`](../../docs/core_catalog/bindings/number.lm2#L5532)
- [`number\bigint\shrink`](../../docs/core_catalog/bindings/number.lm2#L5546)
- [`number\bigint\ubin_size`](../../docs/core_catalog/bindings/number.lm2#L5569)
- [`number\bigint\unsigned_bin_size`](../../docs/core_catalog/bindings/number.lm2#L5571)


<a id="family-rational-4"></a>
### Rational numbers

| Arguments | Meaning and use |
| --- | --- |
| `r`, `a`, `c`, `old` | Rational number for memory management, copy source or two objects being swapped. |
| `n_prec`, `d_prec` | Reserved machine-digit counts for numerator and denominator. |

- [`number\bigint\mp_rat_alloc`](../../docs/core_catalog/bindings/number.lm2#L5450) — Allocates a fresh zero-valued `mpq_t` on the heap, returning NULL in case of error.
- [`number\bigint\mp_rat_clear`](../../docs/core_catalog/bindings/number.lm2#L5451) — Releases the storage used by `r`.
- [`number\bigint\mp_rat_copy`](../../docs/core_catalog/bindings/number.lm2#L5456) — Sets `c` to a copy of the value of `a`.
- [`number\bigint\mp_rat_free`](../../docs/core_catalog/bindings/number.lm2#L5464) — Releases the storage used by `r` and also `r` itself.
- [`number\bigint\mp_rat_init`](../../docs/core_catalog/bindings/number.lm2#L5465) — Initializes `r` with 1-digit precision and sets it to zero.
- [`number\bigint\mp_rat_init_copy`](../../docs/core_catalog/bindings/number.lm2#L5466) — Initializes `r` to be a copy of an already-initialized value in `old`.
- [`number\bigint\mp_rat_init_size`](../../docs/core_catalog/bindings/number.lm2#L5467) — Initializes `r` with at least `n_prec` digits of storage for the numerator and `d_prec` digits of storage for the denominator, and value zero.


[All operator groups](../operators.en.md)
