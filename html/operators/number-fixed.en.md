# Fixed-point arithmetic

[All operator groups](../operators.en.md)

Group: `number\fixed`.

<a id="library-numeric-extra-libfixmath"></a>
## libfixmath

Signed 16.16 fixed-point arithmetic. One numeric unit has the integer encoding 65536.

[Library help](../../docs/core_catalog/bindings/numeric_extra_libfixmath.help.lmx) · [LMX adapters](../../docs/core_catalog/bindings/numeric_extra_libfixmath.lm3) · [Operation catalog](../../docs/core_catalog/catalog/numeric_extra_libfixmath.lmx)

### Example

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
| `arg_a` | `98304` — An admitted fix16\_t with raw signed int32\_t value 98304, representing 1.5. |

Conditions of this example:

- Resolve fix16\_t to the pinned signed 32-bit typedef before constructing the prepared argument.

The example check expects: `1.5`.

[Example, result check and source references](../../docs/core_catalog/bindings/numeric_extra_libfixmath.help.lmx)

### Operations

The first column gives the catalog path; the declaration describes the C interface.

#### `libfixmath/libfixmath/fix16.h`

| Operation | Reference and C signature |
| --- | --- |
| [`number\fixed\fix16_abs`](../../third_party/lmx_c99_compact/vendor/libfixmath/libfixmath/fix16.h#L106) | `static inline fix16_t fix16_abs ( fix16_t x )` |
| [`number\fixed\fix16_acos`](../../third_party/lmx_c99_compact/vendor/libfixmath/libfixmath/fix16.h#L190) | `extern fix16_t fix16_acos ( fix16_t inValue ) FIXMATH_FUNC_ATTRS` |
| [`number\fixed\fix16_add`](../../third_party/lmx_c99_compact/vendor/libfixmath/libfixmath/fix16.h#L127) | `extern fix16_t fix16_add ( fix16_t a , fix16_t b ) FIXMATH_FUNC_ATTRS` |
| [`number\fixed\fix16_asin`](../../third_party/lmx_c99_compact/vendor/libfixmath/libfixmath/fix16.h#L186) | `extern fix16_t fix16_asin ( fix16_t inValue ) FIXMATH_FUNC_ATTRS` |
| [`number\fixed\fix16_atan`](../../third_party/lmx_c99_compact/vendor/libfixmath/libfixmath/fix16.h#L194) | `extern fix16_t fix16_atan ( fix16_t inValue ) FIXMATH_FUNC_ATTRS` |
| [`number\fixed\fix16_atan2`](../../third_party/lmx_c99_compact/vendor/libfixmath/libfixmath/fix16.h#L198) | `extern fix16_t fix16_atan2 ( fix16_t inY , fix16_t inX ) FIXMATH_FUNC_ATTRS` |
| [`number\fixed\fix16_ceil`](../../third_party/lmx_c99_compact/vendor/libfixmath/libfixmath/fix16.h#L110) | `static inline fix16_t fix16_ceil ( fix16_t x )` |
| [`number\fixed\fix16_clamp`](../../third_party/lmx_c99_compact/vendor/libfixmath/libfixmath/fix16.h#L116) | `static inline fix16_t fix16_clamp ( fix16_t x , fix16_t lo , fix16_t hi )` |
| [`number\fixed\fix16_cos`](../../third_party/lmx_c99_compact/vendor/libfixmath/libfixmath/fix16.h#L178) | `extern fix16_t fix16_cos ( fix16_t inAngle ) FIXMATH_FUNC_ATTRS` |
| [`number\fixed\fix16_deg_to_rad`](../../third_party/lmx_c99_compact/vendor/libfixmath/libfixmath/fix16.h#L205) | `static inline fix16_t fix16_deg_to_rad ( fix16_t degrees )` |
| [`number\fixed\fix16_div`](../../third_party/lmx_c99_compact/vendor/libfixmath/libfixmath/fix16.h#L142) | Divides the first given fix16\_t by the second and returns the result. `extern fix16_t fix16_div ( fix16_t inArg0 , fix16_t inArg1 ) FIXMATH_FUNC_ATTRS` |
| [`number\fixed\fix16_exp`](../../third_party/lmx_c99_compact/vendor/libfixmath/libfixmath/fix16.h#L221) | `extern fix16_t fix16_exp ( fix16_t inValue ) FIXMATH_FUNC_ATTRS` |
| [`number\fixed\fix16_floor`](../../third_party/lmx_c99_compact/vendor/libfixmath/libfixmath/fix16.h#L108) | `static inline fix16_t fix16_floor ( fix16_t x )` |
| [`number\fixed\fix16_from_dbl`](../../third_party/lmx_c99_compact/vendor/libfixmath/libfixmath/fix16.h#L85) | `static inline fix16_t fix16_from_dbl ( double a )` |
| [`number\fixed\fix16_from_float`](../../third_party/lmx_c99_compact/vendor/libfixmath/libfixmath/fix16.h#L76) | `static inline fix16_t fix16_from_float ( float a )` |
| [`number\fixed\fix16_from_int`](../../third_party/lmx_c99_compact/vendor/libfixmath/libfixmath/fix16.h#L57) | `static inline fix16_t fix16_from_int ( int a )` |
| [`number\fixed\fix16_from_str`](../../third_party/lmx_c99_compact/vendor/libfixmath/libfixmath/fix16.h#L244) | Convert string to a fix16\_t value Ignores spaces at beginning and end. `extern fix16_t fix16_from_str ( const char * buf )` |
| [`number\fixed\fix16_lerp16`](../../third_party/lmx_c99_compact/vendor/libfixmath/libfixmath/fix16.h#L163) | `extern fix16_t fix16_lerp16 ( fix16_t inArg0 , fix16_t inArg1 , uint16_t inFract ) FIXMATH_FUNC_ATTRS` |
| [`number\fixed\fix16_lerp32`](../../third_party/lmx_c99_compact/vendor/libfixmath/libfixmath/fix16.h#L164) | `extern fix16_t fix16_lerp32 ( fix16_t inArg0 , fix16_t inArg1 , uint32_t inFract ) FIXMATH_FUNC_ATTRS` |
| [`number\fixed\fix16_lerp8`](../../third_party/lmx_c99_compact/vendor/libfixmath/libfixmath/fix16.h#L162) | `extern fix16_t fix16_lerp8 ( fix16_t inArg0 , fix16_t inArg1 , uint8_t inFract ) FIXMATH_FUNC_ATTRS` |
| [`number\fixed\fix16_log`](../../third_party/lmx_c99_compact/vendor/libfixmath/libfixmath/fix16.h#L225) | `extern fix16_t fix16_log ( fix16_t inValue ) FIXMATH_FUNC_ATTRS` |
| [`number\fixed\fix16_log2`](../../third_party/lmx_c99_compact/vendor/libfixmath/libfixmath/fix16.h#L229) | `extern fix16_t fix16_log2 ( fix16_t x ) FIXMATH_FUNC_ATTRS` |
| [`number\fixed\fix16_max`](../../third_party/lmx_c99_compact/vendor/libfixmath/libfixmath/fix16.h#L114) | `static inline fix16_t fix16_max ( fix16_t x , fix16_t y )` |
| [`number\fixed\fix16_min`](../../third_party/lmx_c99_compact/vendor/libfixmath/libfixmath/fix16.h#L112) | `static inline fix16_t fix16_min ( fix16_t x , fix16_t y )` |
| [`number\fixed\fix16_mod`](../../third_party/lmx_c99_compact/vendor/libfixmath/libfixmath/fix16.h#L156) | Divides the first given fix16\_t by the second and returns the result. `extern fix16_t fix16_mod ( fix16_t x , fix16_t y ) FIXMATH_FUNC_ATTRS` |
| [`number\fixed\fix16_mul`](../../third_party/lmx_c99_compact/vendor/libfixmath/libfixmath/fix16.h#L138) | Multiplies the two given fix16\_t's and returns the result. `extern fix16_t fix16_mul ( fix16_t inArg0 , fix16_t inArg1 ) FIXMATH_FUNC_ATTRS` |
| [`number\fixed\fix16_rad_to_deg`](../../third_party/lmx_c99_compact/vendor/libfixmath/libfixmath/fix16.h#L201) | `static inline fix16_t fix16_rad_to_deg ( fix16_t radians )` |
| [`number\fixed\fix16_sadd`](../../third_party/lmx_c99_compact/vendor/libfixmath/libfixmath/fix16.h#L131) | `extern fix16_t fix16_sadd ( fix16_t a , fix16_t b ) FIXMATH_FUNC_ATTRS` |
| [`number\fixed\fix16_sdiv`](../../third_party/lmx_c99_compact/vendor/libfixmath/libfixmath/fix16.h#L151) | Performs a saturated division (overflow-protected) of the first fix16\_t by the second and returns the result. `extern fix16_t fix16_sdiv ( fix16_t inArg0 , fix16_t inArg1 ) FIXMATH_FUNC_ATTRS` |
| [`number\fixed\fix16_sin`](../../third_party/lmx_c99_compact/vendor/libfixmath/libfixmath/fix16.h#L174) | `extern fix16_t fix16_sin ( fix16_t inAngle ) FIXMATH_FUNC_ATTRS` |
| [`number\fixed\fix16_sin_parabola`](../../third_party/lmx_c99_compact/vendor/libfixmath/libfixmath/fix16.h#L170) | `extern fix16_t fix16_sin_parabola ( fix16_t inAngle ) FIXMATH_FUNC_ATTRS` |
| [`number\fixed\fix16_slog2`](../../third_party/lmx_c99_compact/vendor/libfixmath/libfixmath/fix16.h#L233) | `extern fix16_t fix16_slog2 ( fix16_t x ) FIXMATH_FUNC_ATTRS` |
| [`number\fixed\fix16_smul`](../../third_party/lmx_c99_compact/vendor/libfixmath/libfixmath/fix16.h#L147) | Performs a saturated multiplication (overflow-protected) of the two given fix16\_t's and returns the result. `extern fix16_t fix16_smul ( fix16_t inArg0 , fix16_t inArg1 ) FIXMATH_FUNC_ATTRS` |
| [`number\fixed\fix16_sq`](../../third_party/lmx_c99_compact/vendor/libfixmath/libfixmath/fix16.h#L216) | `static inline fix16_t fix16_sq ( fix16_t x )` |
| [`number\fixed\fix16_sqrt`](../../third_party/lmx_c99_compact/vendor/libfixmath/libfixmath/fix16.h#L212) | `extern fix16_t fix16_sqrt ( fix16_t inValue ) FIXMATH_FUNC_ATTRS` |
| [`number\fixed\fix16_ssub`](../../third_party/lmx_c99_compact/vendor/libfixmath/libfixmath/fix16.h#L132) | `extern fix16_t fix16_ssub ( fix16_t a , fix16_t b ) FIXMATH_FUNC_ATTRS` |
| [`number\fixed\fix16_sub`](../../third_party/lmx_c99_compact/vendor/libfixmath/libfixmath/fix16.h#L128) | `extern fix16_t fix16_sub ( fix16_t a , fix16_t b ) FIXMATH_FUNC_ATTRS` |
| [`number\fixed\fix16_tan`](../../third_party/lmx_c99_compact/vendor/libfixmath/libfixmath/fix16.h#L182) | `extern fix16_t fix16_tan ( fix16_t inAngle ) FIXMATH_FUNC_ATTRS` |
| [`number\fixed\fix16_to_dbl`](../../third_party/lmx_c99_compact/vendor/libfixmath/libfixmath/fix16.h#L59) | `static inline double fix16_to_dbl ( fix16_t a )` |
| [`number\fixed\fix16_to_float`](../../third_party/lmx_c99_compact/vendor/libfixmath/libfixmath/fix16.h#L58) | `static inline float fix16_to_float ( fix16_t a )` |
| [`number\fixed\fix16_to_int`](../../third_party/lmx_c99_compact/vendor/libfixmath/libfixmath/fix16.h#L61) | `static inline int fix16_to_int ( fix16_t a )` |
| [`number\fixed\fix16_to_str`](../../third_party/lmx_c99_compact/vendor/libfixmath/libfixmath/fix16.h#L238) | Convert fix16\_t value to a string. `extern void fix16_to_str ( fix16_t value , char * buf , int decimals )` |
| [`number\fixed\fix_abs`](../../third_party/lmx_c99_compact/vendor/libfixmath/libfixmath/fix16.h#L246) | `static inline uint32_t fix_abs ( fix16_t in )` |

#### `libfixmath/libfixmath/fract32.h`

| Operation | Reference and C signature |
| --- | --- |
| [`number\fixed\fract32_create`](../../third_party/lmx_c99_compact/vendor/libfixmath/libfixmath/fract32.h#L22) | Creates a fraction using unsigned integers. `extern fract32_t fract32_create ( uint32_t inNumerator , uint32_t inDenominator )` |
| [`number\fixed\fract32_invert`](../../third_party/lmx_c99_compact/vendor/libfixmath/libfixmath/fract32.h#L26) | Inverts the given fraction, swapping the numerator and the denominator. `extern fract32_t fract32_invert ( fract32_t inFract )` |
| [`number\fixed\fract32_smul`](../../third_party/lmx_c99_compact/vendor/libfixmath/libfixmath/fract32.h#L35) | Performs saturated (overflow-protected) multiplication with the two given fractions and returns the result as a signed integer. `extern int32_t fract32_smul ( int32_t inVal , fract32_t inFract )` |
| [`number\fixed\fract32_usmul`](../../third_party/lmx_c99_compact/vendor/libfixmath/libfixmath/fract32.h#L31) | Performs unsigned saturated (overflow-protected) multiplication with the two given fractions and returns the result as an unsigned integer. `extern uint32_t fract32_usmul ( uint32_t inVal , fract32_t inFract )` |

#### `libfixmath/libfixmath/uint32.h`

| Operation | Reference and C signature |
| --- | --- |
| [`number\fixed\uint32_log2`](../../third_party/lmx_c99_compact/vendor/libfixmath/libfixmath/uint32.h#L17) | Performs an unsigned log-base2 on the specified unsigned integer and returns the result. `extern uint32_t uint32_log2 ( uint32_t inVal )` |

[All operator groups](../operators.en.md)
