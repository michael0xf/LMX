# Fixed-point arithmetic

Fixed-point arithmetic — the libfixmath library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `number\fixed`.

In Q16.16, one unit is encoded as the integer `65536`: divide the encoding by `65536` to obtain its value. Use conversion operations for input and output and `fix16` arithmetic to retain that scale during calculations.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libfixmath | [Help](../../docs/core_catalog/bindings/numeric_extra_libfixmath.help.lmx) | [Adapters](../../docs/core_catalog/bindings/number.lm2#L16664) | Signed 16.16 fixed-point arithmetic. |

## Contents

- [Conversion and formatting](#purpose-conversion)
- [Comparison and number classification](#purpose-comparison)
- [Arithmetic](#purpose-arithmetic)
- [Bit operations and shifts](#purpose-bits)
- [Rounding and precision](#purpose-rounding)
- [Trigonometric functions](#purpose-trigonometry)
- [Powers, roots and special functions](#purpose-transcendental)
- [Contexts, memory and diagnostics](#purpose-context)

<a id="purpose-conversion"></a>
## Conversion and formatting

| Arguments | Meaning and use |
| --- | --- |
| `a`, `value` | Value to convert; Q16.16 stores the number multiplied by 65536. |
| `degrees`, `radians` | Angle in the indicated units, represented as Q16.16. |
| `buf`, `decimals` | Text buffer and number of fractional digits for formatting. |

- [`number\fixed\fix16_deg_to_rad`](../../docs/core_catalog/bindings/number.lm2#L17576)
- [`number\fixed\fix16_from_dbl`](../../docs/core_catalog/bindings/number.lm2#L17580)
- [`number\fixed\fix16_from_float`](../../docs/core_catalog/bindings/number.lm2#L17581)
- [`number\fixed\fix16_from_int`](../../docs/core_catalog/bindings/number.lm2#L17582)
- [`number\fixed\fix16_from_str`](../../docs/core_catalog/bindings/number.lm2#L17583) — Convert string to a fix16_t value Ignores spaces at beginning and end.
- [`number\fixed\fix16_rad_to_deg`](../../docs/core_catalog/bindings/number.lm2#L17593)
- [`number\fixed\fix16_to_dbl`](../../docs/core_catalog/bindings/number.lm2#L17605)
- [`number\fixed\fix16_to_float`](../../docs/core_catalog/bindings/number.lm2#L17606)
- [`number\fixed\fix16_to_int`](../../docs/core_catalog/bindings/number.lm2#L17607)
- [`number\fixed\fix16_to_str`](../../docs/core_catalog/bindings/number.lm2#L17608) — Convert fix16_t value to a string.

<a id="example-capi_1dd2bf772f44f74d"></a>
### Example: `number\fixed\fix16_to_float`

Convert the fixed-point encoding 98304 to the exactly representable float 1.5.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: number\fixed\libfixmath\prepared\fix16_to_float(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `arg_a` | `98304` — An admitted fix16_t with raw signed int32_t value 98304, representing 1.5. |

Conditions of this example:

- Resolve fix16_t to the pinned signed 32-bit typedef before constructing the prepared argument.

The example check expects: `1.5`.

[LMX example](../../docs/core_catalog/bindings/numeric_extra_libfixmath.help.lmx#L47) · [LMX test](../../docs/core_catalog/bindings/numeric_extra_libfixmath.help.lmx#L63)


<a id="purpose-comparison"></a>
## Comparison and number classification

**Arguments:** `x`, `y`, `lo`, `hi` — Q16.16 values to compare; `lo`/`hi` specify clamp bounds.

- [`number\fixed\fix16_clamp`](../../docs/core_catalog/bindings/number.lm2#L17574)
- [`number\fixed\fix16_max`](../../docs/core_catalog/bindings/number.lm2#L17589)
- [`number\fixed\fix16_min`](../../docs/core_catalog/bindings/number.lm2#L17590)

<a id="purpose-arithmetic"></a>
## Arithmetic

Ordinary and saturating variants handle overflow differently. Choose according to whether the application needs an overflow indication or a result clamped to the representable boundary.

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b`, `x`, `y`, `inArg0`, `inArg1` | `fix16_*` operands use Q16.16 and the result keeps that format. |
| `inFract` | `fix16_lerp8/16/32` weights use 8/16/32 fractional bits. In `fract32_*`, this is an unsigned 32-bit fraction. |
| `inVal` | In `fract32_smul/usmul`, an ordinary integer multiplied by the fraction; the result is also an integer. |
| `in` | In `fix_abs`, the signed representation whose unsigned magnitude is returned. |

- [`number\fixed\fix16_abs`](../../docs/core_catalog/bindings/number.lm2#L17567)
- [`number\fixed\fix16_add`](../../docs/core_catalog/bindings/number.lm2#L17569)
- [`number\fixed\fix16_div`](../../docs/core_catalog/bindings/number.lm2#L17577) — Divides the first given fix16_t by the second and returns the result.
- [`number\fixed\fix16_lerp16`](../../docs/core_catalog/bindings/number.lm2#L17584)
- [`number\fixed\fix16_lerp32`](../../docs/core_catalog/bindings/number.lm2#L17585)
- [`number\fixed\fix16_lerp8`](../../docs/core_catalog/bindings/number.lm2#L17586)
- [`number\fixed\fix16_mod`](../../docs/core_catalog/bindings/number.lm2#L17591) — Divides the first given fix16_t by the second and returns the result.
- [`number\fixed\fix16_mul`](../../docs/core_catalog/bindings/number.lm2#L17592) — Multiplies the two given fix16_t's and returns the result.
- [`number\fixed\fix16_sadd`](../../docs/core_catalog/bindings/number.lm2#L17594)
- [`number\fixed\fix16_sdiv`](../../docs/core_catalog/bindings/number.lm2#L17595) — Performs a saturated division (overflow-protected) of the first fix16_t by the second and returns the result.
- [`number\fixed\fix16_smul`](../../docs/core_catalog/bindings/number.lm2#L17599) — Performs a saturated multiplication (overflow-protected) of the two given fix16_t's and returns the result.
- [`number\fixed\fix16_sq`](../../docs/core_catalog/bindings/number.lm2#L17600)
- [`number\fixed\fix16_ssub`](../../docs/core_catalog/bindings/number.lm2#L17602)
- [`number\fixed\fix16_sub`](../../docs/core_catalog/bindings/number.lm2#L17603)
- [`number\fixed\fix_abs`](../../docs/core_catalog/bindings/number.lm2#L17609)
- [`number\fixed\fract32_invert`](../../docs/core_catalog/bindings/number.lm2#L17611) — Inverts the given fraction, swapping the numerator and the denominator.
- [`number\fixed\fract32_smul`](../../docs/core_catalog/bindings/number.lm2#L17612) — Performs saturated (overflow-protected) multiplication with the two given fractions and returns the result as a signed integer.
- [`number\fixed\fract32_usmul`](../../docs/core_catalog/bindings/number.lm2#L17613) — Performs unsigned saturated (overflow-protected) multiplication with the two given fractions and returns the result as an unsigned integer.

<a id="purpose-bits"></a>
## Bit operations and shifts

**Arguments:** `inVal` — Unsigned integer for `uint32_log2`; the result is the integer part of its base-2 logarithm.

- [`number\fixed\uint32_log2`](../../docs/core_catalog/bindings/number.lm2#L17614) — Performs an unsigned log-base2 on the specified unsigned integer and returns the result.

<a id="purpose-rounding"></a>
## Rounding and precision

**Arguments:** `x` — Q16.16 value; floor/ceil return an integer value still encoded as Q16.16.

- [`number\fixed\fix16_ceil`](../../docs/core_catalog/bindings/number.lm2#L17573)
- [`number\fixed\fix16_floor`](../../docs/core_catalog/bindings/number.lm2#L17579)

<a id="purpose-trigonometry"></a>
## Trigonometric functions

| Arguments | Meaning and use |
| --- | --- |
| `inAngle` | Angle in radians, represented as Q16.16. |
| `inValue`, `inX`, `inY` | Inverse-trigonometric input or atan2 coordinates; the result is radians in Q16.16. |

- [`number\fixed\fix16_acos`](../../docs/core_catalog/bindings/number.lm2#L17568)
- [`number\fixed\fix16_asin`](../../docs/core_catalog/bindings/number.lm2#L17570)
- [`number\fixed\fix16_atan`](../../docs/core_catalog/bindings/number.lm2#L17571)
- [`number\fixed\fix16_atan2`](../../docs/core_catalog/bindings/number.lm2#L17572)
- [`number\fixed\fix16_cos`](../../docs/core_catalog/bindings/number.lm2#L17575)
- [`number\fixed\fix16_sin`](../../docs/core_catalog/bindings/number.lm2#L17596)
- [`number\fixed\fix16_sin_parabola`](../../docs/core_catalog/bindings/number.lm2#L17597)
- [`number\fixed\fix16_tan`](../../docs/core_catalog/bindings/number.lm2#L17604)

<a id="purpose-transcendental"></a>
## Powers, roots and special functions

**Arguments:** `inValue`, `x` — Q16.16 input to exp/log/sqrt; result uses the same format.

- [`number\fixed\fix16_exp`](../../docs/core_catalog/bindings/number.lm2#L17578)
- [`number\fixed\fix16_log`](../../docs/core_catalog/bindings/number.lm2#L17587)
- [`number\fixed\fix16_log2`](../../docs/core_catalog/bindings/number.lm2#L17588)
- [`number\fixed\fix16_slog2`](../../docs/core_catalog/bindings/number.lm2#L17598)
- [`number\fixed\fix16_sqrt`](../../docs/core_catalog/bindings/number.lm2#L17601)

<a id="purpose-context"></a>
## Contexts, memory and diagnostics

**Arguments:** `inNumerator`, `inDenominator` — Unsigned numerator and denominator; `fract32_create` encodes their ratio as a 32-bit fraction.

- [`number\fixed\fract32_create`](../../docs/core_catalog/bindings/number.lm2#L17610) — Creates a fraction using unsigned integers.

[All operator groups](../operators.en.md)
