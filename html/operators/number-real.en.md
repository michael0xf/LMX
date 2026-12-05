# Real arithmetic

Real arithmetic — the libbf and LibTomFloat libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `number\real`.

Configurable-precision numbers require prepared storage and calculation parameters. Choose precision and rounding, create operands, perform operations and release them through their corresponding method family.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libbf | [Help](../../docs/core_catalog/bindings/numeric_extra_libbf.help.lmx) | [Adapters](../../docs/core_catalog/bindings/number.lm2#L21537) | Arbitrary-precision binary floating-point arithmetic. |
| LibTomFloat | [Help](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.help.lmx) | [Adapters](../../docs/core_catalog/bindings/number.lm2#L24414) | Multiprecision floating-point arithmetic backed by LibTomMath integer mantissas. |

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

- [`number\real\const_log2`](../../docs/core_catalog/bindings/number.lm2#L25405)
- [`number\real\const_pi`](../../docs/core_catalog/bindings/number.lm2#L25406)
- [`number\real\mpf_const_0`](../../docs/core_catalog/bindings/number.lm2#L25471)
- [`number\real\mpf_const_1pi`](../../docs/core_catalog/bindings/number.lm2#L25472)
- [`number\real\mpf_const_1r2`](../../docs/core_catalog/bindings/number.lm2#L25473)
- [`number\real\mpf_const_2pi`](../../docs/core_catalog/bindings/number.lm2#L25474)
- [`number\real\mpf_const_2rpi`](../../docs/core_catalog/bindings/number.lm2#L25475)
- [`number\real\mpf_const_d`](../../docs/core_catalog/bindings/number.lm2#L25476)
- [`number\real\mpf_const_e`](../../docs/core_catalog/bindings/number.lm2#L25477)
- [`number\real\mpf_const_l10e`](../../docs/core_catalog/bindings/number.lm2#L25478)
- [`number\real\mpf_const_l2e`](../../docs/core_catalog/bindings/number.lm2#L25479)
- [`number\real\mpf_const_le2`](../../docs/core_catalog/bindings/number.lm2#L25480)
- [`number\real\mpf_const_ln_d`](../../docs/core_catalog/bindings/number.lm2#L25481)
- [`number\real\mpf_const_pi`](../../docs/core_catalog/bindings/number.lm2#L25482)
- [`number\real\mpf_const_pi2`](../../docs/core_catalog/bindings/number.lm2#L25483)
- [`number\real\mpf_const_pi4`](../../docs/core_catalog/bindings/number.lm2#L25484)
- [`number\real\mpf_const_r2`](../../docs/core_catalog/bindings/number.lm2#L25485)
- [`number\real\mpf_const_sqrt_d`](../../docs/core_catalog/bindings/number.lm2#L25486)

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

- [`number\real\atof`](../../docs/core_catalog/bindings/number.lm2#L25352)
- [`number\real\atof2`](../../docs/core_catalog/bindings/number.lm2#L25353)
- [`number\real\ftoa`](../../docs/core_catalog/bindings/number.lm2#L25429)
- [`number\real\get_exp_bits`](../../docs/core_catalog/bindings/number.lm2#L25430)
- [`number\real\get_exp_min`](../../docs/core_catalog/bindings/number.lm2#L25431)
- [`number\real\get_fft_size`](../../docs/core_catalog/bindings/number.lm2#L25432)
- [`number\real\get_float64`](../../docs/core_catalog/bindings/number.lm2#L25433)
- [`number\real\get_int32`](../../docs/core_catalog/bindings/number.lm2#L25434)
- [`number\real\get_int64`](../../docs/core_catalog/bindings/number.lm2#L25435)
- [`number\real\get_uint64`](../../docs/core_catalog/bindings/number.lm2#L25438)
- [`number\real\print_str`](../../docs/core_catalog/bindings/number.lm2#L25525)
- [`number\real\set`](../../docs/core_catalog/bindings/number.lm2#L25536)
- [`number\real\set_exp_bits`](../../docs/core_catalog/bindings/number.lm2#L25537)
- [`number\real\set_float64`](../../docs/core_catalog/bindings/number.lm2#L25538)
- [`number\real\set_inf`](../../docs/core_catalog/bindings/number.lm2#L25539)
- [`number\real\set_nan`](../../docs/core_catalog/bindings/number.lm2#L25540)
- [`number\real\set_si`](../../docs/core_catalog/bindings/number.lm2#L25541)
- [`number\real\set_ui`](../../docs/core_catalog/bindings/number.lm2#L25542)
- [`number\real\set_zero`](../../docs/core_catalog/bindings/number.lm2#L25543)
- [`number\real\dbuf_error`](../../docs/core_catalog/bindings/number.lm2#L25412)
- [`number\real\dbuf_free`](../../docs/core_catalog/bindings/number.lm2#L25413)
- [`number\real\dbuf_init`](../../docs/core_catalog/bindings/number.lm2#L25414)
- [`number\real\dbuf_init2`](../../docs/core_catalog/bindings/number.lm2#L25415)
- [`number\real\dbuf_printf`](../../docs/core_catalog/bindings/number.lm2#L25416)
- [`number\real\dbuf_put`](../../docs/core_catalog/bindings/number.lm2#L25417)
- [`number\real\dbuf_put_u16`](../../docs/core_catalog/bindings/number.lm2#L25418)
- [`number\real\dbuf_put_u32`](../../docs/core_catalog/bindings/number.lm2#L25419)
- [`number\real\dbuf_putc`](../../docs/core_catalog/bindings/number.lm2#L25420)
- [`number\real\dbuf_putstr`](../../docs/core_catalog/bindings/number.lm2#L25421)
- [`number\real\dbuf_realloc`](../../docs/core_catalog/bindings/number.lm2#L25422)
- [`number\real\dbuf_write`](../../docs/core_catalog/bindings/number.lm2#L25423)
- [`number\real\get_u16`](../../docs/core_catalog/bindings/number.lm2#L25436)
- [`number\real\get_u32`](../../docs/core_catalog/bindings/number.lm2#L25437)
- [`number\real\mp_print_str`](../../docs/core_catalog/bindings/number.lm2#L25458)
- [`number\real\mpf_from_string`](../../docs/core_catalog/bindings/number.lm2#L25494)
- [`number\real\mpf_to_string`](../../docs/core_catalog/bindings/number.lm2#L25515)
- [`number\real\pstrcat`](../../docs/core_catalog/bindings/number.lm2#L25526)
- [`number\real\pstrcpy`](../../docs/core_catalog/bindings/number.lm2#L25527)
- [`number\real\put_u16`](../../docs/core_catalog/bindings/number.lm2#L25528)
- [`number\real\put_u32`](../../docs/core_catalog/bindings/number.lm2#L25529)
- [`number\real\strstart`](../../docs/core_catalog/bindings/number.lm2#L25547)
- [`number\real\unicode_from_utf8`](../../docs/core_catalog/bindings/number.lm2#L25550)
- [`number\real\unicode_to_utf8`](../../docs/core_catalog/bindings/number.lm2#L25551)


<a id="family-decimal"></a>
### Decimal values

| Arguments | Meaning and use |
| --- | --- |
| `r`, `a` | `r` is the destination and `a` the source; `set_si`/`set_ui` take a machine integer as source. |
| `str`, `pnext` | Numeric text and parse-end output; in `print_str`, `str` is a label. |
| `pres`, `plen` | `pres` receives the integer result of `get_int32`; `plen` receives the returned `ftoa` string length. |
| `prec`, `flags` | Decimal computation precision is in decimal digits; `bfdec_to_f` produces a binary result and takes bit precision. Formatting flags select the format and `prec` specifies significant or fractional digits. |
| `is_neg` | Sign of the zero or infinity being set. |

- [`number\real\bfdec_atof`](../../docs/core_catalog/bindings/number.lm2#L25356)
- [`number\real\bfdec_from_f`](../../docs/core_catalog/bindings/number.lm2#L25366)
- [`number\real\bfdec_ftoa`](../../docs/core_catalog/bindings/number.lm2#L25367)
- [`number\real\bfdec_get_int32`](../../docs/core_catalog/bindings/number.lm2#L25368)
- [`number\real\bfdec_print_str`](../../docs/core_catalog/bindings/number.lm2#L25380)
- [`number\real\bfdec_set`](../../docs/core_catalog/bindings/number.lm2#L25385)
- [`number\real\bfdec_set_inf`](../../docs/core_catalog/bindings/number.lm2#L25386)
- [`number\real\bfdec_set_nan`](../../docs/core_catalog/bindings/number.lm2#L25387)
- [`number\real\bfdec_set_si`](../../docs/core_catalog/bindings/number.lm2#L25388)
- [`number\real\bfdec_set_ui`](../../docs/core_catalog/bindings/number.lm2#L25389)
- [`number\real\bfdec_set_zero`](../../docs/core_catalog/bindings/number.lm2#L25390)
- [`number\real\bfdec_to_f`](../../docs/core_catalog/bindings/number.lm2#L25393)


<a id="purpose-comparison"></a>
## Comparison and number classification

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b` | Numbers to compare or test. |
| `val`, `min_val`, `max_val`, `res` | Small value, interval bounds and separate result location in applicable forms. |

- [`number\real\cmp`](../../docs/core_catalog/bindings/number.lm2#L25399)
- [`number\real\cmp_eq`](../../docs/core_catalog/bindings/number.lm2#L25400)
- [`number\real\cmp_full`](../../docs/core_catalog/bindings/number.lm2#L25401)
- [`number\real\cmp_le`](../../docs/core_catalog/bindings/number.lm2#L25402)
- [`number\real\cmp_lt`](../../docs/core_catalog/bindings/number.lm2#L25403)
- [`number\real\cmpu`](../../docs/core_catalog/bindings/number.lm2#L25404)
- [`number\real\is_finite`](../../docs/core_catalog/bindings/number.lm2#L25440)
- [`number\real\is_nan`](../../docs/core_catalog/bindings/number.lm2#L25441)
- [`number\real\is_zero`](../../docs/core_catalog/bindings/number.lm2#L25442)
- [`number\real\isqrt`](../../docs/core_catalog/bindings/number.lm2#L25443)
- [`number\real\max`](../../docs/core_catalog/bindings/number.lm2#L25449)
- [`number\real\min`](../../docs/core_catalog/bindings/number.lm2#L25452)
- [`number\real\bfdec_cmp`](../../docs/core_catalog/bindings/number.lm2#L25357)
- [`number\real\bfdec_cmp_eq`](../../docs/core_catalog/bindings/number.lm2#L25358)
- [`number\real\bfdec_cmp_full`](../../docs/core_catalog/bindings/number.lm2#L25359)
- [`number\real\bfdec_cmp_le`](../../docs/core_catalog/bindings/number.lm2#L25360)
- [`number\real\bfdec_cmp_lt`](../../docs/core_catalog/bindings/number.lm2#L25361)
- [`number\real\bfdec_cmpu`](../../docs/core_catalog/bindings/number.lm2#L25362)
- [`number\real\bfdec_is_finite`](../../docs/core_catalog/bindings/number.lm2#L25370)
- [`number\real\bfdec_is_nan`](../../docs/core_catalog/bindings/number.lm2#L25371)
- [`number\real\bfdec_is_zero`](../../docs/core_catalog/bindings/number.lm2#L25372)
- [`number\real\clamp_int`](../../docs/core_catalog/bindings/number.lm2#L25395)
- [`number\real\max_int`](../../docs/core_catalog/bindings/number.lm2#L25450)
- [`number\real\min_int`](../../docs/core_catalog/bindings/number.lm2#L25453)
- [`number\real\mpf_cmp`](../../docs/core_catalog/bindings/number.lm2#L25469)
- [`number\real\mpf_cmp_d`](../../docs/core_catalog/bindings/number.lm2#L25470)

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

- [`number\real\add`](../../docs/core_catalog/bindings/number.lm2#L25347)
- [`number\real\add_si`](../../docs/core_catalog/bindings/number.lm2#L25348)
- [`number\real\div`](../../docs/core_catalog/bindings/number.lm2#L25425)
- [`number\real\divrem`](../../docs/core_catalog/bindings/number.lm2#L25426)
- [`number\real\mul`](../../docs/core_catalog/bindings/number.lm2#L25516)
- [`number\real\mul_2exp`](../../docs/core_catalog/bindings/number.lm2#L25517)
- [`number\real\mul_log2_radix`](../../docs/core_catalog/bindings/number.lm2#L25518)
- [`number\real\mul_pow_radix`](../../docs/core_catalog/bindings/number.lm2#L25519)
- [`number\real\mul_si`](../../docs/core_catalog/bindings/number.lm2#L25520)
- [`number\real\mul_ui`](../../docs/core_catalog/bindings/number.lm2#L25521)
- [`number\real\neg`](../../docs/core_catalog/bindings/number.lm2#L25522)
- [`number\real\rem`](../../docs/core_catalog/bindings/number.lm2#L25531)
- [`number\real\remquo`](../../docs/core_catalog/bindings/number.lm2#L25532)
- [`number\real\sub`](../../docs/core_catalog/bindings/number.lm2#L25548)
- [`number\real\mp_add`](../../docs/core_catalog/bindings/number.lm2#L25455)
- [`number\real\mp_add_ui`](../../docs/core_catalog/bindings/number.lm2#L25456)
- [`number\real\mp_mul`](../../docs/core_catalog/bindings/number.lm2#L25457)
- [`number\real\mp_recip`](../../docs/core_catalog/bindings/number.lm2#L25459)
- [`number\real\mpf_abs`](../../docs/core_catalog/bindings/number.lm2#L25461)
- [`number\real\mpf_add`](../../docs/core_catalog/bindings/number.lm2#L25463)
- [`number\real\mpf_add_d`](../../docs/core_catalog/bindings/number.lm2#L25464)
- [`number\real\mpf_div`](../../docs/core_catalog/bindings/number.lm2#L25489)
- [`number\real\mpf_div_2`](../../docs/core_catalog/bindings/number.lm2#L25490)
- [`number\real\mpf_div_d`](../../docs/core_catalog/bindings/number.lm2#L25491)
- [`number\real\mpf_inv`](../../docs/core_catalog/bindings/number.lm2#L25498)
- [`number\real\mpf_mul`](../../docs/core_catalog/bindings/number.lm2#L25502)
- [`number\real\mpf_mul_2`](../../docs/core_catalog/bindings/number.lm2#L25503)
- [`number\real\mpf_mul_d`](../../docs/core_catalog/bindings/number.lm2#L25504)
- [`number\real\mpf_neg`](../../docs/core_catalog/bindings/number.lm2#L25505)
- [`number\real\mpf_sqr`](../../docs/core_catalog/bindings/number.lm2#L25510)
- [`number\real\mpf_sub`](../../docs/core_catalog/bindings/number.lm2#L25512)
- [`number\real\mpf_sub_d`](../../docs/core_catalog/bindings/number.lm2#L25513)


<a id="family-decimal-2"></a>
### Decimal values

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b`, `b1` | Input decimal numbers; `b1` is a machine integer for mixed operations. |
| `r`, `q` | Destination; `divrem` writes quotient to `q` and remainder to `r`. `bfdec_neg` changes the sign of `r` in place. |
| `prec` | Result precision in decimal digits. |
| `flags`, `rnd_mode` | Rounding mode and result-representation limits. |

- [`number\real\bfdec_add`](../../docs/core_catalog/bindings/number.lm2#L25354)
- [`number\real\bfdec_add_si`](../../docs/core_catalog/bindings/number.lm2#L25355)
- [`number\real\bfdec_div`](../../docs/core_catalog/bindings/number.lm2#L25364)
- [`number\real\bfdec_divrem`](../../docs/core_catalog/bindings/number.lm2#L25365)
- [`number\real\bfdec_mul`](../../docs/core_catalog/bindings/number.lm2#L25375)
- [`number\real\bfdec_mul_si`](../../docs/core_catalog/bindings/number.lm2#L25376)
- [`number\real\bfdec_neg`](../../docs/core_catalog/bindings/number.lm2#L25377)
- [`number\real\bfdec_rem`](../../docs/core_catalog/bindings/number.lm2#L25381)
- [`number\real\bfdec_sub`](../../docs/core_catalog/bindings/number.lm2#L25392)


<a id="purpose-bits"></a>
## Bit operations and shifts

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b` | Input integer values. `clz32`/`clz64` and `ctz32`/`ctz64` take a machine word `a`. |
| `r` | Destination for the bitwise operation on `a` and `b`. |

- [`number\real\logic_or`](../../docs/core_catalog/bindings/number.lm2#L25446)
- [`number\real\logic_and`](../../docs/core_catalog/bindings/number.lm2#L25445)
- [`number\real\logic_xor`](../../docs/core_catalog/bindings/number.lm2#L25447)
- [`number\real\clz32`](../../docs/core_catalog/bindings/number.lm2#L25397)
- [`number\real\clz64`](../../docs/core_catalog/bindings/number.lm2#L25398)
- [`number\real\ctz32`](../../docs/core_catalog/bindings/number.lm2#L25410)
- [`number\real\ctz64`](../../docs/core_catalog/bindings/number.lm2#L25411)

<a id="purpose-rounding"></a>
## Rounding and precision

| Arguments | Meaning and use |
| --- | --- |
| `a`, `r` | Number normalized or rounded in place; `bf_can_round` only inspects `a`. |
| `prec`, `prec1`, `radix` | Precision: bits for binary libbf/LibTomFloat, decimal digits for `bfdec_*`. |
| `flags`, `rnd_mode` | Rounding mode and result-representation limits. |
| `k` | In `bf_can_round`, specifies the known approximation-error bound: `\|exact − a\| ≤ 2^(EXP(a)−k)`. |

- [`number\real\can_round`](../../docs/core_catalog/bindings/number.lm2#L25394)
- [`number\real\normalize_and_round`](../../docs/core_catalog/bindings/number.lm2#L25523)
- [`number\real\rint`](../../docs/core_catalog/bindings/number.lm2#L25534)
- [`number\real\round`](../../docs/core_catalog/bindings/number.lm2#L25535)
- [`number\real\bfdec_normalize_and_round`](../../docs/core_catalog/bindings/number.lm2#L25378)
- [`number\real\bfdec_rint`](../../docs/core_catalog/bindings/number.lm2#L25383)
- [`number\real\bfdec_round`](../../docs/core_catalog/bindings/number.lm2#L25384)
- [`number\real\mpf_normalize`](../../docs/core_catalog/bindings/number.lm2#L25506)
- [`number\real\mpf_normalize_to`](../../docs/core_catalog/bindings/number.lm2#L25507)

<a id="purpose-trigonometry"></a>
## Trigonometric functions

| Arguments | Meaning and use |
| --- | --- |
| `a`, `x`, `y` | Input number; direct trigonometric functions accept radians and inverse functions return radians. `atan2` takes coordinates in `y, x` order. |
| `r`, `b` | Destination: `r` in libbf, `b` in LibTomFloat. |
| `prec`, `flags` | libbf bit precision, rounding mode and representation limits. |

- [`number\real\acos`](../../docs/core_catalog/bindings/number.lm2#L25346)
- [`number\real\asin`](../../docs/core_catalog/bindings/number.lm2#L25349)
- [`number\real\atan`](../../docs/core_catalog/bindings/number.lm2#L25350)
- [`number\real\atan2`](../../docs/core_catalog/bindings/number.lm2#L25351)
- [`number\real\cos`](../../docs/core_catalog/bindings/number.lm2#L25409)
- [`number\real\sin`](../../docs/core_catalog/bindings/number.lm2#L25544)
- [`number\real\tan`](../../docs/core_catalog/bindings/number.lm2#L25549)
- [`number\real\mpf_acos`](../../docs/core_catalog/bindings/number.lm2#L25462)
- [`number\real\mpf_asin`](../../docs/core_catalog/bindings/number.lm2#L25465)
- [`number\real\mpf_atan`](../../docs/core_catalog/bindings/number.lm2#L25466)
- [`number\real\mpf_cos`](../../docs/core_catalog/bindings/number.lm2#L25488)
- [`number\real\mpf_sin`](../../docs/core_catalog/bindings/number.lm2#L25509)
- [`number\real\mpf_tan`](../../docs/core_catalog/bindings/number.lm2#L25514)

<a id="purpose-transcendental"></a>
## Powers, roots and special functions

| Arguments | Meaning and use |
| --- | --- |
| `a`, `x`, `y`, `b` | Input number or base and exponent. In unary LibTomFloat `mpf_exp`/`mpf_ln`/`mpf_sqrt`/`mpf_invsqrt`, `b` is the destination. |
| `r`, `c`, `rem1` | Result in libbf `r` or `mpf_pow` `c`; `bf_sqrtrem` separately writes the remainder to `rem1`. |
| `prec`, `flags` | Result precision: bits for `bf_*`, decimal digits for `bfdec_*`; `flags` selects rounding and representation limits. |
| `tabs`, `taba`, `n` | In `mp_sqrtrem`, `taba` holds 2n input limbs; `tabs` receives n root limbs and the low limbs of `taba` receive the remainder. |

- [`number\real\exp`](../../docs/core_catalog/bindings/number.lm2#L25427)
- [`number\real\log`](../../docs/core_catalog/bindings/number.lm2#L25444)
- [`number\real\pow`](../../docs/core_catalog/bindings/number.lm2#L25524)
- [`number\real\sqrt`](../../docs/core_catalog/bindings/number.lm2#L25545)
- [`number\real\sqrtrem`](../../docs/core_catalog/bindings/number.lm2#L25546)
- [`number\real\bfdec_pow_ui`](../../docs/core_catalog/bindings/number.lm2#L25379)
- [`number\real\bfdec_sqrt`](../../docs/core_catalog/bindings/number.lm2#L25391)
- [`number\real\mp_sqrtrem`](../../docs/core_catalog/bindings/number.lm2#L25460)
- [`number\real\mpf_exp`](../../docs/core_catalog/bindings/number.lm2#L25493)
- [`number\real\mpf_invsqrt`](../../docs/core_catalog/bindings/number.lm2#L25499)
- [`number\real\mpf_ln`](../../docs/core_catalog/bindings/number.lm2#L25501)
- [`number\real\mpf_pow`](../../docs/core_catalog/bindings/number.lm2#L25508)
- [`number\real\mpf_sqrt`](../../docs/core_catalog/bindings/number.lm2#L25511)

<a id="purpose-context"></a>
## Contexts, memory and diagnostics

| Arguments | Meaning and use |
| --- | --- |
| `s` | libbf context owning allocation settings and constant caches. |
| `a`, `r`, `src`, `dest` | Numbers to initialize, copy or release. |
| `radix`, `len`, `size`, `ptr` | In LibTomFloat, `radix` is mantissa precision in bits; `len`/`size` and `ptr` control storage. |
| `realloc_func`, `realloc_opaque` | Context reallocation function and its user data. |

- [`number\real\clear_cache`](../../docs/core_catalog/bindings/number.lm2#L25396)
- [`number\real\context_end`](../../docs/core_catalog/bindings/number.lm2#L25407)
- [`number\real\context_init`](../../docs/core_catalog/bindings/number.lm2#L25408)
- [`number\real\delete`](../../docs/core_catalog/bindings/number.lm2#L25424)
- [`number\real\free`](../../docs/core_catalog/bindings/number.lm2#L25428)
- [`number\real\init`](../../docs/core_catalog/bindings/number.lm2#L25439)
- [`number\real\malloc`](../../docs/core_catalog/bindings/number.lm2#L25448)
- [`number\real\memcpy`](../../docs/core_catalog/bindings/number.lm2#L25451)
- [`number\real\move`](../../docs/core_catalog/bindings/number.lm2#L25454)
- [`number\real\realloc`](../../docs/core_catalog/bindings/number.lm2#L25530)
- [`number\real\resize`](../../docs/core_catalog/bindings/number.lm2#L25533)
- [`number\real\bfdec_delete`](../../docs/core_catalog/bindings/number.lm2#L25363)
- [`number\real\bfdec_init`](../../docs/core_catalog/bindings/number.lm2#L25369)
- [`number\real\bfdec_memcpy`](../../docs/core_catalog/bindings/number.lm2#L25373)
- [`number\real\bfdec_move`](../../docs/core_catalog/bindings/number.lm2#L25374)
- [`number\real\bfdec_resize`](../../docs/core_catalog/bindings/number.lm2#L25382)
- [`number\real\mpf_clear`](../../docs/core_catalog/bindings/number.lm2#L25467)
- [`number\real\mpf_clear_multi`](../../docs/core_catalog/bindings/number.lm2#L25468)
- [`number\real\mpf_copy`](../../docs/core_catalog/bindings/number.lm2#L25487)
- [`number\real\mpf_exch`](../../docs/core_catalog/bindings/number.lm2#L25492)
- [`number\real\mpf_init`](../../docs/core_catalog/bindings/number.lm2#L25495)
- [`number\real\mpf_init_copy`](../../docs/core_catalog/bindings/number.lm2#L25496)
- [`number\real\mpf_init_multi`](../../docs/core_catalog/bindings/number.lm2#L25497)
- [`number\real\mpf_iterations`](../../docs/core_catalog/bindings/number.lm2#L25500)

[All operator groups](../operators.en.md)
