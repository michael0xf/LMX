# Arbitrary-precision integers

Arbitrary-precision integers — the imath and LibTomMath libraries.

[All operator groups](../operators.en.md)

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

- `number\bigint\MP_DENOM_P`
- `number\bigint\MP_NUMER_P`
- `number\bigint\mp_rat_decimal_len` — Reports the length in bytes of the buffer needed to convert `r` using the `mp_rat_to_decimal()` function with the specified `radix` and `prec`.
- `number\bigint\mp_rat_decompose` — Sets `ipart` to the integer part of `r` and `fpart` to the difference of `r - ipart`.
- `number\bigint\mp_rat_denom` — Sets `z` to a copy of the denominator of `r`.
- `number\bigint\mp_rat_denom_ref`
- `number\bigint\mp_rat_numer` — Sets `z` to a copy of the numerator of `r`.
- `number\bigint\mp_rat_numer_ref`
- `number\bigint\mp_rat_read_cdecimal` — Sets `r` to the value represented by a zero-terminated string `str` in the format `"z.ffff"` including a sign flag.
- `number\bigint\mp_rat_read_cstring` — Sets `r` to the value represented by a zero-terminated string `str` in the format `"n/d"` including a sign flag.
- `number\bigint\mp_rat_read_decimal` — Sets `r` to the value represented by a zero-terminated string `str` in the format `"z.ffff"` including a sign flag.
- `number\bigint\mp_rat_read_string` — Sets `r` to the value represented by a zero-terminated string `str` in the format `"n/d"` including a sign flag.
- `number\bigint\mp_rat_read_ustring` — Read `r` from the NUL-terminated string `str`: an integer `n`, a ratio `n/d`, or a number `z.ffff`, each with an optional leading sign.
- `number\bigint\mp_rat_set` — Sets the value of `r` to the ratio of signed `numer` to signed `denom`.
- `number\bigint\mp_rat_set_uvalue` — Sets the value of `r` to the ratio of unsigned `numer` to unsigned `denom`.
- `number\bigint\mp_rat_set_value` — Sets the value of `r` to the ratio of signed `numer` to signed `denom`.
- `number\bigint\mp_rat_string_len` — Reports the minimum number of characters required to represent `r` as a zero-terminated string in the given `radix`.
- `number\bigint\mp_rat_to_decimal` — Converts the value of `r` to a string in decimal-point notation with the specified radix, writing no more than `limit` bytes of data to the given output buffer.
- `number\bigint\mp_rat_to_ints` — Reports whether the numerator and denominator of `r` can be represented as small signed integers, and if so stores the corresponding values to `num` and `den`.
- `number\bigint\mp_rat_to_string` — Converts `r` to a zero-terminated string of the format `"n/d"` with `n` and `d` in the specified radix and writing no more than `limit` bytes to the given output buffer `str`.


<a id="family-integers"></a>
### Integers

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
- `number\bigint\mp_int_read_binary` — Reads a 2's complement binary value from `buf` into `z`, where `len` is the length of the buffer.
- `number\bigint\mp_int_read_cstring` — Reads a string of ASCII digits in the specified `radix` from the zero terminated `str` provided into `z`.
- `number\bigint\mp_int_read_string` — Reads a string of ASCII digits in the specified `radix` from the zero terminated `str` provided into `z`.
- `number\bigint\mp_int_read_unsigned` — Reads an unsigned binary value from `buf` into `z`, where `len` is the length of the buffer.
- `number\bigint\mp_int_set_uvalue` — Sets `z` to the value of the specified unsigned `value`.
- `number\bigint\mp_int_set_value` — Sets `z` to the value of the specified signed `value`.
- `number\bigint\mp_int_string_len` — Reports the minimum number of characters required to represent `z` as a zero-terminated string in the given `radix`.
- `number\bigint\mp_int_to_binary` — Converts `z` to 2's complement binary, writing at most `limit` bytes into the given `buf`.
- `number\bigint\mp_int_to_int`
- `number\bigint\mp_int_to_string` — Converts `z` to a zero-terminated string of characters in the specified `radix`, writing at most `limit` characters to `str` including the terminating NUL value.
- `number\bigint\mp_int_to_uint`
- `number\bigint\mp_int_to_unsigned` — Converts the magnitude of `z` to unsigned binary, writing at most `limit` bytes into the given `buf`.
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
## Comparison and number classification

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
- `number\bigint\mp_int_is_even` — Reports whether `z` is even, having remainder 0 when divided by 2.
- `number\bigint\mp_int_is_odd` — Reports whether `z` is odd, having remainder 1 when divided by 2.
- `number\bigint\mp_int_is_pow2`
- `number\bigint\mp_is_square`
- `number\bigint\mp_iseven`
- `number\bigint\mp_isodd`
- `number\bigint\mp_rat_compare`
- `number\bigint\mp_rat_compare_unsigned`
- `number\bigint\mp_rat_compare_value`
- `number\bigint\mp_rat_compare_zero`
- `number\bigint\mp_rat_is_integer` — Reports whether `r` is an integer, having canonical denominator 1.
- `number\bigint\mp_rat_sign` — Reports the sign of `r`.
- `number\bigint\mp_signed_bin_size`
- `number\bigint\mp_signed_rsh`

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
- `number\bigint\mp_int_abs` — Sets `c` to the absolute value of `a`.
- `number\bigint\mp_int_add` — Sets `c` to the sum of `a` and `b`.
- `number\bigint\mp_int_add_value` — Sets `c` to the sum of `a` and `value`.
- `number\bigint\mp_int_div` — Sets `q` and `r` to the quotient and remainder of `a / b`, so that the equation `a == b*q + r` is satisfied and `0 <= \|r\| < \|b\|`.
- `number\bigint\mp_int_div_pow2` — Sets `q` and `r` to the quotient and remainder of `a / 2^p2`.
- `number\bigint\mp_int_div_value` — Sets `q` and `*r` to the quotient and remainder of `a / value`.
- `number\bigint\mp_int_mod` — Sets `c` to the remainder of `a / m`.
- `number\bigint\mp_int_mod_value` — Sets `*r` to the remainder of `a / value`.
- `number\bigint\mp_int_mul` — Sets `c` to the product of `a` and `b`.
- `number\bigint\mp_int_mul_pow2` — Sets `c` to the product of `a` and `2^p2`.
- `number\bigint\mp_int_mul_value` — Sets `c` to the product of `a` and `value`.
- `number\bigint\mp_int_multiply_threshold`
- `number\bigint\mp_int_neg` — Sets `c` to the additive inverse (negation) of `a`.
- `number\bigint\mp_int_sqr` — Sets `c` to the square of `a`.
- `number\bigint\mp_int_sub` — Sets `c` to the difference of `a` less `b`.
- `number\bigint\mp_int_sub_value` — Sets `c` to the difference of `a` less `value`.
- `number\bigint\mp_int_zero` — Sets `z` to zero.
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
### Rational numbers

- `number\bigint\mp_rat_abs` — Sets `c` to the absolute value of `a`.
- `number\bigint\mp_rat_add` — Sets `c` to the sum of `a` and `b`.
- `number\bigint\mp_rat_add_int` — Sets `c` to the sum of `a` and integer `b`.
- `number\bigint\mp_rat_div` — Sets `c` to the ratio `a / b` if that ratio is defined.
- `number\bigint\mp_rat_div_int` — Sets `c` to the ratio `a / b` if that ratio is defined.
- `number\bigint\mp_rat_mul` — Sets `c` to the product of `a` and `b`.
- `number\bigint\mp_rat_mul_int` — Sets `c` to the product of `a` and integer `b`.
- `number\bigint\mp_rat_neg` — Sets `c` to the absolute value of `a`.
- `number\bigint\mp_rat_recip` — Sets `c` to the reciprocal of `a` if the reciprocal is defined.
- `number\bigint\mp_rat_sub` — Sets `c` to the difference of `a` less `b`.
- `number\bigint\mp_rat_sub_int` — Sets `c` to the difference of `a` less integer `b`.
- `number\bigint\mp_rat_zero` — Sets `r` to zero.


<a id="purpose-bits"></a>
## Bit operations and shifts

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
## Rounding and precision

- `number\bigint\mp_int_default_precision` — Sets the default number of digits allocated to an `mp_int` constructed by `mp_int_init_size()` with `prec == 0`.

<a id="purpose-transcendental"></a>
## Powers, roots and special functions

- `number\bigint\mp_2expt`
- `number\bigint\mp_expt_d`
- `number\bigint\mp_expt_d_ex`
- `number\bigint\mp_expt_n`
- `number\bigint\mp_expt_u32`
- `number\bigint\mp_int_expt` — Sets `c` to the value of `a` raised to the `b` power.
- `number\bigint\mp_int_expt_full` — Sets `c` to the value of `a` raised to the `b` power.
- `number\bigint\mp_int_expt_value` — Sets `c` to the value of `a` raised to the `b` power.
- `number\bigint\mp_int_root` — Set `c` to the `b`th root of `a`, truncated toward zero, using Newton's root-finding algorithm.
- `number\bigint\mp_int_sqrt` — Set `c` to the integer part of the square root of `a`.
- `number\bigint\mp_log_n`
- `number\bigint\mp_log_u32`
- `number\bigint\mp_n_root`
- `number\bigint\mp_n_root_ex`
- `number\bigint\mp_rat_expt` — Sets `c` to the value of `a` raised to the `b` power.
- `number\bigint\mp_root_n`
- `number\bigint\mp_root_u32`
- `number\bigint\mp_sqrt`

<a id="purpose-number-theory"></a>
## Divisibility, primes and combinatorics

This section covers GCD, inverses and modular arithmetic, primality testing and parameters for probabilistic tests. The modulus and round count are explicit where required by the method.


<a id="family-integers-3"></a>
### Integers

- `number\bigint\mp_dr_is_modulus`
- `number\bigint\mp_dr_reduce`
- `number\bigint\mp_dr_setup`
- `number\bigint\mp_exptmod`
- `number\bigint\mp_exteuclid`
- `number\bigint\mp_gcd`
- `number\bigint\mp_int_divisible_value` — Reports whether `a` is divisible by `v`.
- `number\bigint\mp_int_egcd` — Sets `c` to the greatest common divisor of `a` and `b`, and sets `x` and `y` to values satisfying Bezout's identity `gcd(a, b) = ax + by`.
- `number\bigint\mp_int_exptmod` — Sets `c` to the value of `a` raised to the `b` power, reduced modulo `m`.
- `number\bigint\mp_int_exptmod_bvalue` — Sets `c` to the value of `value` raised to the `b` power, modulo `m`.
- `number\bigint\mp_int_exptmod_evalue` — Sets `c` to the value of `a` raised to the `value` power, modulo `m`.
- `number\bigint\mp_int_exptmod_known` — Sets `c` to the value of `a` raised to the `b` power, reduced modulo `m`, given a precomputed reduction constant `mu` defined for Barrett's modular reduction algorithm.
- `number\bigint\mp_int_gcd` — Sets `c` to the greatest common divisor of `a` and `b`.
- `number\bigint\mp_int_invmod` — Sets `c` to the multiplicative inverse of `a` modulo `m`, if it exists.
- `number\bigint\mp_int_lcm` — Sets `c` to the least common multiple of `a` and `b`.
- `number\bigint\mp_int_redux_const` — Sets `c` to the reduction constant for Barrett reduction by modulus `m`.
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

- `number\bigint\mp_rat_reduce` — Reduces `r` in-place to lowest terms and canonical form.


<a id="purpose-random"></a>
## Random numbers and distributions

- `number\bigint\mp_rand`
- `number\bigint\mp_rand_digit`
- `number\bigint\mp_rand_source`

<a id="purpose-context"></a>
## Contexts, memory and diagnostics


<a id="family-integers-4"></a>
### Integers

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
- `number\bigint\mp_int_alloc` — Allocates a fresh zero-valued `mpz_t` on the heap, returning NULL in case of error.
- `number\bigint\mp_int_clear` — Releases the storage used by `z`.
- `number\bigint\mp_int_copy` — Replaces the value of `c` with a copy of the value of `a`.
- `number\bigint\mp_int_free` — Releases the storage used by `z` and also `z` itself.
- `number\bigint\mp_int_init` — Initializes `z` with 1-digit precision and sets it to zero.
- `number\bigint\mp_int_init_copy` — Initializes `z` to be a copy of an already-initialized value in `old`.
- `number\bigint\mp_int_init_size` — Initializes `z` with at least `prec` digits of storage, and sets it to zero.
- `number\bigint\mp_int_init_uvalue` — Initializes `z` to the specified unsigned `value` at default precision.
- `number\bigint\mp_int_init_value` — Initializes `z` to the specified signed `value` at default precision.
- `number\bigint\mp_int_swap` — Swaps the values and storage between `a` and `c`.
- `number\bigint\mp_radix_size`
- `number\bigint\mp_sbin_size`
- `number\bigint\mp_shrink`
- `number\bigint\mp_ubin_size`
- `number\bigint\mp_unsigned_bin_size`


<a id="family-rational-4"></a>
### Rational numbers

- `number\bigint\mp_rat_alloc` — Allocates a fresh zero-valued `mpq_t` on the heap, returning NULL in case of error.
- `number\bigint\mp_rat_clear` — Releases the storage used by `r`.
- `number\bigint\mp_rat_copy` — Sets `c` to a copy of the value of `a`.
- `number\bigint\mp_rat_free` — Releases the storage used by `r` and also `r` itself.
- `number\bigint\mp_rat_init` — Initializes `r` with 1-digit precision and sets it to zero.
- `number\bigint\mp_rat_init_copy` — Initializes `r` to be a copy of an already-initialized value in `old`.
- `number\bigint\mp_rat_init_size` — Initializes `r` with at least `n_prec` digits of storage for the numerator and `d_prec` digits of storage for the denominator, and value zero.


[All operator groups](../operators.en.md)
