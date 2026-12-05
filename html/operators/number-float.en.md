# Floating-point numbers

Floating-point numbers — the Berkeley SoftFloat and FP16 libraries.

[All operator groups](../operators.en.md)

Group: `number\float`.

These operations use explicit binary formats: binary16, binary32, binary64, extended 80-bit and binary128. An argument holds the encoding of a number in its format. The `fp16_ieee` conversions use IEEE binary16, while `fp16_alt` uses ARM's alternative 16-bit format.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| FP16 | [Help](../../docs/core_catalog/bindings/numeric_extra_fp16.help.lmx) | [Adapters](../../docs/core_catalog/bindings/numeric_extra_fp16.lm3) | IEEE and ARM alternative half-precision conversions. |
| Berkeley SoftFloat | [Help](../../docs/core_catalog/bindings/numeric_extra_softfloat.help.lmx) | [Adapters](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3) | Software IEEE floating-point operations over explicit bit-pattern structs rather than host floating-point aliases. |

## Contents

- [Conversion and formatting](#purpose-conversion)
- [Comparison and number classification](#purpose-comparison)
- [Arithmetic](#purpose-arithmetic)
- [Powers, roots and special functions](#purpose-transcendental)
- [Contexts, memory and diagnostics](#purpose-context)

<a id="purpose-conversion"></a>
## Conversion and formatting


<a id="family-f80"></a>
### Extended 80-bit format

- `number\float\extF80M_roundToInt`
- `number\float\extF80M_to_f128M`
- `number\float\extF80M_to_f16`
- `number\float\extF80M_to_f32`
- `number\float\extF80M_to_f64`
- `number\float\extF80M_to_i32`
- `number\float\extF80M_to_i32_r_minMag`
- `number\float\extF80M_to_i64`
- `number\float\extF80M_to_i64_r_minMag`
- `number\float\extF80M_to_ui32`
- `number\float\extF80M_to_ui32_r_minMag`
- `number\float\extF80M_to_ui64`
- `number\float\extF80M_to_ui64_r_minMag`
- `number\float\extF80_roundToInt`
- `number\float\extF80_to_f128`
- `number\float\extF80_to_f16`
- `number\float\extF80_to_f32`
- `number\float\extF80_to_f64`
- `number\float\extF80_to_i32`
- `number\float\extF80_to_i32_r_minMag`
- `number\float\extF80_to_i64`
- `number\float\extF80_to_i64_r_minMag`
- `number\float\extF80_to_ui32`
- `number\float\extF80_to_ui32_r_minMag`
- `number\float\extF80_to_ui64`
- `number\float\extF80_to_ui64_r_minMag`


<a id="family-f128"></a>
### binary128 format

- `number\float\f128M_roundToInt`
- `number\float\f128M_to_extF80M`
- `number\float\f128M_to_f16`
- `number\float\f128M_to_f32`
- `number\float\f128M_to_f64`
- `number\float\f128M_to_i32`
- `number\float\f128M_to_i32_r_minMag`
- `number\float\f128M_to_i64`
- `number\float\f128M_to_i64_r_minMag`
- `number\float\f128M_to_ui32`
- `number\float\f128M_to_ui32_r_minMag`
- `number\float\f128M_to_ui64`
- `number\float\f128M_to_ui64_r_minMag`
- `number\float\f128_roundToInt`
- `number\float\f128_to_extF80`
- `number\float\f128_to_f16`
- `number\float\f128_to_f32`
- `number\float\f128_to_f64`
- `number\float\f128_to_i32`
- `number\float\f128_to_i32_r_minMag`
- `number\float\f128_to_i64`
- `number\float\f128_to_i64_r_minMag`
- `number\float\f128_to_ui32`
- `number\float\f128_to_ui32_r_minMag`
- `number\float\f128_to_ui64`
- `number\float\f128_to_ui64_r_minMag`


<a id="family-f16"></a>
### 16-bit representations

- `number\float\f16_roundToInt`
- `number\float\f16_to_extF80`
- `number\float\f16_to_extF80M`
- `number\float\f16_to_f128`
- `number\float\f16_to_f128M`
- `number\float\f16_to_f32`
- `number\float\f16_to_f64`
- `number\float\f16_to_i32`
- `number\float\f16_to_i32_r_minMag`
- `number\float\f16_to_i64`
- `number\float\f16_to_i64_r_minMag`
- `number\float\f16_to_ui32`
- `number\float\f16_to_ui32_r_minMag`
- `number\float\f16_to_ui64`
- `number\float\f16_to_ui64_r_minMag`
- `number\float\fp16_alt_from_fp32_value`
- `number\float\fp16_alt_to_fp32_bits`
- `number\float\fp16_alt_to_fp32_value`
- `number\float\fp16_ieee_from_fp32_value`
- `number\float\fp16_ieee_to_fp32_bits`
- `number\float\fp16_ieee_to_fp32_value`
- `number\float\lmx_fp16_alt_from_float`
- `number\float\lmx_fp16_alt_to_float`
- `number\float\lmx_fp16_ieee_from_float`
- `number\float\lmx_fp16_ieee_to_float`

<a id="example-capi_e39a35e284e54833"></a>
#### Example: `number\float\lmx_fp16_ieee_to_float`

Decode IEEE binary16 bit pattern 0x3e00 to the exactly representable float 1.5.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_numeric_extra_fp16\capi_e39a35e284e54833(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `arg_encoded` | `15872` — The uint16_t IEEE binary16 encoding 0x3e00. |

The example check expects: `1.5`.

[LMX example](../../docs/core_catalog/bindings/numeric_extra_fp16.help.lmx#L44) · [LMX test](../../docs/core_catalog/bindings/numeric_extra_fp16.help.lmx#L61)


<a id="family-f32"></a>
### binary32 format

- `number\float\f32_roundToInt`
- `number\float\f32_to_extF80`
- `number\float\f32_to_extF80M`
- `number\float\f32_to_f128`
- `number\float\f32_to_f128M`
- `number\float\f32_to_f16`
- `number\float\f32_to_f64`
- `number\float\f32_to_i32`
- `number\float\f32_to_i32_r_minMag`
- `number\float\f32_to_i64`
- `number\float\f32_to_i64_r_minMag`
- `number\float\f32_to_ui32`
- `number\float\f32_to_ui32_r_minMag`
- `number\float\f32_to_ui64`
- `number\float\f32_to_ui64_r_minMag`


<a id="family-f64"></a>
### binary64 format

- `number\float\f64_roundToInt`
- `number\float\f64_to_extF80`
- `number\float\f64_to_extF80M`
- `number\float\f64_to_f128`
- `number\float\f64_to_f128M`
- `number\float\f64_to_f16`
- `number\float\f64_to_f32`
- `number\float\f64_to_i32`
- `number\float\f64_to_i32_r_minMag`
- `number\float\f64_to_i64`
- `number\float\f64_to_i64_r_minMag`
- `number\float\f64_to_ui32`
- `number\float\f64_to_ui32_r_minMag`
- `number\float\f64_to_ui64`
- `number\float\f64_to_ui64_r_minMag`


<a id="family-integers"></a>
### Integers

- `number\float\i32_to_extF80`
- `number\float\i32_to_extF80M`
- `number\float\i32_to_f128`
- `number\float\i32_to_f128M`
- `number\float\i32_to_f16`
- `number\float\i32_to_f32`
- `number\float\i32_to_f64`
- `number\float\i64_to_extF80`
- `number\float\i64_to_extF80M`
- `number\float\i64_to_f128`
- `number\float\i64_to_f128M`
- `number\float\i64_to_f16`
- `number\float\i64_to_f32`
- `number\float\i64_to_f64`
- `number\float\ui32_to_extF80`
- `number\float\ui32_to_extF80M`
- `number\float\ui32_to_f128`
- `number\float\ui32_to_f128M`
- `number\float\ui32_to_f16`
- `number\float\ui32_to_f32`
- `number\float\ui32_to_f64`
- `number\float\ui64_to_extF80`
- `number\float\ui64_to_extF80M`
- `number\float\ui64_to_f128`
- `number\float\ui64_to_f128M`
- `number\float\ui64_to_f16`
- `number\float\ui64_to_f32`
- `number\float\ui64_to_f64`


<a id="purpose-comparison"></a>
## Comparison and number classification


<a id="family-f80-2"></a>
### Extended 80-bit format

- `number\float\extF80M_eq`
- `number\float\extF80M_eq_signaling`
- `number\float\extF80M_isSignalingNaN`
- `number\float\extF80M_le`
- `number\float\extF80M_le_quiet`
- `number\float\extF80M_lt`
- `number\float\extF80M_lt_quiet`
- `number\float\extF80_eq`
- `number\float\extF80_eq_signaling`
- `number\float\extF80_isSignalingNaN`
- `number\float\extF80_le`
- `number\float\extF80_le_quiet`
- `number\float\extF80_lt`
- `number\float\extF80_lt_quiet`


<a id="family-f128-2"></a>
### binary128 format

- `number\float\f128M_eq`
- `number\float\f128M_eq_signaling`
- `number\float\f128M_isSignalingNaN`
- `number\float\f128M_le`
- `number\float\f128M_le_quiet`
- `number\float\f128M_lt`
- `number\float\f128M_lt_quiet`
- `number\float\f128_eq`
- `number\float\f128_eq_signaling`
- `number\float\f128_isSignalingNaN`
- `number\float\f128_le`
- `number\float\f128_le_quiet`
- `number\float\f128_lt`
- `number\float\f128_lt_quiet`


<a id="family-f16-2"></a>
### 16-bit representations

- `number\float\f16_eq`
- `number\float\f16_eq_signaling`
- `number\float\f16_isSignalingNaN`
- `number\float\f16_le`
- `number\float\f16_le_quiet`
- `number\float\f16_lt`
- `number\float\f16_lt_quiet`


<a id="family-f32-2"></a>
### binary32 format

- `number\float\f32_eq`
- `number\float\f32_eq_signaling`
- `number\float\f32_isSignalingNaN`
- `number\float\f32_le`
- `number\float\f32_le_quiet`
- `number\float\f32_lt`
- `number\float\f32_lt_quiet`

<a id="example-capi_fd52152f1afd7d6e"></a>
#### Example: `number\float\f32_eq`

Compare binary32 +0 and -0; IEEE equality treats the two zeros as equal.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_numeric_extra_softfloat\capi_fd52152f1afd7d6e(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `arg_arg1` | An admitted float32_t with member v=0x00000000. |
| `arg_arg2` | An admitted float32_t with member v=0x80000000. |

Conditions of this example:

- Resolve the exact float32_t aggregate layout; do not substitute host float arguments. The Boolean result uses the pinned _Bool ABI.

The example check expects: `1`.

[LMX example](../../docs/core_catalog/bindings/numeric_extra_softfloat.help.lmx#L47) · [LMX test](../../docs/core_catalog/bindings/numeric_extra_softfloat.help.lmx#L64)


<a id="family-f64-2"></a>
### binary64 format

- `number\float\f64_eq`
- `number\float\f64_eq_signaling`
- `number\float\f64_isSignalingNaN`
- `number\float\f64_le`
- `number\float\f64_le_quiet`
- `number\float\f64_lt`
- `number\float\f64_lt_quiet`


<a id="purpose-arithmetic"></a>
## Arithmetic

SoftFloat rounding mode and exception flags belong to its software arithmetic. After a calculation, flags indicate conditions such as an inexact result, overflow or division by zero.


<a id="family-f80-3"></a>
### Extended 80-bit format

- `number\float\extF80M_add`
- `number\float\extF80M_div`
- `number\float\extF80M_mul`
- `number\float\extF80M_rem`
- `number\float\extF80M_sub`
- `number\float\extF80_add`
- `number\float\extF80_div`
- `number\float\extF80_mul`
- `number\float\extF80_rem`
- `number\float\extF80_sub`


<a id="family-f128-3"></a>
### binary128 format

- `number\float\f128M_add`
- `number\float\f128M_div`
- `number\float\f128M_mul`
- `number\float\f128M_mulAdd`
- `number\float\f128M_rem`
- `number\float\f128M_sub`
- `number\float\f128_add`
- `number\float\f128_div`
- `number\float\f128_mul`
- `number\float\f128_mulAdd`
- `number\float\f128_rem`
- `number\float\f128_sub`


<a id="family-f16-3"></a>
### 16-bit representations

- `number\float\f16_add`
- `number\float\f16_div`
- `number\float\f16_mul`
- `number\float\f16_mulAdd`
- `number\float\f16_rem`
- `number\float\f16_sub`


<a id="family-f32-3"></a>
### binary32 format

- `number\float\f32_add`
- `number\float\f32_div`
- `number\float\f32_mul`
- `number\float\f32_mulAdd`
- `number\float\f32_rem`
- `number\float\f32_sub`


<a id="family-f64-3"></a>
### binary64 format

- `number\float\f64_add`
- `number\float\f64_div`
- `number\float\f64_mul`
- `number\float\f64_mulAdd`
- `number\float\f64_rem`
- `number\float\f64_sub`


<a id="purpose-transcendental"></a>
## Powers, roots and special functions

- `number\float\extF80M_sqrt`
- `number\float\extF80_sqrt`
- `number\float\f128M_sqrt`
- `number\float\f128_sqrt`
- `number\float\f16_sqrt`
- `number\float\f32_sqrt`
- `number\float\f64_sqrt`

<a id="purpose-context"></a>
## Contexts, memory and diagnostics

- `number\float\softfloat_raiseFlags`

[All operator groups](../operators.en.md)
