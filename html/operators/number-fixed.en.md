# Fixed-point arithmetic

Fixed-point arithmetic — the libfixmath library.

[All operator groups](../operators.en.md)

Group: `number\fixed`.

| Library | Help | Adapters | Catalog |
| --- | --- | --- | --- |
| libfixmath | [Help](../../docs/core_catalog/bindings/numeric_extra_libfixmath.help.lmx) | [Adapters](../../docs/core_catalog/bindings/numeric_extra_libfixmath.lm3) | [Catalog](../../docs/core_catalog/catalog/numeric_extra_libfixmath.lmx) |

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

- [`number\fixed\fix16_deg_to_rad`](../../docs/core_catalog/catalog/numeric_extra_libfixmath.lmx#L59)
- [`number\fixed\fix16_from_dbl`](../../docs/core_catalog/catalog/numeric_extra_libfixmath.lmx#L63)
- [`number\fixed\fix16_from_float`](../../docs/core_catalog/catalog/numeric_extra_libfixmath.lmx#L64)
- [`number\fixed\fix16_from_int`](../../docs/core_catalog/catalog/numeric_extra_libfixmath.lmx#L65)
- [`number\fixed\fix16_from_str`](../../docs/core_catalog/catalog/numeric_extra_libfixmath.lmx#L66) — Convert string to a fix16_t value Ignores spaces at beginning and end.
- [`number\fixed\fix16_rad_to_deg`](../../docs/core_catalog/catalog/numeric_extra_libfixmath.lmx#L76)
- [`number\fixed\fix16_to_dbl`](../../docs/core_catalog/catalog/numeric_extra_libfixmath.lmx#L88)
- [`number\fixed\fix16_to_float`](../../docs/core_catalog/catalog/numeric_extra_libfixmath.lmx#L89)
- [`number\fixed\fix16_to_int`](../../docs/core_catalog/catalog/numeric_extra_libfixmath.lmx#L90)
- [`number\fixed\fix16_to_str`](../../docs/core_catalog/catalog/numeric_extra_libfixmath.lmx#L91) — Convert fix16_t value to a string.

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

[Example and result check](../../docs/core_catalog/bindings/numeric_extra_libfixmath.help.lmx)

<a id="purpose-comparison"></a>
## Comparison and number classification

- [`number\fixed\fix16_clamp`](../../docs/core_catalog/catalog/numeric_extra_libfixmath.lmx#L57)
- [`number\fixed\fix16_max`](../../docs/core_catalog/catalog/numeric_extra_libfixmath.lmx#L72)
- [`number\fixed\fix16_min`](../../docs/core_catalog/catalog/numeric_extra_libfixmath.lmx#L73)

<a id="purpose-arithmetic"></a>
## Arithmetic

- [`number\fixed\fix16_abs`](../../docs/core_catalog/catalog/numeric_extra_libfixmath.lmx#L50)
- [`number\fixed\fix16_add`](../../docs/core_catalog/catalog/numeric_extra_libfixmath.lmx#L52)
- [`number\fixed\fix16_div`](../../docs/core_catalog/catalog/numeric_extra_libfixmath.lmx#L60) — Divides the first given fix16_t by the second and returns the result.
- [`number\fixed\fix16_lerp16`](../../docs/core_catalog/catalog/numeric_extra_libfixmath.lmx#L67)
- [`number\fixed\fix16_lerp32`](../../docs/core_catalog/catalog/numeric_extra_libfixmath.lmx#L68)
- [`number\fixed\fix16_lerp8`](../../docs/core_catalog/catalog/numeric_extra_libfixmath.lmx#L69)
- [`number\fixed\fix16_mod`](../../docs/core_catalog/catalog/numeric_extra_libfixmath.lmx#L74) — Divides the first given fix16_t by the second and returns the result.
- [`number\fixed\fix16_mul`](../../docs/core_catalog/catalog/numeric_extra_libfixmath.lmx#L75) — Multiplies the two given fix16_t's and returns the result.
- [`number\fixed\fix16_sadd`](../../docs/core_catalog/catalog/numeric_extra_libfixmath.lmx#L77)
- [`number\fixed\fix16_sdiv`](../../docs/core_catalog/catalog/numeric_extra_libfixmath.lmx#L78) — Performs a saturated division (overflow-protected) of the first fix16_t by the second and returns the result.
- [`number\fixed\fix16_smul`](../../docs/core_catalog/catalog/numeric_extra_libfixmath.lmx#L82) — Performs a saturated multiplication (overflow-protected) of the two given fix16_t's and returns the result.
- [`number\fixed\fix16_sq`](../../docs/core_catalog/catalog/numeric_extra_libfixmath.lmx#L83)
- [`number\fixed\fix16_ssub`](../../docs/core_catalog/catalog/numeric_extra_libfixmath.lmx#L85)
- [`number\fixed\fix16_sub`](../../docs/core_catalog/catalog/numeric_extra_libfixmath.lmx#L86)
- [`number\fixed\fix_abs`](../../docs/core_catalog/catalog/numeric_extra_libfixmath.lmx#L92)
- [`number\fixed\fract32_invert`](../../docs/core_catalog/catalog/numeric_extra_libfixmath.lmx#L94) — Inverts the given fraction, swapping the numerator and the denominator.
- [`number\fixed\fract32_smul`](../../docs/core_catalog/catalog/numeric_extra_libfixmath.lmx#L95) — Performs saturated (overflow-protected) multiplication with the two given fractions and returns the result as a signed integer.
- [`number\fixed\fract32_usmul`](../../docs/core_catalog/catalog/numeric_extra_libfixmath.lmx#L96) — Performs unsigned saturated (overflow-protected) multiplication with the two given fractions and returns the result as an unsigned integer.

<a id="purpose-bits"></a>
## Bit operations and shifts

- [`number\fixed\uint32_log2`](../../docs/core_catalog/catalog/numeric_extra_libfixmath.lmx#L97) — Performs an unsigned log-base2 on the specified unsigned integer and returns the result.

<a id="purpose-rounding"></a>
## Rounding and precision

- [`number\fixed\fix16_ceil`](../../docs/core_catalog/catalog/numeric_extra_libfixmath.lmx#L56)
- [`number\fixed\fix16_floor`](../../docs/core_catalog/catalog/numeric_extra_libfixmath.lmx#L62)

<a id="purpose-trigonometry"></a>
## Trigonometric functions

- [`number\fixed\fix16_acos`](../../docs/core_catalog/catalog/numeric_extra_libfixmath.lmx#L51)
- [`number\fixed\fix16_asin`](../../docs/core_catalog/catalog/numeric_extra_libfixmath.lmx#L53)
- [`number\fixed\fix16_atan`](../../docs/core_catalog/catalog/numeric_extra_libfixmath.lmx#L54)
- [`number\fixed\fix16_atan2`](../../docs/core_catalog/catalog/numeric_extra_libfixmath.lmx#L55)
- [`number\fixed\fix16_cos`](../../docs/core_catalog/catalog/numeric_extra_libfixmath.lmx#L58)
- [`number\fixed\fix16_sin`](../../docs/core_catalog/catalog/numeric_extra_libfixmath.lmx#L79)
- [`number\fixed\fix16_sin_parabola`](../../docs/core_catalog/catalog/numeric_extra_libfixmath.lmx#L80)
- [`number\fixed\fix16_tan`](../../docs/core_catalog/catalog/numeric_extra_libfixmath.lmx#L87)

<a id="purpose-transcendental"></a>
## Powers, roots and special functions

- [`number\fixed\fix16_exp`](../../docs/core_catalog/catalog/numeric_extra_libfixmath.lmx#L61)
- [`number\fixed\fix16_log`](../../docs/core_catalog/catalog/numeric_extra_libfixmath.lmx#L70)
- [`number\fixed\fix16_log2`](../../docs/core_catalog/catalog/numeric_extra_libfixmath.lmx#L71)
- [`number\fixed\fix16_slog2`](../../docs/core_catalog/catalog/numeric_extra_libfixmath.lmx#L81)
- [`number\fixed\fix16_sqrt`](../../docs/core_catalog/catalog/numeric_extra_libfixmath.lmx#L84)

<a id="purpose-context"></a>
## Contexts, memory and diagnostics

- [`number\fixed\fract32_create`](../../docs/core_catalog/catalog/numeric_extra_libfixmath.lmx#L93) — Creates a fraction using unsigned integers.

[All operator groups](../operators.en.md)
