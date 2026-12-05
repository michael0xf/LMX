# Arbitrary-precision integers

Arbitrary-precision integers — the imath and LibTomMath libraries.

[All operator groups](../operators.en.md)

Group: `number\bigint`.

| Library | Help | Adapters | Catalog |
| --- | --- | --- | --- |
| LibTomMath | [Help](../../docs/core_catalog/bindings/base_libtommath.help.lmx) | [Adapters](../../docs/core_catalog/bindings/base_libtommath.lm3) | [Catalog](../../docs/core_catalog/catalog/base_libtommath.lmx) |
| imath | [Help](../../docs/core_catalog/bindings/numeric_extra_imath.help.lmx) | [Adapters](../../docs/core_catalog/bindings/numeric_extra_imath.lm3) | [Catalog](../../docs/core_catalog/catalog/numeric_extra_imath.lmx) |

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
- [`number\bigint\mp_int_read_binary`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L97) — Reads a 2's complement binary value from `buf` into `z`, where `len` is the length of the buffer.
- [`number\bigint\mp_int_read_cstring`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L98) — Reads a string of ASCII digits in the specified `radix` from the zero terminated `str` provided into `z`.
- [`number\bigint\mp_int_read_string`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L99) — Reads a string of ASCII digits in the specified `radix` from the zero terminated `str` provided into `z`.
- [`number\bigint\mp_int_read_unsigned`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L100) — Reads an unsigned binary value from `buf` into `z`, where `len` is the length of the buffer.
- [`number\bigint\mp_int_set_uvalue`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L103) — Sets `z` to the value of the specified unsigned `value`.
- [`number\bigint\mp_int_set_value`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L104) — Sets `z` to the value of the specified signed `value`.
- [`number\bigint\mp_int_string_len`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L107) — Reports the minimum number of characters required to represent `z` as a zero-terminated string in the given `radix`.
- [`number\bigint\mp_int_to_binary`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L111) — Converts `z` to 2's complement binary, writing at most `limit` bytes into the given `buf`.
- [`number\bigint\mp_int_to_int`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L112)
- [`number\bigint\mp_int_to_string`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L113) — Converts `z` to a zero-terminated string of characters in the specified `radix`, writing at most `limit` characters to `str` including the terminating NUL value.
- [`number\bigint\mp_int_to_uint`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L114)
- [`number\bigint\mp_int_to_unsigned`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L115) — Converts the magnitude of `z` to unsigned binary, writing at most `limit` bytes into the given `buf`.
- [`number\bigint\mp_int_unsigned_len`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L116)
- [`number\bigint\mp_pack`](../../docs/core_catalog/catalog/base_libtommath.lmx#L165)
- [`number\bigint\mp_pack_count`](../../docs/core_catalog/catalog/base_libtommath.lmx#L166)
- [`number\bigint\mp_rat_decimal_len`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L128) — Reports the length in bytes of the buffer needed to convert `r` using the `mp_rat_to_decimal()` function with the specified `radix` and `prec`.
- [`number\bigint\mp_rat_decompose`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L129) — Sets `ipart` to the integer part of `r` and `fpart` to the difference of `r - ipart`.
- [`number\bigint\mp_rat_denom`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L130) — Sets `z` to a copy of the denominator of `r`.
- [`number\bigint\mp_rat_denom_ref`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L131)
- [`number\bigint\mp_rat_numer`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L143) — Sets `z` to a copy of the numerator of `r`.
- [`number\bigint\mp_rat_numer_ref`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L144)
- [`number\bigint\mp_rat_read_cdecimal`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L145) — Sets `r` to the value represented by a zero-terminated string `str` in the format `"z.ffff"` including a sign flag.
- [`number\bigint\mp_rat_read_cstring`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L146) — Sets `r` to the value represented by a zero-terminated string `str` in the format `"n/d"` including a sign flag.
- [`number\bigint\mp_rat_read_decimal`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L147) — Sets `r` to the value represented by a zero-terminated string `str` in the format `"z.ffff"` including a sign flag.
- [`number\bigint\mp_rat_read_string`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L148) — Sets `r` to the value represented by a zero-terminated string `str` in the format `"n/d"` including a sign flag.
- [`number\bigint\mp_rat_read_ustring`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L149) — Read `r` from the NUL-terminated string `str`: an integer `n`, a ratio `n/d`, or a number `z.ffff`, each with an optional leading sign.
- [`number\bigint\mp_rat_set`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L152) — Sets the value of `r` to the ratio of signed `numer` to signed `denom`.
- [`number\bigint\mp_rat_set_uvalue`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L153) — Sets the value of `r` to the ratio of unsigned `numer` to unsigned `denom`.
- [`number\bigint\mp_rat_set_value`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L154) — Sets the value of `r` to the ratio of signed `numer` to signed `denom`.
- [`number\bigint\mp_rat_string_len`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L156) — Reports the minimum number of characters required to represent `r` as a zero-terminated string in the given `radix`.
- [`number\bigint\mp_rat_to_decimal`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L159) — Converts the value of `r` to a string in decimal-point notation with the specified radix, writing no more than `limit` bytes of data to the given output buffer.
- [`number\bigint\mp_rat_to_ints`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L160) — Reports whether the numerator and denominator of `r` can be represented as small signed integers, and if so stores the corresponding values to `num` and `den`.
- [`number\bigint\mp_rat_to_string`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L161) — Converts `r` to a zero-terminated string of the format `"n/d"` with `n` and `d` in the specified radix and writing no more than `limit` bytes to the given output buffer `str`.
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
## Comparison and number classification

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
- [`number\bigint\mp_int_is_even`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L86) — Reports whether `z` is even, having remainder 0 when divided by 2.
- [`number\bigint\mp_int_is_odd`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L87) — Reports whether `z` is odd, having remainder 1 when divided by 2.
- [`number\bigint\mp_int_is_pow2`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L88)
- [`number\bigint\mp_is_square`](../../docs/core_catalog/catalog/base_libtommath.lmx#L138)
- [`number\bigint\mp_iseven`](../../docs/core_catalog/catalog/base_libtommath.lmx#L139)
- [`number\bigint\mp_isodd`](../../docs/core_catalog/catalog/base_libtommath.lmx#L141)
- [`number\bigint\mp_rat_compare`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L123)
- [`number\bigint\mp_rat_compare_unsigned`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L124)
- [`number\bigint\mp_rat_compare_value`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L125)
- [`number\bigint\mp_rat_compare_zero`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L126)
- [`number\bigint\mp_rat_is_integer`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L139) — Reports whether `r` is an integer, having canonical denominator 1.
- [`number\bigint\mp_rat_sign`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L155) — Reports the sign of `r`.
- [`number\bigint\mp_signed_bin_size`](../../docs/core_catalog/catalog/base_libtommath.lmx#L214)
- [`number\bigint\mp_signed_rsh`](../../docs/core_catalog/catalog/base_libtommath.lmx#L215)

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

[Example and result check](../../docs/core_catalog/bindings/numeric_extra_imath.help.lmx)

<a id="purpose-arithmetic"></a>
## Arithmetic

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
- [`number\bigint\mp_int_abs`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L52) — Sets `c` to the absolute value of `a`.
- [`number\bigint\mp_int_add`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L53) — Sets `c` to the sum of `a` and `b`.
- [`number\bigint\mp_int_add_value`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L54) — Sets `c` to the sum of `a` and `value`.
- [`number\bigint\mp_int_div`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L66) — Sets `q` and `r` to the quotient and remainder of `a / b`, so that the equation `a == b*q + r` is satisfied and `0 <= \|r\| < \|b\|`.
- [`number\bigint\mp_int_div_pow2`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L67) — Sets `q` and `r` to the quotient and remainder of `a / 2^p2`.
- [`number\bigint\mp_int_div_value`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L68) — Sets `q` and `*r` to the quotient and remainder of `a / value`.
- [`number\bigint\mp_int_mod`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L90) — Sets `c` to the remainder of `a / m`.
- [`number\bigint\mp_int_mod_value`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L91) — Sets `*r` to the remainder of `a / value`.
- [`number\bigint\mp_int_mul`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L92) — Sets `c` to the product of `a` and `b`.
- [`number\bigint\mp_int_mul_pow2`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L93) — Sets `c` to the product of `a` and `2^p2`.
- [`number\bigint\mp_int_mul_value`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L94) — Sets `c` to the product of `a` and `value`.
- [`number\bigint\mp_int_multiply_threshold`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L95)
- [`number\bigint\mp_int_neg`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L96) — Sets `c` to the additive inverse (negation) of `a`.
- [`number\bigint\mp_int_sqr`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L105) — Sets `c` to the square of `a`.
- [`number\bigint\mp_int_sub`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L108) — Sets `c` to the difference of `a` less `b`.
- [`number\bigint\mp_int_sub_value`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L109) — Sets `c` to the difference of `a` less `value`.
- [`number\bigint\mp_int_zero`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L117) — Sets `z` to zero.
- [`number\bigint\mp_mod`](../../docs/core_catalog/catalog/base_libtommath.lmx#L150)
- [`number\bigint\mp_mod_2d`](../../docs/core_catalog/catalog/base_libtommath.lmx#L151)
- [`number\bigint\mp_mod_d`](../../docs/core_catalog/catalog/base_libtommath.lmx#L152)
- [`number\bigint\mp_mul`](../../docs/core_catalog/catalog/base_libtommath.lmx#L156)
- [`number\bigint\mp_mul_2`](../../docs/core_catalog/catalog/base_libtommath.lmx#L157)
- [`number\bigint\mp_mul_2d`](../../docs/core_catalog/catalog/base_libtommath.lmx#L158)
- [`number\bigint\mp_mul_d`](../../docs/core_catalog/catalog/base_libtommath.lmx#L159)
- [`number\bigint\mp_mulmod`](../../docs/core_catalog/catalog/base_libtommath.lmx#L160)
- [`number\bigint\mp_neg`](../../docs/core_catalog/catalog/base_libtommath.lmx#L163)
- [`number\bigint\mp_rat_abs`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L118) — Sets `c` to the absolute value of `a`.
- [`number\bigint\mp_rat_add`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L119) — Sets `c` to the sum of `a` and `b`.
- [`number\bigint\mp_rat_add_int`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L120) — Sets `c` to the sum of `a` and integer `b`.
- [`number\bigint\mp_rat_div`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L132) — Sets `c` to the ratio `a / b` if that ratio is defined.
- [`number\bigint\mp_rat_div_int`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L133) — Sets `c` to the ratio `a / b` if that ratio is defined.
- [`number\bigint\mp_rat_mul`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L140) — Sets `c` to the product of `a` and `b`.
- [`number\bigint\mp_rat_mul_int`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L141) — Sets `c` to the product of `a` and integer `b`.
- [`number\bigint\mp_rat_neg`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L142) — Sets `c` to the absolute value of `a`.
- [`number\bigint\mp_rat_recip`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L150) — Sets `c` to the reciprocal of `a` if the reciprocal is defined.
- [`number\bigint\mp_rat_sub`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L157) — Sets `c` to the difference of `a` less `b`.
- [`number\bigint\mp_rat_sub_int`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L158) — Sets `c` to the difference of `a` less integer `b`.
- [`number\bigint\mp_rat_zero`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L162) — Sets `r` to zero.
- [`number\bigint\mp_sqr`](../../docs/core_catalog/catalog/base_libtommath.lmx#L216)
- [`number\bigint\mp_sub`](../../docs/core_catalog/catalog/base_libtommath.lmx#L220)
- [`number\bigint\mp_sub_d`](../../docs/core_catalog/catalog/base_libtommath.lmx#L221)
- [`number\bigint\mp_submod`](../../docs/core_catalog/catalog/base_libtommath.lmx#L222)
- [`number\bigint\mp_tc_div_2d`](../../docs/core_catalog/catalog/base_libtommath.lmx#L224)
- [`number\bigint\mp_zero`](../../docs/core_catalog/catalog/base_libtommath.lmx#L250)

<a id="purpose-bits"></a>
## Bit operations and shifts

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
## Rounding and precision

- [`number\bigint\mp_int_default_precision`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L65) — Sets the default number of digits allocated to an `mp_int` constructed by `mp_int_init_size()` with `prec == 0`.

<a id="purpose-transcendental"></a>
## Powers, roots and special functions

- [`number\bigint\mp_2expt`](../../docs/core_catalog/catalog/base_libtommath.lmx#L64)
- [`number\bigint\mp_expt_d`](../../docs/core_catalog/catalog/base_libtommath.lmx#L92)
- [`number\bigint\mp_expt_d_ex`](../../docs/core_catalog/catalog/base_libtommath.lmx#L93)
- [`number\bigint\mp_expt_n`](../../docs/core_catalog/catalog/base_libtommath.lmx#L94)
- [`number\bigint\mp_expt_u32`](../../docs/core_catalog/catalog/base_libtommath.lmx#L95)
- [`number\bigint\mp_int_expt`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L71) — Sets `c` to the value of `a` raised to the `b` power.
- [`number\bigint\mp_int_expt_full`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L72) — Sets `c` to the value of `a` raised to the `b` power.
- [`number\bigint\mp_int_expt_value`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L73) — Sets `c` to the value of `a` raised to the `b` power.
- [`number\bigint\mp_int_root`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L102) — Set `c` to the `b`th root of `a`, truncated toward zero, using Newton's root-finding algorithm.
- [`number\bigint\mp_int_sqrt`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L106) — Set `c` to the integer part of the square root of `a`.
- [`number\bigint\mp_log_n`](../../docs/core_catalog/catalog/base_libtommath.lmx#L146)
- [`number\bigint\mp_log_u32`](../../docs/core_catalog/catalog/base_libtommath.lmx#L147)
- [`number\bigint\mp_n_root`](../../docs/core_catalog/catalog/base_libtommath.lmx#L161)
- [`number\bigint\mp_n_root_ex`](../../docs/core_catalog/catalog/base_libtommath.lmx#L162)
- [`number\bigint\mp_rat_expt`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L134) — Sets `c` to the value of `a` raised to the `b` power.
- [`number\bigint\mp_root_n`](../../docs/core_catalog/catalog/base_libtommath.lmx#L196)
- [`number\bigint\mp_root_u32`](../../docs/core_catalog/catalog/base_libtommath.lmx#L197)
- [`number\bigint\mp_sqrt`](../../docs/core_catalog/catalog/base_libtommath.lmx#L218)

<a id="purpose-number-theory"></a>
## Divisibility, primes and combinatorics

- [`number\bigint\mp_dr_is_modulus`](../../docs/core_catalog/catalog/base_libtommath.lmx#L86)
- [`number\bigint\mp_dr_reduce`](../../docs/core_catalog/catalog/base_libtommath.lmx#L87)
- [`number\bigint\mp_dr_setup`](../../docs/core_catalog/catalog/base_libtommath.lmx#L88)
- [`number\bigint\mp_exptmod`](../../docs/core_catalog/catalog/base_libtommath.lmx#L96)
- [`number\bigint\mp_exteuclid`](../../docs/core_catalog/catalog/base_libtommath.lmx#L97)
- [`number\bigint\mp_gcd`](../../docs/core_catalog/catalog/base_libtommath.lmx#L102)
- [`number\bigint\mp_int_divisible_value`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L69) — Reports whether `a` is divisible by `v`.
- [`number\bigint\mp_int_egcd`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L70) — Sets `c` to the greatest common divisor of `a` and `b`, and sets `x` and `y` to values satisfying Bezout's identity `gcd(a, b) = ax + by`.
- [`number\bigint\mp_int_exptmod`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L74) — Sets `c` to the value of `a` raised to the `b` power, reduced modulo `m`.
- [`number\bigint\mp_int_exptmod_bvalue`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L75) — Sets `c` to the value of `value` raised to the `b` power, modulo `m`.
- [`number\bigint\mp_int_exptmod_evalue`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L76) — Sets `c` to the value of `a` raised to the `value` power, modulo `m`.
- [`number\bigint\mp_int_exptmod_known`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L77) — Sets `c` to the value of `a` raised to the `b` power, reduced modulo `m`, given a precomputed reduction constant `mu` defined for Barrett's modular reduction algorithm.
- [`number\bigint\mp_int_gcd`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L79) — Sets `c` to the greatest common divisor of `a` and `b`.
- [`number\bigint\mp_int_invmod`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L85) — Sets `c` to the multiplicative inverse of `a` modulo `m`, if it exists.
- [`number\bigint\mp_int_lcm`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L89) — Sets `c` to the least common multiple of `a` and `b`.
- [`number\bigint\mp_int_redux_const`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L101) — Sets `c` to the reduction constant for Barrett reduction by modulus `m`.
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
- [`number\bigint\mp_rat_reduce`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L151) — Reduces `r` in-place to lowest terms and canonical form.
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
### Example: `number\bigint\mp_prime_rabin_miller_trials`

Look up the recommended Miller-Rabin trial count for a 2048-bit input.

```lmx
Examples:
    usage:
        int: size 2048
        return: int
        run:
            return: C99Direct_capi_b86a2b9115a978ef\invoke(size := size)
```

The example check expects: `6`.

[Example and result check](../../docs/core_catalog/bindings/base_libtommath.help.lmx)

<a id="purpose-random"></a>
## Random numbers and distributions

- [`number\bigint\mp_rand`](../../docs/core_catalog/catalog/base_libtommath.lmx#L179)
- [`number\bigint\mp_rand_digit`](../../docs/core_catalog/catalog/base_libtommath.lmx#L180)
- [`number\bigint\mp_rand_source`](../../docs/core_catalog/catalog/base_libtommath.lmx#L181)

<a id="purpose-context"></a>
## Contexts, memory and diagnostics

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
- [`number\bigint\mp_int_alloc`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L55) — Allocates a fresh zero-valued `mpz_t` on the heap, returning NULL in case of error.
- [`number\bigint\mp_int_clear`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L57) — Releases the storage used by `z`.
- [`number\bigint\mp_int_copy`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L63) — Replaces the value of `c` with a copy of the value of `a`.
- [`number\bigint\mp_int_free`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L78) — Releases the storage used by `z` and also `z` itself.
- [`number\bigint\mp_int_init`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L80) — Initializes `z` with 1-digit precision and sets it to zero.
- [`number\bigint\mp_int_init_copy`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L81) — Initializes `z` to be a copy of an already-initialized value in `old`.
- [`number\bigint\mp_int_init_size`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L82) — Initializes `z` with at least `prec` digits of storage, and sets it to zero.
- [`number\bigint\mp_int_init_uvalue`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L83) — Initializes `z` to the specified unsigned `value` at default precision.
- [`number\bigint\mp_int_init_value`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L84) — Initializes `z` to the specified signed `value` at default precision.
- [`number\bigint\mp_int_swap`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L110) — Swaps the values and storage between `a` and `c`.
- [`number\bigint\mp_radix_size`](../../docs/core_catalog/catalog/base_libtommath.lmx#L178)
- [`number\bigint\mp_rat_alloc`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L121) — Allocates a fresh zero-valued `mpq_t` on the heap, returning NULL in case of error.
- [`number\bigint\mp_rat_clear`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L122) — Releases the storage used by `r`.
- [`number\bigint\mp_rat_copy`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L127) — Sets `c` to a copy of the value of `a`.
- [`number\bigint\mp_rat_free`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L135) — Releases the storage used by `r` and also `r` itself.
- [`number\bigint\mp_rat_init`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L136) — Initializes `r` with 1-digit precision and sets it to zero.
- [`number\bigint\mp_rat_init_copy`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L137) — Initializes `r` to be a copy of an already-initialized value in `old`.
- [`number\bigint\mp_rat_init_size`](../../docs/core_catalog/catalog/numeric_extra_imath.lmx#L138) — Initializes `r` with at least `n_prec` digits of storage for the numerator and `d_prec` digits of storage for the denominator, and value zero.
- [`number\bigint\mp_sbin_size`](../../docs/core_catalog/catalog/base_libtommath.lmx#L199)
- [`number\bigint\mp_shrink`](../../docs/core_catalog/catalog/base_libtommath.lmx#L213)
- [`number\bigint\mp_ubin_size`](../../docs/core_catalog/catalog/base_libtommath.lmx#L246)
- [`number\bigint\mp_unsigned_bin_size`](../../docs/core_catalog/catalog/base_libtommath.lmx#L248)

[All operator groups](../operators.en.md)
