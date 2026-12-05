# Fixed-point arithmetic

Fixed-point arithmetic — the libfixmath library.

[All operator groups](../operators.en.md)

Group: `number\fixed`.

In Q16.16, one unit is encoded as the integer `65536`: divide the encoding by `65536` to obtain its value. Use conversion operations for input and output and `fix16` arithmetic to retain that scale during calculations.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libfixmath | [Help](../../docs/core_catalog/bindings/numeric_extra_libfixmath.help.lmx) | [Adapters](../../docs/core_catalog/bindings/numeric_extra_libfixmath.lm3) | Signed 16.16 fixed-point arithmetic. |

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

- `number\fixed\fix16_deg_to_rad`
- `number\fixed\fix16_from_dbl`
- `number\fixed\fix16_from_float`
- `number\fixed\fix16_from_int`
- `number\fixed\fix16_from_str` — Convert string to a fix16_t value Ignores spaces at beginning and end.
- `number\fixed\fix16_rad_to_deg`
- `number\fixed\fix16_to_dbl`
- `number\fixed\fix16_to_float`
- `number\fixed\fix16_to_int`
- `number\fixed\fix16_to_str` — Convert fix16_t value to a string.

<a id="example-capi_1dd2bf772f44f74d"></a>
### Example: `number\fixed\fix16_to_float`

Convert the fixed-point encoding 98304 to the exactly representable float 1.5.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_numeric_extra_libfixmath\capi_1dd2bf772f44f74d(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `arg_a` | `98304` — An admitted fix16_t with raw signed int32_t value 98304, representing 1.5. |

Conditions of this example:

- Resolve fix16_t to the pinned signed 32-bit typedef before constructing the prepared argument.

The example check expects: `1.5`.

[LMX example](../../docs/core_catalog/bindings/numeric_extra_libfixmath.help.lmx#L45) · [LMX test](../../docs/core_catalog/bindings/numeric_extra_libfixmath.help.lmx#L62)


<a id="purpose-comparison"></a>
## Comparison and number classification

- `number\fixed\fix16_clamp`
- `number\fixed\fix16_max`
- `number\fixed\fix16_min`

<a id="purpose-arithmetic"></a>
## Arithmetic

Ordinary and saturating variants handle overflow differently. Choose according to whether the application needs an overflow indication or a result clamped to the representable boundary.

- `number\fixed\fix16_abs`
- `number\fixed\fix16_add`
- `number\fixed\fix16_div` — Divides the first given fix16_t by the second and returns the result.
- `number\fixed\fix16_lerp16`
- `number\fixed\fix16_lerp32`
- `number\fixed\fix16_lerp8`
- `number\fixed\fix16_mod` — Divides the first given fix16_t by the second and returns the result.
- `number\fixed\fix16_mul` — Multiplies the two given fix16_t's and returns the result.
- `number\fixed\fix16_sadd`
- `number\fixed\fix16_sdiv` — Performs a saturated division (overflow-protected) of the first fix16_t by the second and returns the result.
- `number\fixed\fix16_smul` — Performs a saturated multiplication (overflow-protected) of the two given fix16_t's and returns the result.
- `number\fixed\fix16_sq`
- `number\fixed\fix16_ssub`
- `number\fixed\fix16_sub`
- `number\fixed\fix_abs`
- `number\fixed\fract32_invert` — Inverts the given fraction, swapping the numerator and the denominator.
- `number\fixed\fract32_smul` — Performs saturated (overflow-protected) multiplication with the two given fractions and returns the result as a signed integer.
- `number\fixed\fract32_usmul` — Performs unsigned saturated (overflow-protected) multiplication with the two given fractions and returns the result as an unsigned integer.

<a id="purpose-bits"></a>
## Bit operations and shifts

- `number\fixed\uint32_log2` — Performs an unsigned log-base2 on the specified unsigned integer and returns the result.

<a id="purpose-rounding"></a>
## Rounding and precision

- `number\fixed\fix16_ceil`
- `number\fixed\fix16_floor`

<a id="purpose-trigonometry"></a>
## Trigonometric functions

- `number\fixed\fix16_acos`
- `number\fixed\fix16_asin`
- `number\fixed\fix16_atan`
- `number\fixed\fix16_atan2`
- `number\fixed\fix16_cos`
- `number\fixed\fix16_sin`
- `number\fixed\fix16_sin_parabola`
- `number\fixed\fix16_tan`

<a id="purpose-transcendental"></a>
## Powers, roots and special functions

- `number\fixed\fix16_exp`
- `number\fixed\fix16_log`
- `number\fixed\fix16_log2`
- `number\fixed\fix16_slog2`
- `number\fixed\fix16_sqrt`

<a id="purpose-context"></a>
## Contexts, memory and diagnostics

- `number\fixed\fract32_create` — Creates a fraction using unsigned integers.

[All operator groups](../operators.en.md)
