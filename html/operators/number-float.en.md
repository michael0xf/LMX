# Floating-point numbers

[All operator groups](../operators.en.md)

Group: `number\float`.

## Libraries

- [fp16](#library-numeric-extra-fp16)
- [softfloat](#library-numeric-extra-softfloat)

<a id="library-numeric-extra-fp16"></a>
## fp16

IEEE and ARM alternative half-precision conversions. Encoded binary16 bits must not be confused with a native float value.

[Library help](../../docs/core_catalog/bindings/numeric_extra_fp16.help.lmx) · [LMX adapters](../../docs/core_catalog/bindings/numeric_extra_fp16.lm3) · [Operation catalog](../../docs/core_catalog/catalog/numeric_extra_fp16.lmx)

### Example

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
| `arg_encoded` | `15872` — The uint16\_t IEEE binary16 encoding 0x3e00. |

The example check expects: `1.5`.

[Example, result check and source references](../../docs/core_catalog/bindings/numeric_extra_fp16.help.lmx)

### Operations

The first column gives the catalog path; the declaration describes the C interface.

#### `lmx_fp16.h`

| Operation | Reference and C signature |
| --- | --- |
| [`number\float\lmx_fp16_alt_from_float`](../../third_party/lmx_c99_compact/extensions/numeric_extra/include/lmx_fp16.h#L8) | `uint16_t lmx_fp16_alt_from_float ( float value )` |
| [`number\float\lmx_fp16_alt_to_float`](../../third_party/lmx_c99_compact/extensions/numeric_extra/include/lmx_fp16.h#L7) | `float lmx_fp16_alt_to_float ( uint16_t encoded )` |
| [`number\float\lmx_fp16_ieee_from_float`](../../third_party/lmx_c99_compact/extensions/numeric_extra/include/lmx_fp16.h#L6) | `uint16_t lmx_fp16_ieee_from_float ( float value )` |
| [`number\float\lmx_fp16_ieee_to_float`](../../third_party/lmx_c99_compact/extensions/numeric_extra/include/lmx_fp16.h#L5) | `float lmx_fp16_ieee_to_float ( uint16_t encoded )` |

#### `fp16/fp16.h`

| Operation | Reference and C signature |
| --- | --- |
| [`number\float\fp16_alt_from_fp32_value`](../../third_party/lmx_c99_compact/vendor/fp16/include/fp16/fp16.h#L494) | `static inline uint16_t fp16_alt_from_fp32_value ( float f )` |
| [`number\float\fp16_alt_to_fp32_bits`](../../third_party/lmx_c99_compact/vendor/fp16/include/fp16/fp16.h#L319) | `static inline uint32_t fp16_alt_to_fp32_bits ( uint16_t h )` |
| [`number\float\fp16_alt_to_fp32_value`](../../third_party/lmx_c99_compact/vendor/fp16/include/fp16/fp16.h#L392) | `static inline float fp16_alt_to_fp32_value ( uint16_t h )` |
| [`number\float\fp16_ieee_from_fp32_value`](../../third_party/lmx_c99_compact/vendor/fp16/include/fp16/fp16.h#L256) | `static inline uint16_t fp16_ieee_from_fp32_value ( float f )` |
| [`number\float\fp16_ieee_to_fp32_bits`](../../third_party/lmx_c99_compact/vendor/fp16/include/fp16/fp16.h#L33) | `static inline uint32_t fp16_ieee_to_fp32_bits ( uint16_t h )` |
| [`number\float\fp16_ieee_to_fp32_value`](../../third_party/lmx_c99_compact/vendor/fp16/include/fp16/fp16.h#L115) | `static inline float fp16_ieee_to_fp32_value ( uint16_t h )` |

<a id="library-numeric-extra-softfloat"></a>
## softfloat

Software IEEE floating-point operations over explicit bit-pattern structs rather than host floating-point aliases.

[Library help](../../docs/core_catalog/bindings/numeric_extra_softfloat.help.lmx) · [LMX adapters](../../docs/core_catalog/bindings/numeric_extra_softfloat.lm3) · [Operation catalog](../../docs/core_catalog/catalog/numeric_extra_softfloat.lmx)

### Example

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
| `arg_arg1` | An admitted float32\_t with member v=0x00000000. |
| `arg_arg2` | An admitted float32\_t with member v=0x80000000. |

Conditions of this example:

- Resolve the exact float32\_t aggregate layout; do not substitute host float arguments. The Boolean result uses the pinned \_Bool ABI.

The example check expects: `1`.

[Example, result check and source references](../../docs/core_catalog/bindings/numeric_extra_softfloat.help.lmx)

### Operations

The first column gives the catalog path; the declaration describes the C interface.

| Operation | Reference and C signature |
| --- | --- |
| [`number\float\extF80M_add`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L294) | `void extF80M_add ( const extFloat80_t * , const extFloat80_t * , extFloat80_t * )` |
| [`number\float\extF80M_div`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L297) | `void extF80M_div ( const extFloat80_t * , const extFloat80_t * , extFloat80_t * )` |
| [`number\float\extF80M_eq`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L300) | `bool extF80M_eq ( const extFloat80_t * , const extFloat80_t * )` |
| [`number\float\extF80M_eq_signaling`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L303) | `bool extF80M_eq_signaling ( const extFloat80_t * , const extFloat80_t * )` |
| [`number\float\extF80M_isSignalingNaN`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L306) | `bool extF80M_isSignalingNaN ( const extFloat80_t * )` |
| [`number\float\extF80M_le`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L301) | `bool extF80M_le ( const extFloat80_t * , const extFloat80_t * )` |
| [`number\float\extF80M_le_quiet`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L304) | `bool extF80M_le_quiet ( const extFloat80_t * , const extFloat80_t * )` |
| [`number\float\extF80M_lt`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L302) | `bool extF80M_lt ( const extFloat80_t * , const extFloat80_t * )` |
| [`number\float\extF80M_lt_quiet`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L305) | `bool extF80M_lt_quiet ( const extFloat80_t * , const extFloat80_t * )` |
| [`number\float\extF80M_mul`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L296) | `void extF80M_mul ( const extFloat80_t * , const extFloat80_t * , extFloat80_t * )` |
| [`number\float\extF80M_rem`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L298) | `void extF80M_rem ( const extFloat80_t * , const extFloat80_t * , extFloat80_t * )` |
| [`number\float\extF80M_roundToInt`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L292) | `void extF80M_roundToInt ( const extFloat80_t * , uint_fast8_t , bool , extFloat80_t * )` |
| [`number\float\extF80M_sqrt`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L299) | `void extF80M_sqrt ( const extFloat80_t * , extFloat80_t * )` |
| [`number\float\extF80M_sub`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L295) | `void extF80M_sub ( const extFloat80_t * , const extFloat80_t * , extFloat80_t * )` |
| [`number\float\extF80M_to_f128M`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L290) | `void extF80M_to_f128M ( const extFloat80_t * , float128_t * )` |
| [`number\float\extF80M_to_f16`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L287) | `float16_t extF80M_to_f16 ( const extFloat80_t * )` |
| [`number\float\extF80M_to_f32`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L288) | `float32_t extF80M_to_f32 ( const extFloat80_t * )` |
| [`number\float\extF80M_to_f64`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L289) | `float64_t extF80M_to_f64 ( const extFloat80_t * )` |
| [`number\float\extF80M_to_i32`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L281) | `int_fast32_t extF80M_to_i32 ( const extFloat80_t * , uint_fast8_t , bool )` |
| [`number\float\extF80M_to_i32_r_minMag`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L285) | `int_fast32_t extF80M_to_i32_r_minMag ( const extFloat80_t * , bool )` |
| [`number\float\extF80M_to_i64`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L282) | `int_fast64_t extF80M_to_i64 ( const extFloat80_t * , uint_fast8_t , bool )` |
| [`number\float\extF80M_to_i64_r_minMag`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L286) | `int_fast64_t extF80M_to_i64_r_minMag ( const extFloat80_t * , bool )` |
| [`number\float\extF80M_to_ui32`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L279) | `uint_fast32_t extF80M_to_ui32 ( const extFloat80_t * , uint_fast8_t , bool )` |
| [`number\float\extF80M_to_ui32_r_minMag`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L283) | `uint_fast32_t extF80M_to_ui32_r_minMag ( const extFloat80_t * , bool )` |
| [`number\float\extF80M_to_ui64`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L280) | `uint_fast64_t extF80M_to_ui64 ( const extFloat80_t * , uint_fast8_t , bool )` |
| [`number\float\extF80M_to_ui64_r_minMag`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L284) | `uint_fast64_t extF80M_to_ui64_r_minMag ( const extFloat80_t * , bool )` |
| [`number\float\extF80_add`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L265) | `extFloat80_t extF80_add ( extFloat80_t , extFloat80_t )` |
| [`number\float\extF80_div`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L268) | `extFloat80_t extF80_div ( extFloat80_t , extFloat80_t )` |
| [`number\float\extF80_eq`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L271) | `bool extF80_eq ( extFloat80_t , extFloat80_t )` |
| [`number\float\extF80_eq_signaling`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L274) | `bool extF80_eq_signaling ( extFloat80_t , extFloat80_t )` |
| [`number\float\extF80_isSignalingNaN`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L277) | `bool extF80_isSignalingNaN ( extFloat80_t )` |
| [`number\float\extF80_le`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L272) | `bool extF80_le ( extFloat80_t , extFloat80_t )` |
| [`number\float\extF80_le_quiet`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L275) | `bool extF80_le_quiet ( extFloat80_t , extFloat80_t )` |
| [`number\float\extF80_lt`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L273) | `bool extF80_lt ( extFloat80_t , extFloat80_t )` |
| [`number\float\extF80_lt_quiet`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L276) | `bool extF80_lt_quiet ( extFloat80_t , extFloat80_t )` |
| [`number\float\extF80_mul`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L267) | `extFloat80_t extF80_mul ( extFloat80_t , extFloat80_t )` |
| [`number\float\extF80_rem`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L269) | `extFloat80_t extF80_rem ( extFloat80_t , extFloat80_t )` |
| [`number\float\extF80_roundToInt`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L264) | `extFloat80_t extF80_roundToInt ( extFloat80_t , uint_fast8_t , bool )` |
| [`number\float\extF80_sqrt`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L270) | `extFloat80_t extF80_sqrt ( extFloat80_t )` |
| [`number\float\extF80_sub`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L266) | `extFloat80_t extF80_sub ( extFloat80_t , extFloat80_t )` |
| [`number\float\extF80_to_f128`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L263) | `float128_t extF80_to_f128 ( extFloat80_t )` |
| [`number\float\extF80_to_f16`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L260) | `float16_t extF80_to_f16 ( extFloat80_t )` |
| [`number\float\extF80_to_f32`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L261) | `float32_t extF80_to_f32 ( extFloat80_t )` |
| [`number\float\extF80_to_f64`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L262) | `float64_t extF80_to_f64 ( extFloat80_t )` |
| [`number\float\extF80_to_i32`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L254) | `int_fast32_t extF80_to_i32 ( extFloat80_t , uint_fast8_t , bool )` |
| [`number\float\extF80_to_i32_r_minMag`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L258) | `int_fast32_t extF80_to_i32_r_minMag ( extFloat80_t , bool )` |
| [`number\float\extF80_to_i64`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L255) | `int_fast64_t extF80_to_i64 ( extFloat80_t , uint_fast8_t , bool )` |
| [`number\float\extF80_to_i64_r_minMag`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L259) | `int_fast64_t extF80_to_i64_r_minMag ( extFloat80_t , bool )` |
| [`number\float\extF80_to_ui32`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L252) | `uint_fast32_t extF80_to_ui32 ( extFloat80_t , uint_fast8_t , bool )` |
| [`number\float\extF80_to_ui32_r_minMag`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L256) | `uint_fast32_t extF80_to_ui32_r_minMag ( extFloat80_t , bool )` |
| [`number\float\extF80_to_ui64`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L253) | `uint_fast64_t extF80_to_ui64 ( extFloat80_t , uint_fast8_t , bool )` |
| [`number\float\extF80_to_ui64_r_minMag`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L257) | `uint_fast64_t extF80_to_ui64_r_minMag ( extFloat80_t , bool )` |
| [`number\float\f128M_add`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L353) | `void f128M_add ( const float128_t * , const float128_t * , float128_t * )` |
| [`number\float\f128M_div`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L360) | `void f128M_div ( const float128_t * , const float128_t * , float128_t * )` |
| [`number\float\f128M_eq`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L363) | `bool f128M_eq ( const float128_t * , const float128_t * )` |
| [`number\float\f128M_eq_signaling`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L366) | `bool f128M_eq_signaling ( const float128_t * , const float128_t * )` |
| [`number\float\f128M_isSignalingNaN`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L369) | `bool f128M_isSignalingNaN ( const float128_t * )` |
| [`number\float\f128M_le`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L364) | `bool f128M_le ( const float128_t * , const float128_t * )` |
| [`number\float\f128M_le_quiet`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L367) | `bool f128M_le_quiet ( const float128_t * , const float128_t * )` |
| [`number\float\f128M_lt`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L365) | `bool f128M_lt ( const float128_t * , const float128_t * )` |
| [`number\float\f128M_lt_quiet`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L368) | `bool f128M_lt_quiet ( const float128_t * , const float128_t * )` |
| [`number\float\f128M_mul`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L355) | `void f128M_mul ( const float128_t * , const float128_t * , float128_t * )` |
| [`number\float\f128M_mulAdd`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L357) | `void f128M_mulAdd ( const float128_t * , const float128_t * , const float128_t * , float128_t * )` |
| [`number\float\f128M_rem`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L361) | `void f128M_rem ( const float128_t * , const float128_t * , float128_t * )` |
| [`number\float\f128M_roundToInt`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L352) | `void f128M_roundToInt ( const float128_t * , uint_fast8_t , bool , float128_t * )` |
| [`number\float\f128M_sqrt`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L362) | `void f128M_sqrt ( const float128_t * , float128_t * )` |
| [`number\float\f128M_sub`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L354) | `void f128M_sub ( const float128_t * , const float128_t * , float128_t * )` |
| [`number\float\f128M_to_extF80M`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L351) | `void f128M_to_extF80M ( const float128_t * , extFloat80_t * )` |
| [`number\float\f128M_to_f16`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L348) | `float16_t f128M_to_f16 ( const float128_t * )` |
| [`number\float\f128M_to_f32`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L349) | `float32_t f128M_to_f32 ( const float128_t * )` |
| [`number\float\f128M_to_f64`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L350) | `float64_t f128M_to_f64 ( const float128_t * )` |
| [`number\float\f128M_to_i32`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L342) | `int_fast32_t f128M_to_i32 ( const float128_t * , uint_fast8_t , bool )` |
| [`number\float\f128M_to_i32_r_minMag`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L346) | `int_fast32_t f128M_to_i32_r_minMag ( const float128_t * , bool )` |
| [`number\float\f128M_to_i64`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L343) | `int_fast64_t f128M_to_i64 ( const float128_t * , uint_fast8_t , bool )` |
| [`number\float\f128M_to_i64_r_minMag`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L347) | `int_fast64_t f128M_to_i64_r_minMag ( const float128_t * , bool )` |
| [`number\float\f128M_to_ui32`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L340) | `uint_fast32_t f128M_to_ui32 ( const float128_t * , uint_fast8_t , bool )` |
| [`number\float\f128M_to_ui32_r_minMag`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L344) | `uint_fast32_t f128M_to_ui32_r_minMag ( const float128_t * , bool )` |
| [`number\float\f128M_to_ui64`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L341) | `uint_fast64_t f128M_to_ui64 ( const float128_t * , uint_fast8_t , bool )` |
| [`number\float\f128M_to_ui64_r_minMag`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L345) | `uint_fast64_t f128M_to_ui64_r_minMag ( const float128_t * , bool )` |
| [`number\float\f128_add`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L325) | `float128_t f128_add ( float128_t , float128_t )` |
| [`number\float\f128_div`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L329) | `float128_t f128_div ( float128_t , float128_t )` |
| [`number\float\f128_eq`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L332) | `bool f128_eq ( float128_t , float128_t )` |
| [`number\float\f128_eq_signaling`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L335) | `bool f128_eq_signaling ( float128_t , float128_t )` |
| [`number\float\f128_isSignalingNaN`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L338) | `bool f128_isSignalingNaN ( float128_t )` |
| [`number\float\f128_le`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L333) | `bool f128_le ( float128_t , float128_t )` |
| [`number\float\f128_le_quiet`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L336) | `bool f128_le_quiet ( float128_t , float128_t )` |
| [`number\float\f128_lt`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L334) | `bool f128_lt ( float128_t , float128_t )` |
| [`number\float\f128_lt_quiet`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L337) | `bool f128_lt_quiet ( float128_t , float128_t )` |
| [`number\float\f128_mul`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L327) | `float128_t f128_mul ( float128_t , float128_t )` |
| [`number\float\f128_mulAdd`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L328) | `float128_t f128_mulAdd ( float128_t , float128_t , float128_t )` |
| [`number\float\f128_rem`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L330) | `float128_t f128_rem ( float128_t , float128_t )` |
| [`number\float\f128_roundToInt`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L324) | `float128_t f128_roundToInt ( float128_t , uint_fast8_t , bool )` |
| [`number\float\f128_sqrt`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L331) | `float128_t f128_sqrt ( float128_t )` |
| [`number\float\f128_sub`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L326) | `float128_t f128_sub ( float128_t , float128_t )` |
| [`number\float\f128_to_extF80`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L323) | `extFloat80_t f128_to_extF80 ( float128_t )` |
| [`number\float\f128_to_f16`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L320) | `float16_t f128_to_f16 ( float128_t )` |
| [`number\float\f128_to_f32`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L321) | `float32_t f128_to_f32 ( float128_t )` |
| [`number\float\f128_to_f64`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L322) | `float64_t f128_to_f64 ( float128_t )` |
| [`number\float\f128_to_i32`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L314) | `int_fast32_t f128_to_i32 ( float128_t , uint_fast8_t , bool )` |
| [`number\float\f128_to_i32_r_minMag`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L318) | `int_fast32_t f128_to_i32_r_minMag ( float128_t , bool )` |
| [`number\float\f128_to_i64`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L315) | `int_fast64_t f128_to_i64 ( float128_t , uint_fast8_t , bool )` |
| [`number\float\f128_to_i64_r_minMag`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L319) | `int_fast64_t f128_to_i64_r_minMag ( float128_t , bool )` |
| [`number\float\f128_to_ui32`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L312) | `uint_fast32_t f128_to_ui32 ( float128_t , uint_fast8_t , bool )` |
| [`number\float\f128_to_ui32_r_minMag`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L316) | `uint_fast32_t f128_to_ui32_r_minMag ( float128_t , bool )` |
| [`number\float\f128_to_ui64`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L313) | `uint_fast64_t f128_to_ui64 ( float128_t , uint_fast8_t , bool )` |
| [`number\float\f128_to_ui64_r_minMag`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L317) | `uint_fast64_t f128_to_ui64_r_minMag ( float128_t , bool )` |
| [`number\float\f16_add`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L157) | `float16_t f16_add ( float16_t , float16_t )` |
| [`number\float\f16_div`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L161) | `float16_t f16_div ( float16_t , float16_t )` |
| [`number\float\f16_eq`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L164) | `bool f16_eq ( float16_t , float16_t )` |
| [`number\float\f16_eq_signaling`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L167) | `bool f16_eq_signaling ( float16_t , float16_t )` |
| [`number\float\f16_isSignalingNaN`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L170) | `bool f16_isSignalingNaN ( float16_t )` |
| [`number\float\f16_le`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L165) | `bool f16_le ( float16_t , float16_t )` |
| [`number\float\f16_le_quiet`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L168) | `bool f16_le_quiet ( float16_t , float16_t )` |
| [`number\float\f16_lt`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L166) | `bool f16_lt ( float16_t , float16_t )` |
| [`number\float\f16_lt_quiet`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L169) | `bool f16_lt_quiet ( float16_t , float16_t )` |
| [`number\float\f16_mul`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L159) | `float16_t f16_mul ( float16_t , float16_t )` |
| [`number\float\f16_mulAdd`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L160) | `float16_t f16_mulAdd ( float16_t , float16_t , float16_t )` |
| [`number\float\f16_rem`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L162) | `float16_t f16_rem ( float16_t , float16_t )` |
| [`number\float\f16_roundToInt`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L156) | `float16_t f16_roundToInt ( float16_t , uint_fast8_t , bool )` |
| [`number\float\f16_sqrt`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L163) | `float16_t f16_sqrt ( float16_t )` |
| [`number\float\f16_sub`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L158) | `float16_t f16_sub ( float16_t , float16_t )` |
| [`number\float\f16_to_extF80`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L151) | `extFloat80_t f16_to_extF80 ( float16_t )` |
| [`number\float\f16_to_extF80M`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L154) | `void f16_to_extF80M ( float16_t , extFloat80_t * )` |
| [`number\float\f16_to_f128`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L152) | `float128_t f16_to_f128 ( float16_t )` |
| [`number\float\f16_to_f128M`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L155) | `void f16_to_f128M ( float16_t , float128_t * )` |
| [`number\float\f16_to_f32`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L148) | `float32_t f16_to_f32 ( float16_t )` |
| [`number\float\f16_to_f64`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L149) | `float64_t f16_to_f64 ( float16_t )` |
| [`number\float\f16_to_i32`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L142) | `int_fast32_t f16_to_i32 ( float16_t , uint_fast8_t , bool )` |
| [`number\float\f16_to_i32_r_minMag`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L146) | `int_fast32_t f16_to_i32_r_minMag ( float16_t , bool )` |
| [`number\float\f16_to_i64`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L143) | `int_fast64_t f16_to_i64 ( float16_t , uint_fast8_t , bool )` |
| [`number\float\f16_to_i64_r_minMag`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L147) | `int_fast64_t f16_to_i64_r_minMag ( float16_t , bool )` |
| [`number\float\f16_to_ui32`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L140) | `uint_fast32_t f16_to_ui32 ( float16_t , uint_fast8_t , bool )` |
| [`number\float\f16_to_ui32_r_minMag`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L144) | `uint_fast32_t f16_to_ui32_r_minMag ( float16_t , bool )` |
| [`number\float\f16_to_ui64`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L141) | `uint_fast64_t f16_to_ui64 ( float16_t , uint_fast8_t , bool )` |
| [`number\float\f16_to_ui64_r_minMag`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L145) | `uint_fast64_t f16_to_ui64_r_minMag ( float16_t , bool )` |
| [`number\float\f32_add`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L192) | `float32_t f32_add ( float32_t , float32_t )` |
| [`number\float\f32_div`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L196) | `float32_t f32_div ( float32_t , float32_t )` |
| [`number\float\f32_eq`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L199) | `bool f32_eq ( float32_t , float32_t )` |
| [`number\float\f32_eq_signaling`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L202) | `bool f32_eq_signaling ( float32_t , float32_t )` |
| [`number\float\f32_isSignalingNaN`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L205) | `bool f32_isSignalingNaN ( float32_t )` |
| [`number\float\f32_le`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L200) | `bool f32_le ( float32_t , float32_t )` |
| [`number\float\f32_le_quiet`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L203) | `bool f32_le_quiet ( float32_t , float32_t )` |
| [`number\float\f32_lt`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L201) | `bool f32_lt ( float32_t , float32_t )` |
| [`number\float\f32_lt_quiet`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L204) | `bool f32_lt_quiet ( float32_t , float32_t )` |
| [`number\float\f32_mul`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L194) | `float32_t f32_mul ( float32_t , float32_t )` |
| [`number\float\f32_mulAdd`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L195) | `float32_t f32_mulAdd ( float32_t , float32_t , float32_t )` |
| [`number\float\f32_rem`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L197) | `float32_t f32_rem ( float32_t , float32_t )` |
| [`number\float\f32_roundToInt`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L191) | `float32_t f32_roundToInt ( float32_t , uint_fast8_t , bool )` |
| [`number\float\f32_sqrt`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L198) | `float32_t f32_sqrt ( float32_t )` |
| [`number\float\f32_sub`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L193) | `float32_t f32_sub ( float32_t , float32_t )` |
| [`number\float\f32_to_extF80`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L186) | `extFloat80_t f32_to_extF80 ( float32_t )` |
| [`number\float\f32_to_extF80M`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L189) | `void f32_to_extF80M ( float32_t , extFloat80_t * )` |
| [`number\float\f32_to_f128`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L187) | `float128_t f32_to_f128 ( float32_t )` |
| [`number\float\f32_to_f128M`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L190) | `void f32_to_f128M ( float32_t , float128_t * )` |
| [`number\float\f32_to_f16`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L183) | `float16_t f32_to_f16 ( float32_t )` |
| [`number\float\f32_to_f64`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L184) | `float64_t f32_to_f64 ( float32_t )` |
| [`number\float\f32_to_i32`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L177) | `int_fast32_t f32_to_i32 ( float32_t , uint_fast8_t , bool )` |
| [`number\float\f32_to_i32_r_minMag`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L181) | `int_fast32_t f32_to_i32_r_minMag ( float32_t , bool )` |
| [`number\float\f32_to_i64`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L178) | `int_fast64_t f32_to_i64 ( float32_t , uint_fast8_t , bool )` |
| [`number\float\f32_to_i64_r_minMag`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L182) | `int_fast64_t f32_to_i64_r_minMag ( float32_t , bool )` |
| [`number\float\f32_to_ui32`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L175) | `uint_fast32_t f32_to_ui32 ( float32_t , uint_fast8_t , bool )` |
| [`number\float\f32_to_ui32_r_minMag`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L179) | `uint_fast32_t f32_to_ui32_r_minMag ( float32_t , bool )` |
| [`number\float\f32_to_ui64`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L176) | `uint_fast64_t f32_to_ui64 ( float32_t , uint_fast8_t , bool )` |
| [`number\float\f32_to_ui64_r_minMag`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L180) | `uint_fast64_t f32_to_ui64_r_minMag ( float32_t , bool )` |
| [`number\float\f64_add`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L227) | `float64_t f64_add ( float64_t , float64_t )` |
| [`number\float\f64_div`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L231) | `float64_t f64_div ( float64_t , float64_t )` |
| [`number\float\f64_eq`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L234) | `bool f64_eq ( float64_t , float64_t )` |
| [`number\float\f64_eq_signaling`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L237) | `bool f64_eq_signaling ( float64_t , float64_t )` |
| [`number\float\f64_isSignalingNaN`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L240) | `bool f64_isSignalingNaN ( float64_t )` |
| [`number\float\f64_le`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L235) | `bool f64_le ( float64_t , float64_t )` |
| [`number\float\f64_le_quiet`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L238) | `bool f64_le_quiet ( float64_t , float64_t )` |
| [`number\float\f64_lt`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L236) | `bool f64_lt ( float64_t , float64_t )` |
| [`number\float\f64_lt_quiet`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L239) | `bool f64_lt_quiet ( float64_t , float64_t )` |
| [`number\float\f64_mul`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L229) | `float64_t f64_mul ( float64_t , float64_t )` |
| [`number\float\f64_mulAdd`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L230) | `float64_t f64_mulAdd ( float64_t , float64_t , float64_t )` |
| [`number\float\f64_rem`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L232) | `float64_t f64_rem ( float64_t , float64_t )` |
| [`number\float\f64_roundToInt`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L226) | `float64_t f64_roundToInt ( float64_t , uint_fast8_t , bool )` |
| [`number\float\f64_sqrt`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L233) | `float64_t f64_sqrt ( float64_t )` |
| [`number\float\f64_sub`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L228) | `float64_t f64_sub ( float64_t , float64_t )` |
| [`number\float\f64_to_extF80`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L221) | `extFloat80_t f64_to_extF80 ( float64_t )` |
| [`number\float\f64_to_extF80M`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L224) | `void f64_to_extF80M ( float64_t , extFloat80_t * )` |
| [`number\float\f64_to_f128`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L222) | `float128_t f64_to_f128 ( float64_t )` |
| [`number\float\f64_to_f128M`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L225) | `void f64_to_f128M ( float64_t , float128_t * )` |
| [`number\float\f64_to_f16`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L218) | `float16_t f64_to_f16 ( float64_t )` |
| [`number\float\f64_to_f32`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L219) | `float32_t f64_to_f32 ( float64_t )` |
| [`number\float\f64_to_i32`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L212) | `int_fast32_t f64_to_i32 ( float64_t , uint_fast8_t , bool )` |
| [`number\float\f64_to_i32_r_minMag`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L216) | `int_fast32_t f64_to_i32_r_minMag ( float64_t , bool )` |
| [`number\float\f64_to_i64`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L213) | `int_fast64_t f64_to_i64 ( float64_t , uint_fast8_t , bool )` |
| [`number\float\f64_to_i64_r_minMag`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L217) | `int_fast64_t f64_to_i64_r_minMag ( float64_t , bool )` |
| [`number\float\f64_to_ui32`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L210) | `uint_fast32_t f64_to_ui32 ( float64_t , uint_fast8_t , bool )` |
| [`number\float\f64_to_ui32_r_minMag`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L214) | `uint_fast32_t f64_to_ui32_r_minMag ( float64_t , bool )` |
| [`number\float\f64_to_ui64`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L211) | `uint_fast64_t f64_to_ui64 ( float64_t , uint_fast8_t , bool )` |
| [`number\float\f64_to_ui64_r_minMag`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L215) | `uint_fast64_t f64_to_ui64_r_minMag ( float64_t , bool )` |
| [`number\float\i32_to_extF80`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L122) | `extFloat80_t i32_to_extF80 ( int32_t )` |
| [`number\float\i32_to_extF80M`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L125) | `void i32_to_extF80M ( int32_t , extFloat80_t * )` |
| [`number\float\i32_to_f128`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L123) | `float128_t i32_to_f128 ( int32_t )` |
| [`number\float\i32_to_f128M`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L126) | `void i32_to_f128M ( int32_t , float128_t * )` |
| [`number\float\i32_to_f16`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L118) | `float16_t i32_to_f16 ( int32_t )` |
| [`number\float\i32_to_f32`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L119) | `float32_t i32_to_f32 ( int32_t )` |
| [`number\float\i32_to_f64`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L120) | `float64_t i32_to_f64 ( int32_t )` |
| [`number\float\i64_to_extF80`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L131) | `extFloat80_t i64_to_extF80 ( int64_t )` |
| [`number\float\i64_to_extF80M`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L134) | `void i64_to_extF80M ( int64_t , extFloat80_t * )` |
| [`number\float\i64_to_f128`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L132) | `float128_t i64_to_f128 ( int64_t )` |
| [`number\float\i64_to_f128M`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L135) | `void i64_to_f128M ( int64_t , float128_t * )` |
| [`number\float\i64_to_f16`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L127) | `float16_t i64_to_f16 ( int64_t )` |
| [`number\float\i64_to_f32`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L128) | `float32_t i64_to_f32 ( int64_t )` |
| [`number\float\i64_to_f64`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L129) | `float64_t i64_to_f64 ( int64_t )` |
| [`number\float\softfloat_raiseFlags`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L95) | `void softfloat_raiseFlags ( uint_fast8_t )` |
| [`number\float\ui32_to_extF80`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L104) | `extFloat80_t ui32_to_extF80 ( uint32_t )` |
| [`number\float\ui32_to_extF80M`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L107) | `void ui32_to_extF80M ( uint32_t , extFloat80_t * )` |
| [`number\float\ui32_to_f128`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L105) | `float128_t ui32_to_f128 ( uint32_t )` |
| [`number\float\ui32_to_f128M`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L108) | `void ui32_to_f128M ( uint32_t , float128_t * )` |
| [`number\float\ui32_to_f16`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L100) | `float16_t ui32_to_f16 ( uint32_t )` |
| [`number\float\ui32_to_f32`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L101) | `float32_t ui32_to_f32 ( uint32_t )` |
| [`number\float\ui32_to_f64`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L102) | `float64_t ui32_to_f64 ( uint32_t )` |
| [`number\float\ui64_to_extF80`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L113) | `extFloat80_t ui64_to_extF80 ( uint64_t )` |
| [`number\float\ui64_to_extF80M`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L116) | `void ui64_to_extF80M ( uint64_t , extFloat80_t * )` |
| [`number\float\ui64_to_f128`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L114) | `float128_t ui64_to_f128 ( uint64_t )` |
| [`number\float\ui64_to_f128M`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L117) | `void ui64_to_f128M ( uint64_t , float128_t * )` |
| [`number\float\ui64_to_f16`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L109) | `float16_t ui64_to_f16 ( uint64_t )` |
| [`number\float\ui64_to_f32`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L110) | `float32_t ui64_to_f32 ( uint64_t )` |
| [`number\float\ui64_to_f64`](../../third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L111) | `float64_t ui64_to_f64 ( uint64_t )` |

[All operator groups](../operators.en.md)
