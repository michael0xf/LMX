# Real arithmetic

Real arithmetic — the libbf and LibTomFloat libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `number\real`.

Configurable-precision numbers require prepared storage and calculation parameters. Choose precision and rounding, create operands, perform operations and release them through their corresponding method family.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libbf | [Help](../../docs/core_catalog/bindings/numeric_extra_libbf.help.lmx) | [Adapters](../../docs/core_catalog/bindings/number.lm2#L19171) | Arbitrary-precision binary floating-point arithmetic. |
| LibTomFloat | [Help](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.help.lmx) | [Adapters](../../docs/core_catalog/bindings/number.lm2#L21751) | Multiprecision floating-point arithmetic backed by LibTomMath integer mantissas. |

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

- [`number\real\const_log2`](../../docs/core_catalog/bindings/number.lm2#L19738)
- [`number\real\const_pi`](../../docs/core_catalog/bindings/number.lm2#L19743)
- [`number\real\mpf_const_0`](../../docs/core_catalog/bindings/number.lm2#L21896)
- [`number\real\mpf_const_1pi`](../../docs/core_catalog/bindings/number.lm2#L21901)
- [`number\real\mpf_const_1r2`](../../docs/core_catalog/bindings/number.lm2#L21906)
- [`number\real\mpf_const_2pi`](../../docs/core_catalog/bindings/number.lm2#L21911)
- [`number\real\mpf_const_2rpi`](../../docs/core_catalog/bindings/number.lm2#L21916)
- [`number\real\mpf_const_d`](../../docs/core_catalog/bindings/number.lm2#L21799)
- [`number\real\mpf_const_e`](../../docs/core_catalog/bindings/number.lm2#L21921)
- [`number\real\mpf_const_l10e`](../../docs/core_catalog/bindings/number.lm2#L21926)
- [`number\real\mpf_const_l2e`](../../docs/core_catalog/bindings/number.lm2#L21931)
- [`number\real\mpf_const_le2`](../../docs/core_catalog/bindings/number.lm2#L21936)
- [`number\real\mpf_const_ln_d`](../../docs/core_catalog/bindings/number.lm2#L21783)
- [`number\real\mpf_const_pi`](../../docs/core_catalog/bindings/number.lm2#L21941)
- [`number\real\mpf_const_pi2`](../../docs/core_catalog/bindings/number.lm2#L21946)
- [`number\real\mpf_const_pi4`](../../docs/core_catalog/bindings/number.lm2#L21951)
- [`number\real\mpf_const_r2`](../../docs/core_catalog/bindings/number.lm2#L21956)
- [`number\real\mpf_const_sqrt_d`](../../docs/core_catalog/bindings/number.lm2#L21788)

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

- [`number\real\atof`](../../docs/core_catalog/bindings/number.lm2#L19806)
- [`number\real\atof2`](../../docs/core_catalog/bindings/number.lm2#L19823)
- [`number\real\ftoa`](../../docs/core_catalog/bindings/number.lm2#L19470)
- [`number\real\get_exp_bits`](../../docs/core_catalog/bindings/number.lm2#L20449)
- [`number\real\get_exp_min`](../../docs/core_catalog/bindings/number.lm2#L20145)
- [`number\real\get_fft_size`](../../docs/core_catalog/bindings/number.lm2#L19342)
- [`number\real\get_float64`](../../docs/core_catalog/bindings/number.lm2#L19790)
- [`number\real\get_int32`](../../docs/core_catalog/bindings/number.lm2#L19450)
- [`number\real\get_int64`](../../docs/core_catalog/bindings/number.lm2#L19455)
- [`number\real\get_uint64`](../../docs/core_catalog/bindings/number.lm2#L19245)
- [`number\real\print_str`](../../docs/core_catalog/bindings/number.lm2#L19277)
- [`number\real\set`](../../docs/core_catalog/bindings/number.lm2#L20297)
- [`number\real\set_exp_bits`](../../docs/core_catalog/bindings/number.lm2#L19177)
- [`number\real\set_float64`](../../docs/core_catalog/bindings/number.lm2#L19620)
- [`number\real\set_inf`](../../docs/core_catalog/bindings/number.lm2#L19659)
- [`number\real\set_nan`](../../docs/core_catalog/bindings/number.lm2#L20261)
- [`number\real\set_si`](../../docs/core_catalog/bindings/number.lm2#L19637)
- [`number\real\set_ui`](../../docs/core_catalog/bindings/number.lm2#L20119)
- [`number\real\set_zero`](../../docs/core_catalog/bindings/number.lm2#L19664)
- [`number\real\dbuf_error`](../../docs/core_catalog/bindings/number.lm2#L20379)
- [`number\real\dbuf_free`](../../docs/core_catalog/bindings/number.lm2#L20384)
- [`number\real\dbuf_init`](../../docs/core_catalog/bindings/number.lm2#L20389)
- [`number\real\dbuf_init2`](../../docs/core_catalog/bindings/number.lm2#L19329)
- [`number\real\dbuf_printf`](../../docs/core_catalog/bindings/number.lm2#L19316)
- [`number\real\dbuf_put`](../../docs/core_catalog/bindings/number.lm2#L19425)
- [`number\real\dbuf_put_u16`](../../docs/core_catalog/bindings/number.lm2#L19550)
- [`number\real\dbuf_put_u32`](../../docs/core_catalog/bindings/number.lm2#L19573)
- [`number\real\dbuf_putc`](../../docs/core_catalog/bindings/number.lm2#L19596)
- [`number\real\dbuf_putstr`](../../docs/core_catalog/bindings/number.lm2#L20411)
- [`number\real\dbuf_realloc`](../../docs/core_catalog/bindings/number.lm2#L19513)
- [`number\real\dbuf_write`](../../docs/core_catalog/bindings/number.lm2#L19538)
- [`number\real\get_u16`](../../docs/core_catalog/bindings/number.lm2#L20433)
- [`number\real\get_u32`](../../docs/core_catalog/bindings/number.lm2#L20438)
- [`number\real\mp_print_str`](../../docs/core_catalog/bindings/number.lm2#L19354)
- [`number\real\mpf_from_string`](../../docs/core_catalog/bindings/number.lm2#L21880)
- [`number\real\mpf_to_string`](../../docs/core_catalog/bindings/number.lm2#L21867)
- [`number\real\pstrcat`](../../docs/core_catalog/bindings/number.lm2#L19204)
- [`number\real\pstrcpy`](../../docs/core_catalog/bindings/number.lm2#L19216)
- [`number\real\put_u16`](../../docs/core_catalog/bindings/number.lm2#L19561)
- [`number\real\put_u32`](../../docs/core_catalog/bindings/number.lm2#L19584)
- [`number\real\strstart`](../../docs/core_catalog/bindings/number.lm2#L20423)
- [`number\real\unicode_from_utf8`](../../docs/core_catalog/bindings/number.lm2#L19228)
- [`number\real\unicode_to_utf8`](../../docs/core_catalog/bindings/number.lm2#L19608)


<a id="family-decimal"></a>
### Decimal values

| Arguments | Meaning and use |
| --- | --- |
| `r`, `a` | `r` is the destination and `a` the source; `set_si`/`set_ui` take a machine integer as source. |
| `str`, `pnext` | Numeric text and parse-end output; in `print_str`, `str` is a label. |
| `pres`, `plen` | `pres` receives the integer result of `get_int32`; `plen` receives the returned `ftoa` string length. |
| `prec`, `flags` | Decimal computation precision is in decimal digits; `bfdec_to_f` produces a binary result and takes bit precision. Formatting flags select the format and `prec` specifies significant or fractional digits. |
| `is_neg` | Sign of the zero or infinity being set. |

- [`number\real\bfdec_atof`](../../docs/core_catalog/bindings/number.lm2#L19838)
- [`number\real\bfdec_from_f`](../../docs/core_catalog/bindings/number.lm2#L19926)
- [`number\real\bfdec_ftoa`](../../docs/core_catalog/bindings/number.lm2#L19484)
- [`number\real\bfdec_get_int32`](../../docs/core_catalog/bindings/number.lm2#L19240)
- [`number\real\bfdec_print_str`](../../docs/core_catalog/bindings/number.lm2#L19272)
- [`number\real\bfdec_set`](../../docs/core_catalog/bindings/number.lm2#L20282)
- [`number\real\bfdec_set_inf`](../../docs/core_catalog/bindings/number.lm2#L19649)
- [`number\real\bfdec_set_nan`](../../docs/core_catalog/bindings/number.lm2#L20246)
- [`number\real\bfdec_set_si`](../../docs/core_catalog/bindings/number.lm2#L19632)
- [`number\real\bfdec_set_ui`](../../docs/core_catalog/bindings/number.lm2#L20114)
- [`number\real\bfdec_set_zero`](../../docs/core_catalog/bindings/number.lm2#L19654)
- [`number\real\bfdec_to_f`](../../docs/core_catalog/bindings/number.lm2#L19936)


<a id="purpose-comparison"></a>
## Comparison and number classification

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b` | Numbers to compare or test. |
| `val`, `min_val`, `max_val`, `res` | Small value, interval bounds and separate result location in applicable forms. |

- [`number\real\cmp`](../../docs/core_catalog/bindings/number.lm2#L20201)
- [`number\real\cmp_eq`](../../docs/core_catalog/bindings/number.lm2#L20206)
- [`number\real\cmp_full`](../../docs/core_catalog/bindings/number.lm2#L20211)
- [`number\real\cmp_le`](../../docs/core_catalog/bindings/number.lm2#L20216)
- [`number\real\cmp_lt`](../../docs/core_catalog/bindings/number.lm2#L20221)
- [`number\real\cmpu`](../../docs/core_catalog/bindings/number.lm2#L20226)
- [`number\real\is_finite`](../../docs/core_catalog/bindings/number.lm2#L20150)
- [`number\real\is_nan`](../../docs/core_catalog/bindings/number.lm2#L20155)
- [`number\real\is_zero`](../../docs/core_catalog/bindings/number.lm2#L20160)
- [`number\real\isqrt`](../../docs/core_catalog/bindings/number.lm2#L20342)
- [`number\real\max`](../../docs/core_catalog/bindings/number.lm2#L20353)
- [`number\real\min`](../../docs/core_catalog/bindings/number.lm2#L20358)
- [`number\real\bfdec_cmp`](../../docs/core_catalog/bindings/number.lm2#L20171)
- [`number\real\bfdec_cmp_eq`](../../docs/core_catalog/bindings/number.lm2#L20176)
- [`number\real\bfdec_cmp_full`](../../docs/core_catalog/bindings/number.lm2#L20181)
- [`number\real\bfdec_cmp_le`](../../docs/core_catalog/bindings/number.lm2#L20186)
- [`number\real\bfdec_cmp_lt`](../../docs/core_catalog/bindings/number.lm2#L20191)
- [`number\real\bfdec_cmpu`](../../docs/core_catalog/bindings/number.lm2#L20196)
- [`number\real\bfdec_is_finite`](../../docs/core_catalog/bindings/number.lm2#L20130)
- [`number\real\bfdec_is_nan`](../../docs/core_catalog/bindings/number.lm2#L20135)
- [`number\real\bfdec_is_zero`](../../docs/core_catalog/bindings/number.lm2#L20140)
- [`number\real\clamp_int`](../../docs/core_catalog/bindings/number.lm2#L20486)
- [`number\real\max_int`](../../docs/core_catalog/bindings/number.lm2#L20476)
- [`number\real\min_int`](../../docs/core_catalog/bindings/number.lm2#L20478)
- [`number\real\mpf_cmp`](../../docs/core_catalog/bindings/number.lm2#L21997)
- [`number\real\mpf_cmp_d`](../../docs/core_catalog/bindings/number.lm2#L21855)

<a id="example-capi_da0b7b16007e4fd2"></a>
### Example: `number\real\cmp`

Compare finite LibBF values 2 and 3.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: number\real\libbf\prepared\cmp(request := activeRequest)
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

[LMX example](../../docs/core_catalog/bindings/numeric_extra_libbf.help.lmx#L50) · [LMX test](../../docs/core_catalog/bindings/numeric_extra_libbf.help.lmx#L66)


<a id="example-capi_48095c3c0ba9665c"></a>
### Example: `number\real\mpf_cmp`

Compare normalized finite mp_float values 1 and 2 at the same precision.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: number\real\libtomfloat\prepared\mpf_cmp(request := activeRequest)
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

[LMX example](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.help.lmx#L50) · [LMX test](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.help.lmx#L66)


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

- [`number\real\add`](../../docs/core_catalog/bindings/number.lm2#L19981)
- [`number\real\add_si`](../../docs/core_catalog/bindings/number.lm2#L19853)
- [`number\real\div`](../../docs/core_catalog/bindings/number.lm2#L20006)
- [`number\real\divrem`](../../docs/core_catalog/bindings/number.lm2#L20087)
- [`number\real\mul`](../../docs/core_catalog/bindings/number.lm2#L20011)
- [`number\real\mul_2exp`](../../docs/core_catalog/bindings/number.lm2#L19725)
- [`number\real\mul_log2_radix`](../../docs/core_catalog/bindings/number.lm2#L19191)
- [`number\real\mul_pow_radix`](../../docs/core_catalog/bindings/number.lm2#L19897)
- [`number\real\mul_si`](../../docs/core_catalog/bindings/number.lm2#L19868)
- [`number\real\mul_ui`](../../docs/core_catalog/bindings/number.lm2#L20102)
- [`number\real\neg`](../../docs/core_catalog/bindings/number.lm2#L20256)
- [`number\real\rem`](../../docs/core_catalog/bindings/number.lm2#L20065)
- [`number\real\remquo`](../../docs/core_catalog/bindings/number.lm2#L19501)
- [`number\real\sub`](../../docs/core_catalog/bindings/number.lm2#L20016)
- [`number\real\mp_add`](../../docs/core_catalog/bindings/number.lm2#L19369)
- [`number\real\mp_add_ui`](../../docs/core_catalog/bindings/number.lm2#L19303)
- [`number\real\mp_mul`](../../docs/core_catalog/bindings/number.lm2#L19385)
- [`number\real\mp_recip`](../../docs/core_catalog/bindings/number.lm2#L19399)
- [`number\real\mpf_abs`](../../docs/core_catalog/bindings/number.lm2#L21977)
- [`number\real\mpf_add`](../../docs/core_catalog/bindings/number.lm2#L22079)
- [`number\real\mpf_add_d`](../../docs/core_catalog/bindings/number.lm2#L21828)
- [`number\real\mpf_div`](../../docs/core_catalog/bindings/number.lm2#L22084)
- [`number\real\mpf_div_2`](../../docs/core_catalog/bindings/number.lm2#L22007)
- [`number\real\mpf_div_d`](../../docs/core_catalog/bindings/number.lm2#L21833)
- [`number\real\mpf_inv`](../../docs/core_catalog/bindings/number.lm2#L22027)
- [`number\real\mpf_mul`](../../docs/core_catalog/bindings/number.lm2#L22089)
- [`number\real\mpf_mul_2`](../../docs/core_catalog/bindings/number.lm2#L22042)
- [`number\real\mpf_mul_d`](../../docs/core_catalog/bindings/number.lm2#L21838)
- [`number\real\mpf_neg`](../../docs/core_catalog/bindings/number.lm2#L22047)
- [`number\real\mpf_sqr`](../../docs/core_catalog/bindings/number.lm2#L22057)
- [`number\real\mpf_sub`](../../docs/core_catalog/bindings/number.lm2#L22099)
- [`number\real\mpf_sub_d`](../../docs/core_catalog/bindings/number.lm2#L21843)


<a id="family-decimal-2"></a>
### Decimal values

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b`, `b1` | Input decimal numbers; `b1` is a machine integer for mixed operations. |
| `r`, `q` | Destination; `divrem` writes quotient to `q` and remainder to `r`. `bfdec_neg` changes the sign of `r` in place. |
| `prec` | Result precision in decimal digits. |
| `flags`, `rnd_mode` | Rounding mode and result-representation limits. |

- [`number\real\bfdec_add`](../../docs/core_catalog/bindings/number.lm2#L19986)
- [`number\real\bfdec_add_si`](../../docs/core_catalog/bindings/number.lm2#L19858)
- [`number\real\bfdec_div`](../../docs/core_catalog/bindings/number.lm2#L19991)
- [`number\real\bfdec_divrem`](../../docs/core_catalog/bindings/number.lm2#L20082)
- [`number\real\bfdec_mul`](../../docs/core_catalog/bindings/number.lm2#L19996)
- [`number\real\bfdec_mul_si`](../../docs/core_catalog/bindings/number.lm2#L19863)
- [`number\real\bfdec_neg`](../../docs/core_catalog/bindings/number.lm2#L20241)
- [`number\real\bfdec_rem`](../../docs/core_catalog/bindings/number.lm2#L20060)
- [`number\real\bfdec_sub`](../../docs/core_catalog/bindings/number.lm2#L20001)


<a id="purpose-bits"></a>
## Bit operations and shifts

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b` | Input integer values. `clz32`/`clz64` and `ctz32`/`ctz64` take a machine word `a`. |
| `r` | Destination for the bitwise operation on `a` and `b`. |

- [`number\real\logic_or`](../../docs/core_catalog/bindings/number.lm2#L20314)
- [`number\real\logic_and`](../../docs/core_catalog/bindings/number.lm2#L20309)
- [`number\real\logic_xor`](../../docs/core_catalog/bindings/number.lm2#L20319)
- [`number\real\clz32`](../../docs/core_catalog/bindings/number.lm2#L21519)
- [`number\real\clz64`](../../docs/core_catalog/bindings/number.lm2#L20460)
- [`number\real\ctz32`](../../docs/core_catalog/bindings/number.lm2#L21521)
- [`number\real\ctz64`](../../docs/core_catalog/bindings/number.lm2#L20465)

<a id="purpose-rounding"></a>
## Rounding and precision

| Arguments | Meaning and use |
| --- | --- |
| `a`, `r` | Number normalized or rounded in place; `bf_can_round` only inspects `a`. |
| `prec`, `prec1`, `radix` | Precision: bits for binary libbf/LibTomFloat, decimal digits for `bfdec_*`. |
| `flags`, `rnd_mode` | Rounding mode and result-representation limits. |
| `k` | In `bf_can_round`, specifies the known approximation-error bound: `\|exact − a\| ≤ 2^(EXP(a)−k)`. |

- [`number\real\can_round`](../../docs/core_catalog/bindings/number.lm2#L19711)
- [`number\real\normalize_and_round`](../../docs/core_catalog/bindings/number.lm2#L19760)
- [`number\real\rint`](../../docs/core_catalog/bindings/number.lm2#L19680)
- [`number\real\round`](../../docs/core_catalog/bindings/number.lm2#L19777)
- [`number\real\bfdec_normalize_and_round`](../../docs/core_catalog/bindings/number.lm2#L19755)
- [`number\real\bfdec_rint`](../../docs/core_catalog/bindings/number.lm2#L19675)
- [`number\real\bfdec_round`](../../docs/core_catalog/bindings/number.lm2#L19772)
- [`number\real\mpf_normalize`](../../docs/core_catalog/bindings/number.lm2#L21966)
- [`number\real\mpf_normalize_to`](../../docs/core_catalog/bindings/number.lm2#L21815)

<a id="purpose-trigonometry"></a>
## Trigonometric functions

| Arguments | Meaning and use |
| --- | --- |
| `a`, `x`, `y` | Input number; direct trigonometric functions accept radians and inverse functions return radians. `atan2` takes coordinates in `y, x` order. |
| `r`, `b` | Destination: `r` in libbf, `b` in LibTomFloat. |
| `prec`, `flags` | libbf bit precision, rounding mode and representation limits. |

- [`number\real\acos`](../../docs/core_catalog/bindings/number.lm2#L19911)
- [`number\real\asin`](../../docs/core_catalog/bindings/number.lm2#L19916)
- [`number\real\atan`](../../docs/core_catalog/bindings/number.lm2#L19921)
- [`number\real\atan2`](../../docs/core_catalog/bindings/number.lm2#L20044)
- [`number\real\cos`](../../docs/core_catalog/bindings/number.lm2#L19941)
- [`number\real\sin`](../../docs/core_catalog/bindings/number.lm2#L19956)
- [`number\real\tan`](../../docs/core_catalog/bindings/number.lm2#L19966)
- [`number\real\mpf_acos`](../../docs/core_catalog/bindings/number.lm2#L21982)
- [`number\real\mpf_asin`](../../docs/core_catalog/bindings/number.lm2#L21987)
- [`number\real\mpf_atan`](../../docs/core_catalog/bindings/number.lm2#L21992)
- [`number\real\mpf_cos`](../../docs/core_catalog/bindings/number.lm2#L22002)
- [`number\real\mpf_sin`](../../docs/core_catalog/bindings/number.lm2#L22052)
- [`number\real\mpf_tan`](../../docs/core_catalog/bindings/number.lm2#L22067)

<a id="purpose-transcendental"></a>
## Powers, roots and special functions

| Arguments | Meaning and use |
| --- | --- |
| `a`, `x`, `y`, `b` | Input number or base and exponent. In unary LibTomFloat `mpf_exp`/`mpf_ln`/`mpf_sqrt`/`mpf_invsqrt`, `b` is the destination. |
| `r`, `c`, `rem1` | Result in libbf `r` or `mpf_pow` `c`; `bf_sqrtrem` separately writes the remainder to `rem1`. |
| `prec`, `flags` | Result precision: bits for `bf_*`, decimal digits for `bfdec_*`; `flags` selects rounding and representation limits. |
| `tabs`, `taba`, `n` | In `mp_sqrtrem`, `taba` holds 2n input limbs; `tabs` receives n root limbs and the low limbs of `taba` receive the remainder. |

- [`number\real\exp`](../../docs/core_catalog/bindings/number.lm2#L19946)
- [`number\real\log`](../../docs/core_catalog/bindings/number.lm2#L19951)
- [`number\real\pow`](../../docs/core_catalog/bindings/number.lm2#L20030)
- [`number\real\sqrt`](../../docs/core_catalog/bindings/number.lm2#L19961)
- [`number\real\sqrtrem`](../../docs/core_catalog/bindings/number.lm2#L20331)
- [`number\real\bfdec_pow_ui`](../../docs/core_catalog/bindings/number.lm2#L19881)
- [`number\real\bfdec_sqrt`](../../docs/core_catalog/bindings/number.lm2#L19931)
- [`number\real\mp_sqrtrem`](../../docs/core_catalog/bindings/number.lm2#L19412)
- [`number\real\mpf_exp`](../../docs/core_catalog/bindings/number.lm2#L22017)
- [`number\real\mpf_invsqrt`](../../docs/core_catalog/bindings/number.lm2#L22032)
- [`number\real\mpf_ln`](../../docs/core_catalog/bindings/number.lm2#L22037)
- [`number\real\mpf_pow`](../../docs/core_catalog/bindings/number.lm2#L22094)
- [`number\real\mpf_sqrt`](../../docs/core_catalog/bindings/number.lm2#L22062)

<a id="purpose-context"></a>
## Contexts, memory and diagnostics

| Arguments | Meaning and use |
| --- | --- |
| `s` | libbf context owning allocation settings and constant caches. |
| `a`, `r`, `src`, `dest` | Numbers to initialize, copy or release. |
| `radix`, `len`, `size`, `ptr` | In LibTomFloat, `radix` is mantissa precision in bits; `len`/`size` and `ptr` control storage. |
| `realloc_func`, `realloc_opaque` | Context reallocation function and its user data. |

- [`number\real\clear_cache`](../../docs/core_catalog/bindings/number.lm2#L20369)
- [`number\real\context_end`](../../docs/core_catalog/bindings/number.lm2#L20374)
- [`number\real\context_init`](../../docs/core_catalog/bindings/number.lm2#L19290)
- [`number\real\delete`](../../docs/core_catalog/bindings/number.lm2#L20251)
- [`number\real\free`](../../docs/core_catalog/bindings/number.lm2#L20400)
- [`number\real\init`](../../docs/core_catalog/bindings/number.lm2#L19261)
- [`number\real\malloc`](../../docs/core_catalog/bindings/number.lm2#L19524)
- [`number\real\memcpy`](../../docs/core_catalog/bindings/number.lm2#L20287)
- [`number\real\move`](../../docs/core_catalog/bindings/number.lm2#L20292)
- [`number\real\realloc`](../../docs/core_catalog/bindings/number.lm2#L19437)
- [`number\real\resize`](../../docs/core_catalog/bindings/number.lm2#L19697)
- [`number\real\bfdec_delete`](../../docs/core_catalog/bindings/number.lm2#L20236)
- [`number\real\bfdec_init`](../../docs/core_catalog/bindings/number.lm2#L19256)
- [`number\real\bfdec_memcpy`](../../docs/core_catalog/bindings/number.lm2#L20272)
- [`number\real\bfdec_move`](../../docs/core_catalog/bindings/number.lm2#L20277)
- [`number\real\bfdec_resize`](../../docs/core_catalog/bindings/number.lm2#L19692)
- [`number\real\mpf_clear`](../../docs/core_catalog/bindings/number.lm2#L21891)
- [`number\real\mpf_clear_multi`](../../docs/core_catalog/bindings/number.lm2#L21771)
- [`number\real\mpf_copy`](../../docs/core_catalog/bindings/number.lm2#L22110)
- [`number\real\mpf_exch`](../../docs/core_catalog/bindings/number.lm2#L22012)
- [`number\real\mpf_init`](../../docs/core_catalog/bindings/number.lm2#L21810)
- [`number\real\mpf_init_copy`](../../docs/core_catalog/bindings/number.lm2#L22022)
- [`number\real\mpf_init_multi`](../../docs/core_catalog/bindings/number.lm2#L21759)
- [`number\real\mpf_iterations`](../../docs/core_catalog/bindings/number.lm2#L21961)

[All operator groups](../operators.en.md)
