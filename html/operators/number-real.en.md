# Real arithmetic

Real arithmetic — the libbf and LibTomFloat libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `number\real`.

Configurable-precision numbers require prepared storage and calculation parameters. Choose precision and rounding, create operands, perform operations and release them through their corresponding method family.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libbf | [Help](../../docs/core_catalog/bindings/numeric_extra_libbf.help.lmx) | [Adapters](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3) | Arbitrary-precision binary floating-point arithmetic. |
| LibTomFloat | [Help](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.help.lmx) | [Adapters](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.lm3) | Multiprecision floating-point arithmetic backed by LibTomMath integer mantissas. |

## Contents

- [Numeric constants](#purpose-constants)
- [Conversion and formatting](#purpose-conversion)
- [Comparison and number classification](#purpose-comparison)
- [Arithmetic](#purpose-arithmetic)
- [Bit operations and shifts](#purpose-bits)
- [Rounding and precision](#purpose-rounding)
- [Trigonometric functions](#purpose-trigonometry)
- [Powers, roots and special functions](#purpose-transcendental)
- [Contexts, memory and diagnostics](#purpose-context)

<a id="purpose-constants"></a>
## Numeric constants

Mathematical constants are computed with specified precision and rounding so their representations suit subsequent operations.

| Arguments | Meaning and use |
| --- | --- |
| `a`, `T` | Number receiving the selected constant. |
| `prec`, `flags` | libbf precision in bits and rounding/exponent-limit flags. |

- [`number\real\bf_const_log2`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L1603)
- [`number\real\bf_const_pi`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L1617)
- [`number\real\mpf_const_0`](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.lm3#L636)
- [`number\real\mpf_const_1pi`](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.lm3#L648)
- [`number\real\mpf_const_1r2`](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.lm3#L660)
- [`number\real\mpf_const_2pi`](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.lm3#L672)
- [`number\real\mpf_const_2rpi`](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.lm3#L684)
- [`number\real\mpf_const_d`](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.lm3#L696)
- [`number\real\mpf_const_e`](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.lm3#L709)
- [`number\real\mpf_const_l10e`](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.lm3#L721)
- [`number\real\mpf_const_l2e`](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.lm3#L733)
- [`number\real\mpf_const_le2`](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.lm3#L745)
- [`number\real\mpf_const_ln_d`](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.lm3#L757)
- [`number\real\mpf_const_pi`](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.lm3#L770)
- [`number\real\mpf_const_pi2`](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.lm3#L782)
- [`number\real\mpf_const_pi4`](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.lm3#L794)
- [`number\real\mpf_const_r2`](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.lm3#L806)
- [`number\real\mpf_const_sqrt_d`](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.lm3#L818)

<a id="purpose-conversion"></a>
## Conversion and formatting


<a id="family-binary"></a>
### Binary values

| Arguments | Meaning and use |
| --- | --- |
| `r`, `a` | Destination for parsing in `bf_atof`/`bf_atof2`; destination and source in `bf_set(r, a)`. In `bf_get_*`/`bf_ftoa`, `a` is the source number. |
| `str`, `pnext`, `pexponent`, `radix` | Numeric text, parse-end output, separately returned exponent and radix. In `print_str`, `str` is a label. |
| `pres`, `plen` | `pres` receives the converted machine number; `plen` receives the length of the string returned by `bf_ftoa`. |
| `prec`, `flags`, `rnd_mode` | Parsing uses `prec` bits. Formatting selects significant digits (`FIXED`), fractional digits (`FRAC`) or round-trip precision (`FREE`). `flags`/`rnd_mode` select formatting and rounding. |
| `s`, `data`, `len`, `offset`, `new_size`, `buf`, `buf_size` | In `dbuf_*`, `s` is mutable buffer state, `data`/`len` are input bytes and count, `offset` is the write position and `new_size` the capacity. String-copy forms write `buf` with byte capacity `buf_size`. |
| `val`, `d`, `is_neg`, `c` | Machine number or byte to store; `is_neg` selects the sign of zero or infinity. In `unicode_to_utf8`, `c` is a Unicode code point. |
| `p`, `max_len`, `pp` | UTF-8 start, available byte count and output address of the next character in `unicode_from_utf8`. |

- [`number\real\bf_atof`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L1463)
- [`number\real\bf_atof2`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L1480)
- [`number\real\bf_ftoa`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L1746)
- [`number\real\bf_get_exp_bits`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L1762)
- [`number\real\bf_get_exp_min`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L1774)
- [`number\real\bf_get_fft_size`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L1786)
- [`number\real\bf_get_float64`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L1800)
- [`number\real\bf_get_int32`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L1814)
- [`number\real\bf_get_int64`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L1828)
- [`number\real\bf_get_uint64`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L1842)
- [`number\real\bf_print_str`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2175)
- [`number\real\bf_set`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2277)
- [`number\real\bf_set_exp_bits`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2290)
- [`number\real\bf_set_float64`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2302)
- [`number\real\bf_set_inf`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2315)
- [`number\real\bf_set_nan`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2328)
- [`number\real\bf_set_si`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2340)
- [`number\real\bf_set_ui`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2353)
- [`number\real\bf_set_zero`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2366)
- [`number\real\dbuf_error`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L3033)
- [`number\real\dbuf_free`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L3045)
- [`number\real\dbuf_init`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L3057)
- [`number\real\dbuf_init2`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L3069)
- [`number\real\dbuf_printf`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L3083)
- [`number\real\dbuf_put`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L3097)
- [`number\real\dbuf_put_u16`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L3111)
- [`number\real\dbuf_put_u32`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L3124)
- [`number\real\dbuf_putc`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L3137)
- [`number\real\dbuf_putstr`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L3150)
- [`number\real\dbuf_realloc`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L3163)
- [`number\real\dbuf_write`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L3176)
- [`number\real\get_u16`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L3191)
- [`number\real\get_u32`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L3203)
- [`number\real\mp_print_str`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L3262)
- [`number\real\mpf_from_string`](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.lm3#L924)
- [`number\real\mpf_to_string`](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.lm3#L1202)
- [`number\real\pstrcat`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L3306)
- [`number\real\pstrcpy`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L3320)
- [`number\real\put_u16`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L3334)
- [`number\real\put_u32`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L3347)
- [`number\real\strstart`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L3360)
- [`number\real\unicode_from_utf8`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L3374)
- [`number\real\unicode_to_utf8`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L3388)


<a id="family-decimal"></a>
### Decimal values

| Arguments | Meaning and use |
| --- | --- |
| `r`, `a` | `r` is the destination and `a` the source; `set_si`/`set_ui` take a machine integer as source. |
| `str`, `pnext` | Numeric text and parse-end output; in `print_str`, `str` is a label. |
| `pres`, `plen` | `pres` receives the integer result of `get_int32`; `plen` receives the returned `ftoa` string length. |
| `prec`, `flags` | Decimal computation precision is in decimal digits; `bfdec_to_f` produces a binary result and takes bit precision. Formatting flags select the format and `prec` specifies significant or fractional digits. |
| `is_neg` | Sign of the zero or infinity being set. |

- [`number\real\bfdec_atof`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2486)
- [`number\real\bfdec_from_f`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2626)
- [`number\real\bfdec_ftoa`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2641)
- [`number\real\bfdec_get_int32`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2656)
- [`number\real\bfdec_print_str`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2816)
- [`number\real\bfdec_set`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2886)
- [`number\real\bfdec_set_inf`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2899)
- [`number\real\bfdec_set_nan`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2912)
- [`number\real\bfdec_set_si`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2924)
- [`number\real\bfdec_set_ui`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2937)
- [`number\real\bfdec_set_zero`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2950)
- [`number\real\bfdec_to_f`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2994)


<a id="purpose-comparison"></a>
## Comparison and number classification

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b` | Numbers to compare or test. |
| `val`, `min_val`, `max_val`, `res` | Small value, interval bounds and separate result location in applicable forms. |

- [`number\real\bf_cmp`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L1525)
- [`number\real\bf_cmp_eq`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L1538)
- [`number\real\bf_cmp_full`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L1551)
- [`number\real\bf_cmp_le`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L1564)
- [`number\real\bf_cmp_lt`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L1577)
- [`number\real\bf_cmpu`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L1590)
- [`number\real\bf_is_finite`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L1868)
- [`number\real\bf_is_nan`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L1880)
- [`number\real\bf_is_zero`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L1892)
- [`number\real\bf_isqrt`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L1904)
- [`number\real\bf_max`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L1986)
- [`number\real\bf_min`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2012)
- [`number\real\bfdec_cmp`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2502)
- [`number\real\bfdec_cmp_eq`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2515)
- [`number\real\bfdec_cmp_full`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2528)
- [`number\real\bfdec_cmp_le`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2541)
- [`number\real\bfdec_cmp_lt`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2554)
- [`number\real\bfdec_cmpu`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2567)
- [`number\real\bfdec_is_finite`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2682)
- [`number\real\bfdec_is_nan`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2694)
- [`number\real\bfdec_is_zero`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2706)
- [`number\real\clamp_int`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L1324)
- [`number\real\max_int`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L1350)
- [`number\real\min_int`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L1359)
- [`number\real\mpf_cmp`](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.lm3#L609)
- [`number\real\mpf_cmp_d`](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.lm3#L622)

<a id="example-capi_da0b7b16007e4fd2"></a>
### Example: `number\real\bf_cmp`

Compare finite LibBF values 2 and 3.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_numeric_extra_libbf\capi_da0b7b16007e4fd2(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `arg_a` | A live bf_t set exactly to 2 with bf_set_ui after bf_init. |
| `arg_b` | A live bf_t in the same valid allocation context, set exactly to 3. |

Conditions of this example:

- The fixture checks both initializations and setters; the values contain neither NaN nor infinity.
- The comparison borrows both values. Call bf_delete for each before ending its owning context.

The example check expects: `-1`.

[LMX example](../../docs/core_catalog/bindings/numeric_extra_libbf.help.lmx#L48) · [LMX test](../../docs/core_catalog/bindings/numeric_extra_libbf.help.lmx#L65)


<a id="example-capi_48095c3c0ba9665c"></a>
### Example: `number\real\mpf_cmp`

Compare normalized finite mp_float values 1 and 2 at the same precision.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_numeric_extra_libtomfloat\capi_48095c3c0ba9665c(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `arg_a` | An initialized normalized mp_float representing exactly 1. |
| `arg_b` | An initialized normalized mp_float representing exactly 2 at the same precision. |

Conditions of this example:

- Use the retained LibTomMath ABI with this LibTomFloat build; prepare both values with successful library setters.
- The fixture clears both mp_float values after comparison; the comparison does not transfer ownership.

The example check expects: `-1`.

[LMX example](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.help.lmx#L48) · [LMX test](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.help.lmx#L65)


<a id="purpose-arithmetic"></a>
## Arithmetic


<a id="family-binary-2"></a>
### Binary values

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b`, `b1` | Input operands. In unary `mpf_abs`/`mpf_neg`/`mpf_inv`/`mpf_sqr` and `mpf_mul_2`/`mpf_div_2`, `b` receives the result. |
| `r`, `c`, `q`, `pq` | `r` is the libbf result, `c` the binary LibTomFloat result; `divrem` writes quotient/remainder to `q`/`r`. `pq` receives low quotient bits in `remquo`. `bf_neg` and `bf_mul_2exp` modify `r` in place. |
| `prec`, `flags`, `rnd_mode` | Bit precision, result-format flags and rounding mode; division uses `rnd_mode` to round the quotient. |
| `T`, `radix`, `expn`, `e`, `a1`, `is_inv`, `is_ceil1` | `mul_pow_radix` computes `T × radix^expn`; `mul_2exp` computes `r × 2^e`. `mul_log2_radix` scales `a1` by `log2(radix)` or its reciprocal (`is_inv`), rounding upward when `is_ceil1` is set. |
| `op1`, `op2`, `op1_size`, `op2_size`, `n`, `carry` | For limb-array integers: input arrays and lengths in `limb_t` elements; `mp_add` reads `n` limbs from each array and the input `carry`. |
| `res`, `result`, `tab`, `tabr`, `taba` | `res`/`result` receive the sum/product; `mp_add_ui` modifies `tab`. `mp_recip` reads `n` limbs from `taba` and writes `n+1` limbs to `tabr`. |

- [`number\real\bf_add`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L1385)
- [`number\real\bf_add_si`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L1401)
- [`number\real\bf_div`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L1684)
- [`number\real\bf_divrem`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L1700)
- [`number\real\bf_mul`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2038)
- [`number\real\bf_mul_2exp`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2054)
- [`number\real\bf_mul_log2_radix`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2069)
- [`number\real\bf_mul_pow_radix`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2084)
- [`number\real\bf_mul_si`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2101)
- [`number\real\bf_mul_ui`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2117)
- [`number\real\bf_neg`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2133)
- [`number\real\bf_rem`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2202)
- [`number\real\bf_remquo`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2219)
- [`number\real\bf_sub`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2423)
- [`number\real\mp_add`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L3215)
- [`number\real\mp_add_ui`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L3231)
- [`number\real\mp_mul`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L3245)
- [`number\real\mp_recip`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L3276)
- [`number\real\mpf_abs`](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.lm3#L504)
- [`number\real\mpf_add`](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.lm3#L530)
- [`number\real\mpf_add_d`](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.lm3#L544)
- [`number\real\mpf_div`](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.lm3#L857)
- [`number\real\mpf_div_2`](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.lm3#L871)
- [`number\real\mpf_div_d`](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.lm3#L884)
- [`number\real\mpf_inv`](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.lm3#L978)
- [`number\real\mpf_mul`](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.lm3#L1029)
- [`number\real\mpf_mul_2`](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.lm3#L1043)
- [`number\real\mpf_mul_d`](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.lm3#L1056)
- [`number\real\mpf_neg`](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.lm3#L1070)
- [`number\real\mpf_sqr`](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.lm3#L1135)
- [`number\real\mpf_sub`](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.lm3#L1161)
- [`number\real\mpf_sub_d`](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.lm3#L1175)


<a id="family-decimal-2"></a>
### Decimal values

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b`, `b1` | Input decimal numbers; `b1` is a machine integer for mixed operations. |
| `r`, `q` | Destination; `divrem` writes quotient to `q` and remainder to `r`. `bfdec_neg` changes the sign of `r` in place. |
| `prec` | Result precision in decimal digits. |
| `flags`, `rnd_mode` | Rounding mode and result-representation limits. |

- [`number\real\bfdec_add`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2454)
- [`number\real\bfdec_add_si`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2470)
- [`number\real\bfdec_div`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2592)
- [`number\real\bfdec_divrem`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2608)
- [`number\real\bfdec_mul`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2744)
- [`number\real\bfdec_mul_si`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2760)
- [`number\real\bfdec_neg`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2776)
- [`number\real\bfdec_rem`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2829)
- [`number\real\bfdec_sub`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2978)


<a id="purpose-bits"></a>
## Bit operations and shifts

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b` | Input integer values. `clz32`/`clz64` and `ctz32`/`ctz64` take a machine word `a`. |
| `r` | Destination for the bitwise operation on `a` and `b`. |

- [`number\real\bf_logic_or`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L1945)
- [`number\real\bf_logic_and`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L1931)
- [`number\real\bf_logic_xor`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L1959)
- [`number\real\clz32`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L1334)
- [`number\real\clz64`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L3009)
- [`number\real\ctz32`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L1342)
- [`number\real\ctz64`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L3021)

<a id="purpose-rounding"></a>
## Rounding and precision

| Arguments | Meaning and use |
| --- | --- |
| `a`, `r` | Number normalized or rounded in place; `bf_can_round` only inspects `a`. |
| `prec`, `prec1`, `radix` | Precision: bits for binary libbf/LibTomFloat, decimal digits for `bfdec_*`. |
| `flags`, `rnd_mode` | Rounding mode and result-representation limits. |
| `k` | In `bf_can_round`, specifies the known approximation-error bound: `\|exact − a\| ≤ 2^(EXP(a)−k)`. |

- [`number\real\bf_can_round`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L1498)
- [`number\real\bf_normalize_and_round`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2145)
- [`number\real\bf_rint`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2250)
- [`number\real\bf_round`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2263)
- [`number\real\bfdec_normalize_and_round`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2788)
- [`number\real\bfdec_rint`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2859)
- [`number\real\bfdec_round`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2872)
- [`number\real\mpf_normalize`](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.lm3#L1083)
- [`number\real\mpf_normalize_to`](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.lm3#L1095)

<a id="purpose-trigonometry"></a>
## Trigonometric functions

| Arguments | Meaning and use |
| --- | --- |
| `a`, `x`, `y` | Input number; direct trigonometric functions accept radians and inverse functions return radians. `atan2` takes coordinates in `y, x` order. |
| `r`, `b` | Destination: `r` in libbf, `b` in LibTomFloat. |
| `prec`, `flags` | libbf bit precision, rounding mode and representation limits. |

- [`number\real\bf_acos`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L1370)
- [`number\real\bf_asin`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L1417)
- [`number\real\bf_atan`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L1432)
- [`number\real\bf_atan2`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L1447)
- [`number\real\bf_cos`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L1657)
- [`number\real\bf_sin`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2379)
- [`number\real\bf_tan`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2439)
- [`number\real\mpf_acos`](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.lm3#L517)
- [`number\real\mpf_asin`](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.lm3#L558)
- [`number\real\mpf_atan`](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.lm3#L571)
- [`number\real\mpf_cos`](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.lm3#L844)
- [`number\real\mpf_sin`](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.lm3#L1122)
- [`number\real\mpf_tan`](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.lm3#L1189)

<a id="purpose-transcendental"></a>
## Powers, roots and special functions

| Arguments | Meaning and use |
| --- | --- |
| `a`, `x`, `y`, `b` | Input number or base and exponent. In unary LibTomFloat `mpf_exp`/`mpf_ln`/`mpf_sqrt`/`mpf_invsqrt`, `b` is the destination. |
| `r`, `c`, `rem1` | Result in libbf `r` or `mpf_pow` `c`; `bf_sqrtrem` separately writes the remainder to `rem1`. |
| `prec`, `flags` | Result precision: bits for `bf_*`, decimal digits for `bfdec_*`; `flags` selects rounding and representation limits. |
| `tabs`, `taba`, `n` | In `mp_sqrtrem`, `taba` holds 2n input limbs; `tabs` receives n root limbs and the low limbs of `taba` receive the remainder. |

- [`number\real\bf_exp`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L1718)
- [`number\real\bf_log`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L1916)
- [`number\real\bf_pow`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2159)
- [`number\real\bf_sqrt`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2394)
- [`number\real\bf_sqrtrem`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2409)
- [`number\real\bfdec_pow_ui`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2802)
- [`number\real\bfdec_sqrt`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2963)
- [`number\real\mp_sqrtrem`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L3291)
- [`number\real\mpf_exp`](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.lm3#L911)
- [`number\real\mpf_invsqrt`](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.lm3#L991)
- [`number\real\mpf_ln`](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.lm3#L1016)
- [`number\real\mpf_pow`](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.lm3#L1108)
- [`number\real\mpf_sqrt`](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.lm3#L1148)

<a id="purpose-context"></a>
## Contexts, memory and diagnostics

| Arguments | Meaning and use |
| --- | --- |
| `s` | libbf context owning allocation settings and constant caches. |
| `a`, `r`, `src`, `dest` | Numbers to initialize, copy or release. |
| `radix`, `len`, `size`, `ptr` | In LibTomFloat, `radix` is mantissa precision in bits; `len`/`size` and `ptr` control storage. |
| `realloc_func`, `realloc_opaque` | Context reallocation function and its user data. |

- [`number\real\bf_clear_cache`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L1513)
- [`number\real\bf_context_end`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L1631)
- [`number\real\bf_context_init`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L1643)
- [`number\real\bf_delete`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L1672)
- [`number\real\bf_free`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L1733)
- [`number\real\bf_init`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L1855)
- [`number\real\bf_malloc`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L1973)
- [`number\real\bf_memcpy`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L1999)
- [`number\real\bf_move`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2025)
- [`number\real\bf_realloc`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2188)
- [`number\real\bf_resize`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2237)
- [`number\real\bfdec_delete`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2580)
- [`number\real\bfdec_init`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2669)
- [`number\real\bfdec_memcpy`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2718)
- [`number\real\bfdec_move`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2731)
- [`number\real\bfdec_resize`](../../docs/core_catalog/bindings/numeric_extra_libbf.lm3#L2846)
- [`number\real\mpf_clear`](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.lm3#L584)
- [`number\real\mpf_clear_multi`](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.lm3#L596)
- [`number\real\mpf_copy`](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.lm3#L831)
- [`number\real\mpf_exch`](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.lm3#L898)
- [`number\real\mpf_init`](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.lm3#L938)
- [`number\real\mpf_init_copy`](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.lm3#L951)
- [`number\real\mpf_init_multi`](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.lm3#L964)
- [`number\real\mpf_iterations`](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.lm3#L1004)

[All operator groups](../operators.en.md)
