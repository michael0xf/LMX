# Floating-point numbers

Floating-point numbers — the Berkeley SoftFloat and FP16 libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `number\float`.

These operations use explicit binary formats: binary16, binary32, binary64, extended 80-bit and binary128. An argument holds the encoding of a number in its format. The `fp16_ieee` conversions use IEEE binary16, while `fp16_alt` uses ARM's alternative 16-bit format.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| FP16 | [Help](../../docs/core_catalog/bindings/numeric_extra_fp16.help.lmx) | [Adapters](../../docs/core_catalog/bindings/number.lm2#L15714) | IEEE and ARM alternative half-precision conversions. |
| Berkeley SoftFloat | [Help](../../docs/core_catalog/bindings/numeric_extra_softfloat.help.lmx) | [Adapters](../../docs/core_catalog/bindings/number.lm2#L15875) | Software IEEE floating-point operations over explicit bit-pattern structs rather than host floating-point aliases. |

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

| Arguments | Meaning and use |
| --- | --- |
| `arg1` | Input number; `M` forms receive the address of an 80-/128-bit representation. |
| `arg2`, `arg3` | For `to_i*`, `to_ui*` and `roundToInt`, `arg2` is rounding mode and `arg3` is `exact` (report inexact results). `_r_minMag` fixes the mode and takes `exact` as `arg2`. |
| `arg2`, `arg4` | For `to_extF80M`/`to_f128M`, `arg2` is output storage; `M_roundToInt` writes through `arg4`. |

- [`number\float\extF80M_roundToInt`](../../docs/core_catalog/bindings/number.lm2#L16352)
- [`number\float\extF80M_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L16958)
- [`number\float\extF80M_to_f16`](../../docs/core_catalog/bindings/number.lm2#L16882)
- [`number\float\extF80M_to_f32`](../../docs/core_catalog/bindings/number.lm2#L16887)
- [`number\float\extF80M_to_f64`](../../docs/core_catalog/bindings/number.lm2#L16892)
- [`number\float\extF80M_to_i32`](../../docs/core_catalog/bindings/number.lm2#L16303)
- [`number\float\extF80M_to_i32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L16255)
- [`number\float\extF80M_to_i64`](../../docs/core_catalog/bindings/number.lm2#L16308)
- [`number\float\extF80M_to_i64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L16260)
- [`number\float\extF80M_to_ui32`](../../docs/core_catalog/bindings/number.lm2#L16313)
- [`number\float\extF80M_to_ui32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L16265)
- [`number\float\extF80M_to_ui64`](../../docs/core_catalog/bindings/number.lm2#L16318)
- [`number\float\extF80M_to_ui64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L16270)
- [`number\float\extF80_roundToInt`](../../docs/core_catalog/bindings/number.lm2#L16086)
- [`number\float\extF80_to_f128`](../../docs/core_catalog/bindings/number.lm2#L16423)
- [`number\float\extF80_to_f16`](../../docs/core_catalog/bindings/number.lm2#L16428)
- [`number\float\extF80_to_f32`](../../docs/core_catalog/bindings/number.lm2#L16433)
- [`number\float\extF80_to_f64`](../../docs/core_catalog/bindings/number.lm2#L16438)
- [`number\float\extF80_to_i32`](../../docs/core_catalog/bindings/number.lm2#L16091)
- [`number\float\extF80_to_i32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L15978)
- [`number\float\extF80_to_i64`](../../docs/core_catalog/bindings/number.lm2#L16096)
- [`number\float\extF80_to_i64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L15983)
- [`number\float\extF80_to_ui32`](../../docs/core_catalog/bindings/number.lm2#L16101)
- [`number\float\extF80_to_ui32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L15988)
- [`number\float\extF80_to_ui64`](../../docs/core_catalog/bindings/number.lm2#L16106)
- [`number\float\extF80_to_ui64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L15993)


<a id="family-f128"></a>
### binary128 format

| Arguments | Meaning and use |
| --- | --- |
| `arg1` | Input number; `M` forms receive the address of an 80-/128-bit representation. |
| `arg2`, `arg3` | For `to_i*`, `to_ui*` and `roundToInt`, `arg2` is rounding mode and `arg3` is `exact` (report inexact results). `_r_minMag` fixes the mode and takes `exact` as `arg2`. |
| `arg2`, `arg4` | For `to_extF80M`/`to_f128M`, `arg2` is output storage; `M_roundToInt` writes through `arg4`. |

- [`number\float\f128M_roundToInt`](../../docs/core_catalog/bindings/number.lm2#L16357)
- [`number\float\f128M_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L16998)
- [`number\float\f128M_to_f16`](../../docs/core_catalog/bindings/number.lm2#L16902)
- [`number\float\f128M_to_f32`](../../docs/core_catalog/bindings/number.lm2#L16907)
- [`number\float\f128M_to_f64`](../../docs/core_catalog/bindings/number.lm2#L16912)
- [`number\float\f128M_to_i32`](../../docs/core_catalog/bindings/number.lm2#L16323)
- [`number\float\f128M_to_i32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L16275)
- [`number\float\f128M_to_i64`](../../docs/core_catalog/bindings/number.lm2#L16328)
- [`number\float\f128M_to_i64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L16280)
- [`number\float\f128M_to_ui32`](../../docs/core_catalog/bindings/number.lm2#L16333)
- [`number\float\f128M_to_ui32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L16285)
- [`number\float\f128M_to_ui64`](../../docs/core_catalog/bindings/number.lm2#L16338)
- [`number\float\f128M_to_ui64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L16290)
- [`number\float\f128_roundToInt`](../../docs/core_catalog/bindings/number.lm2#L16111)
- [`number\float\f128_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L16453)
- [`number\float\f128_to_f16`](../../docs/core_catalog/bindings/number.lm2#L16458)
- [`number\float\f128_to_f32`](../../docs/core_catalog/bindings/number.lm2#L16463)
- [`number\float\f128_to_f64`](../../docs/core_catalog/bindings/number.lm2#L16468)
- [`number\float\f128_to_i32`](../../docs/core_catalog/bindings/number.lm2#L16116)
- [`number\float\f128_to_i32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L15998)
- [`number\float\f128_to_i64`](../../docs/core_catalog/bindings/number.lm2#L16121)
- [`number\float\f128_to_i64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L16003)
- [`number\float\f128_to_ui32`](../../docs/core_catalog/bindings/number.lm2#L16126)
- [`number\float\f128_to_ui32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L16008)
- [`number\float\f128_to_ui64`](../../docs/core_catalog/bindings/number.lm2#L16131)
- [`number\float\f128_to_ui64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L16013)


<a id="family-f16"></a>
### 16-bit representations

| Arguments | Meaning and use |
| --- | --- |
| `arg1` | Input number; `M` forms receive the address of an 80-/128-bit representation. |
| `arg2`, `arg3` | For `to_i*`, `to_ui*` and `roundToInt`, `arg2` is rounding mode and `arg3` is `exact` (report inexact results). `_r_minMag` fixes the mode and takes `exact` as `arg2`. |
| `arg2` | For `to_extF80M`/`to_f128M`, `arg2` is output storage; `M_roundToInt` writes through `arg4`. |
| `h`, `f`, `encoded`, `value` | fp16 input is a 16-bit encoding or float32 value. The `ieee` and `alt` families use their respective 16-bit formats. |

- [`number\float\f16_roundToInt`](../../docs/core_catalog/bindings/number.lm2#L16136)
- [`number\float\f16_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L16483)
- [`number\float\f16_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L16218)
- [`number\float\f16_to_f128`](../../docs/core_catalog/bindings/number.lm2#L16488)
- [`number\float\f16_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L16223)
- [`number\float\f16_to_f32`](../../docs/core_catalog/bindings/number.lm2#L16493)
- [`number\float\f16_to_f64`](../../docs/core_catalog/bindings/number.lm2#L16498)
- [`number\float\f16_to_i32`](../../docs/core_catalog/bindings/number.lm2#L16141)
- [`number\float\f16_to_i32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L16018)
- [`number\float\f16_to_i64`](../../docs/core_catalog/bindings/number.lm2#L16146)
- [`number\float\f16_to_i64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L16023)
- [`number\float\f16_to_ui32`](../../docs/core_catalog/bindings/number.lm2#L16151)
- [`number\float\f16_to_ui32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L16028)
- [`number\float\f16_to_ui64`](../../docs/core_catalog/bindings/number.lm2#L16156)
- [`number\float\f16_to_ui64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L16033)
- [`number\float\fp16_alt_from_fp32_value`](../../docs/core_catalog/bindings/number.lm2#L15720)
- [`number\float\fp16_alt_to_fp32_bits`](../../docs/core_catalog/bindings/number.lm2#L15766)
- [`number\float\fp16_alt_to_fp32_value`](../../docs/core_catalog/bindings/number.lm2#L15771)
- [`number\float\fp16_ieee_from_fp32_value`](../../docs/core_catalog/bindings/number.lm2#L15725)
- [`number\float\fp16_ieee_to_fp32_bits`](../../docs/core_catalog/bindings/number.lm2#L15776)
- [`number\float\fp16_ieee_to_fp32_value`](../../docs/core_catalog/bindings/number.lm2#L15781)
- [`number\float\lmx_fp16_alt_from_float`](../../docs/core_catalog/bindings/number.lm2#L15735)
- [`number\float\lmx_fp16_alt_to_float`](../../docs/core_catalog/bindings/number.lm2#L15751)
- [`number\float\lmx_fp16_ieee_from_float`](../../docs/core_catalog/bindings/number.lm2#L15740)
- [`number\float\lmx_fp16_ieee_to_float`](../../docs/core_catalog/bindings/number.lm2#L15756)

<a id="example-capi_e39a35e284e54833"></a>
#### Example: `number\float\lmx_fp16_ieee_to_float`

Decode IEEE binary16 bit pattern 0x3e00 to the exactly representable float 1.5.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: number\float\fp16\prepared\lmx_fp16_ieee_to_float(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `arg_encoded` | `15872` — The uint16_t IEEE binary16 encoding 0x3e00. |

The example check expects: `1.5`.

[LMX example](../../docs/core_catalog/bindings/numeric_extra_fp16.help.lmx#L46) · [LMX test](../../docs/core_catalog/bindings/numeric_extra_fp16.help.lmx#L62)


<a id="family-f32"></a>
### binary32 format

| Arguments | Meaning and use |
| --- | --- |
| `arg1` | Input number; `M` forms receive the address of an 80-/128-bit representation. |
| `arg2`, `arg3` | For `to_i*`, `to_ui*` and `roundToInt`, `arg2` is rounding mode and `arg3` is `exact` (report inexact results). `_r_minMag` fixes the mode and takes `exact` as `arg2`. |
| `arg2` | For `to_extF80M`/`to_f128M`, `arg2` is output storage; `M_roundToInt` writes through `arg4`. |

- [`number\float\f32_roundToInt`](../../docs/core_catalog/bindings/number.lm2#L16161)
- [`number\float\f32_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L16513)
- [`number\float\f32_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L16228)
- [`number\float\f32_to_f128`](../../docs/core_catalog/bindings/number.lm2#L16518)
- [`number\float\f32_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L16233)
- [`number\float\f32_to_f16`](../../docs/core_catalog/bindings/number.lm2#L16523)
- [`number\float\f32_to_f64`](../../docs/core_catalog/bindings/number.lm2#L16528)
- [`number\float\f32_to_i32`](../../docs/core_catalog/bindings/number.lm2#L16166)
- [`number\float\f32_to_i32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L16038)
- [`number\float\f32_to_i64`](../../docs/core_catalog/bindings/number.lm2#L16171)
- [`number\float\f32_to_i64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L16043)
- [`number\float\f32_to_ui32`](../../docs/core_catalog/bindings/number.lm2#L16176)
- [`number\float\f32_to_ui32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L16048)
- [`number\float\f32_to_ui64`](../../docs/core_catalog/bindings/number.lm2#L16181)
- [`number\float\f32_to_ui64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L16053)


<a id="family-f64"></a>
### binary64 format

| Arguments | Meaning and use |
| --- | --- |
| `arg1` | Input number; `M` forms receive the address of an 80-/128-bit representation. |
| `arg2`, `arg3` | For `to_i*`, `to_ui*` and `roundToInt`, `arg2` is rounding mode and `arg3` is `exact` (report inexact results). `_r_minMag` fixes the mode and takes `exact` as `arg2`. |
| `arg2` | For `to_extF80M`/`to_f128M`, `arg2` is output storage; `M_roundToInt` writes through `arg4`. |

- [`number\float\f64_roundToInt`](../../docs/core_catalog/bindings/number.lm2#L16186)
- [`number\float\f64_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L16543)
- [`number\float\f64_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L16238)
- [`number\float\f64_to_f128`](../../docs/core_catalog/bindings/number.lm2#L16548)
- [`number\float\f64_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L16243)
- [`number\float\f64_to_f16`](../../docs/core_catalog/bindings/number.lm2#L16553)
- [`number\float\f64_to_f32`](../../docs/core_catalog/bindings/number.lm2#L16558)
- [`number\float\f64_to_i32`](../../docs/core_catalog/bindings/number.lm2#L16191)
- [`number\float\f64_to_i32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L16058)
- [`number\float\f64_to_i64`](../../docs/core_catalog/bindings/number.lm2#L16196)
- [`number\float\f64_to_i64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L16063)
- [`number\float\f64_to_ui32`](../../docs/core_catalog/bindings/number.lm2#L16201)
- [`number\float\f64_to_ui32_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L16068)
- [`number\float\f64_to_ui64`](../../docs/core_catalog/bindings/number.lm2#L16206)
- [`number\float\f64_to_ui64_r_minMag`](../../docs/core_catalog/bindings/number.lm2#L16073)


<a id="family-integers"></a>
### Integers

| Arguments | Meaning and use |
| --- | --- |
| `arg1` | Input integer of the indicated signedness and width. |
| `arg2` | In `to_extF80M`/`to_f128M`, output representation storage; other forms return the number by value. |

- [`number\float\i32_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L15881)
- [`number\float\i32_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L15944)
- [`number\float\i32_to_f128`](../../docs/core_catalog/bindings/number.lm2#L15886)
- [`number\float\i32_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L15949)
- [`number\float\i32_to_f16`](../../docs/core_catalog/bindings/number.lm2#L15891)
- [`number\float\i32_to_f32`](../../docs/core_catalog/bindings/number.lm2#L15896)
- [`number\float\i32_to_f64`](../../docs/core_catalog/bindings/number.lm2#L15901)
- [`number\float\i64_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L15912)
- [`number\float\i64_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L15961)
- [`number\float\i64_to_f128`](../../docs/core_catalog/bindings/number.lm2#L15917)
- [`number\float\i64_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L15966)
- [`number\float\i64_to_f16`](../../docs/core_catalog/bindings/number.lm2#L15922)
- [`number\float\i64_to_f32`](../../docs/core_catalog/bindings/number.lm2#L15927)
- [`number\float\i64_to_f64`](../../docs/core_catalog/bindings/number.lm2#L15932)
- [`number\float\ui32_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L17079)
- [`number\float\ui32_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L16369)
- [`number\float\ui32_to_f128`](../../docs/core_catalog/bindings/number.lm2#L17084)
- [`number\float\ui32_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L16374)
- [`number\float\ui32_to_f16`](../../docs/core_catalog/bindings/number.lm2#L17089)
- [`number\float\ui32_to_f32`](../../docs/core_catalog/bindings/number.lm2#L17094)
- [`number\float\ui32_to_f64`](../../docs/core_catalog/bindings/number.lm2#L17099)
- [`number\float\ui64_to_extF80`](../../docs/core_catalog/bindings/number.lm2#L17110)
- [`number\float\ui64_to_extF80M`](../../docs/core_catalog/bindings/number.lm2#L16386)
- [`number\float\ui64_to_f128`](../../docs/core_catalog/bindings/number.lm2#L17115)
- [`number\float\ui64_to_f128M`](../../docs/core_catalog/bindings/number.lm2#L16391)
- [`number\float\ui64_to_f16`](../../docs/core_catalog/bindings/number.lm2#L17120)
- [`number\float\ui64_to_f32`](../../docs/core_catalog/bindings/number.lm2#L17125)
- [`number\float\ui64_to_f64`](../../docs/core_catalog/bindings/number.lm2#L17130)


<a id="purpose-comparison"></a>
## Comparison and number classification


<a id="family-f80-2"></a>
### Extended 80-bit format

**Arguments:** `arg1`, `arg2` — Numbers being compared; `isSignalingNaN` takes only `arg1`. `M` forms receive operands by address.

- [`number\float\extF80M_eq`](../../docs/core_catalog/bindings/number.lm2#L16923)
- [`number\float\extF80M_eq_signaling`](../../docs/core_catalog/bindings/number.lm2#L16928)
- [`number\float\extF80M_isSignalingNaN`](../../docs/core_catalog/bindings/number.lm2#L16877)
- [`number\float\extF80M_le`](../../docs/core_catalog/bindings/number.lm2#L16933)
- [`number\float\extF80M_le_quiet`](../../docs/core_catalog/bindings/number.lm2#L16938)
- [`number\float\extF80M_lt`](../../docs/core_catalog/bindings/number.lm2#L16943)
- [`number\float\extF80M_lt_quiet`](../../docs/core_catalog/bindings/number.lm2#L16948)
- [`number\float\extF80_eq`](../../docs/core_catalog/bindings/number.lm2#L16579)
- [`number\float\extF80_eq_signaling`](../../docs/core_catalog/bindings/number.lm2#L16584)
- [`number\float\extF80_isSignalingNaN`](../../docs/core_catalog/bindings/number.lm2#L16413)
- [`number\float\extF80_le`](../../docs/core_catalog/bindings/number.lm2#L16589)
- [`number\float\extF80_le_quiet`](../../docs/core_catalog/bindings/number.lm2#L16594)
- [`number\float\extF80_lt`](../../docs/core_catalog/bindings/number.lm2#L16599)
- [`number\float\extF80_lt_quiet`](../../docs/core_catalog/bindings/number.lm2#L16604)


<a id="family-f128-2"></a>
### binary128 format

**Arguments:** `arg1`, `arg2` — Numbers being compared; `isSignalingNaN` takes only `arg1`. `M` forms receive operands by address.

- [`number\float\f128M_eq`](../../docs/core_catalog/bindings/number.lm2#L16963)
- [`number\float\f128M_eq_signaling`](../../docs/core_catalog/bindings/number.lm2#L16968)
- [`number\float\f128M_isSignalingNaN`](../../docs/core_catalog/bindings/number.lm2#L16897)
- [`number\float\f128M_le`](../../docs/core_catalog/bindings/number.lm2#L16973)
- [`number\float\f128M_le_quiet`](../../docs/core_catalog/bindings/number.lm2#L16978)
- [`number\float\f128M_lt`](../../docs/core_catalog/bindings/number.lm2#L16983)
- [`number\float\f128M_lt_quiet`](../../docs/core_catalog/bindings/number.lm2#L16988)
- [`number\float\f128_eq`](../../docs/core_catalog/bindings/number.lm2#L16634)
- [`number\float\f128_eq_signaling`](../../docs/core_catalog/bindings/number.lm2#L16639)
- [`number\float\f128_isSignalingNaN`](../../docs/core_catalog/bindings/number.lm2#L16443)
- [`number\float\f128_le`](../../docs/core_catalog/bindings/number.lm2#L16644)
- [`number\float\f128_le_quiet`](../../docs/core_catalog/bindings/number.lm2#L16649)
- [`number\float\f128_lt`](../../docs/core_catalog/bindings/number.lm2#L16654)
- [`number\float\f128_lt_quiet`](../../docs/core_catalog/bindings/number.lm2#L16659)


<a id="family-f16-2"></a>
### 16-bit representations

**Arguments:** `arg1`, `arg2` — Numbers being compared; `isSignalingNaN` takes only `arg1`. `M` forms receive operands by address.

- [`number\float\f16_eq`](../../docs/core_catalog/bindings/number.lm2#L16689)
- [`number\float\f16_eq_signaling`](../../docs/core_catalog/bindings/number.lm2#L16694)
- [`number\float\f16_isSignalingNaN`](../../docs/core_catalog/bindings/number.lm2#L16473)
- [`number\float\f16_le`](../../docs/core_catalog/bindings/number.lm2#L16699)
- [`number\float\f16_le_quiet`](../../docs/core_catalog/bindings/number.lm2#L16704)
- [`number\float\f16_lt`](../../docs/core_catalog/bindings/number.lm2#L16709)
- [`number\float\f16_lt_quiet`](../../docs/core_catalog/bindings/number.lm2#L16714)


<a id="family-f32-2"></a>
### binary32 format

**Arguments:** `arg1`, `arg2` — Numbers being compared; `isSignalingNaN` takes only `arg1`. `M` forms receive operands by address.

- [`number\float\f32_eq`](../../docs/core_catalog/bindings/number.lm2#L16744)
- [`number\float\f32_eq_signaling`](../../docs/core_catalog/bindings/number.lm2#L16749)
- [`number\float\f32_isSignalingNaN`](../../docs/core_catalog/bindings/number.lm2#L16503)
- [`number\float\f32_le`](../../docs/core_catalog/bindings/number.lm2#L16754)
- [`number\float\f32_le_quiet`](../../docs/core_catalog/bindings/number.lm2#L16759)
- [`number\float\f32_lt`](../../docs/core_catalog/bindings/number.lm2#L16764)
- [`number\float\f32_lt_quiet`](../../docs/core_catalog/bindings/number.lm2#L16769)

<a id="example-capi_fd52152f1afd7d6e"></a>
#### Example: `number\float\f32_eq`

Compare binary32 +0 and -0; IEEE equality treats the two zeros as equal.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: number\float\softfloat\prepared\f32_eq(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `arg_arg1` | An admitted float32_t with member v=0x00000000. |
| `arg_arg2` | An admitted float32_t with member v=0x80000000. |

Conditions of this example:

- Resolve the exact float32_t aggregate layout; do not substitute host float arguments. The Boolean result uses the pinned _Bool ABI.

The example check expects: `1`.

[LMX example](../../docs/core_catalog/bindings/numeric_extra_softfloat.help.lmx#L49) · [LMX test](../../docs/core_catalog/bindings/numeric_extra_softfloat.help.lmx#L65)


<a id="family-f64-2"></a>
### binary64 format

**Arguments:** `arg1`, `arg2` — Numbers being compared; `isSignalingNaN` takes only `arg1`. `M` forms receive operands by address.

- [`number\float\f64_eq`](../../docs/core_catalog/bindings/number.lm2#L16799)
- [`number\float\f64_eq_signaling`](../../docs/core_catalog/bindings/number.lm2#L16804)
- [`number\float\f64_isSignalingNaN`](../../docs/core_catalog/bindings/number.lm2#L16533)
- [`number\float\f64_le`](../../docs/core_catalog/bindings/number.lm2#L16809)
- [`number\float\f64_le_quiet`](../../docs/core_catalog/bindings/number.lm2#L16814)
- [`number\float\f64_lt`](../../docs/core_catalog/bindings/number.lm2#L16819)
- [`number\float\f64_lt_quiet`](../../docs/core_catalog/bindings/number.lm2#L16824)


<a id="purpose-arithmetic"></a>
## Arithmetic

SoftFloat rounding mode and exception flags belong to its software arithmetic. After a calculation, flags indicate conditions such as an inexact result, overflow or division by zero.


<a id="family-f80-3"></a>
### Extended 80-bit format

| Arguments | Meaning and use |
| --- | --- |
| `arg1`, `arg2` | First and second operands. `M` forms receive representation addresses. |
| `arg3` | In ordinary `mulAdd`, `arg3` is the third addend. In `M_add/sub/mul/div/rem`, `arg3` is output; in `M_mulAdd`, the third value is `arg3` and output is `arg4`. |

- [`number\float\extF80M_add`](../../docs/core_catalog/bindings/number.lm2#L17010)
- [`number\float\extF80M_div`](../../docs/core_catalog/bindings/number.lm2#L17015)
- [`number\float\extF80M_mul`](../../docs/core_catalog/bindings/number.lm2#L17020)
- [`number\float\extF80M_rem`](../../docs/core_catalog/bindings/number.lm2#L17025)
- [`number\float\extF80M_sub`](../../docs/core_catalog/bindings/number.lm2#L17030)
- [`number\float\extF80_add`](../../docs/core_catalog/bindings/number.lm2#L16569)
- [`number\float\extF80_div`](../../docs/core_catalog/bindings/number.lm2#L16574)
- [`number\float\extF80_mul`](../../docs/core_catalog/bindings/number.lm2#L16609)
- [`number\float\extF80_rem`](../../docs/core_catalog/bindings/number.lm2#L16614)
- [`number\float\extF80_sub`](../../docs/core_catalog/bindings/number.lm2#L16619)


<a id="family-f128-3"></a>
### binary128 format

| Arguments | Meaning and use |
| --- | --- |
| `arg1`, `arg2` | First and second operands. `M` forms receive representation addresses. |
| `arg3`, `arg4` | In ordinary `mulAdd`, `arg3` is the third addend. In `M_add/sub/mul/div/rem`, `arg3` is output; in `M_mulAdd`, the third value is `arg3` and output is `arg4`. |

- [`number\float\f128M_add`](../../docs/core_catalog/bindings/number.lm2#L17035)
- [`number\float\f128M_div`](../../docs/core_catalog/bindings/number.lm2#L17040)
- [`number\float\f128M_mul`](../../docs/core_catalog/bindings/number.lm2#L17045)
- [`number\float\f128M_mulAdd`](../../docs/core_catalog/bindings/number.lm2#L17068)
- [`number\float\f128M_rem`](../../docs/core_catalog/bindings/number.lm2#L17050)
- [`number\float\f128M_sub`](../../docs/core_catalog/bindings/number.lm2#L17055)
- [`number\float\f128_add`](../../docs/core_catalog/bindings/number.lm2#L16624)
- [`number\float\f128_div`](../../docs/core_catalog/bindings/number.lm2#L16629)
- [`number\float\f128_mul`](../../docs/core_catalog/bindings/number.lm2#L16664)
- [`number\float\f128_mulAdd`](../../docs/core_catalog/bindings/number.lm2#L16851)
- [`number\float\f128_rem`](../../docs/core_catalog/bindings/number.lm2#L16669)
- [`number\float\f128_sub`](../../docs/core_catalog/bindings/number.lm2#L16674)


<a id="family-f16-3"></a>
### 16-bit representations

| Arguments | Meaning and use |
| --- | --- |
| `arg1`, `arg2` | First and second operands. `M` forms receive representation addresses. |
| `arg3` | In ordinary `mulAdd`, `arg3` is the third addend. In `M_add/sub/mul/div/rem`, `arg3` is output; in `M_mulAdd`, the third value is `arg3` and output is `arg4`. |

- [`number\float\f16_add`](../../docs/core_catalog/bindings/number.lm2#L16679)
- [`number\float\f16_div`](../../docs/core_catalog/bindings/number.lm2#L16684)
- [`number\float\f16_mul`](../../docs/core_catalog/bindings/number.lm2#L16719)
- [`number\float\f16_mulAdd`](../../docs/core_catalog/bindings/number.lm2#L16856)
- [`number\float\f16_rem`](../../docs/core_catalog/bindings/number.lm2#L16724)
- [`number\float\f16_sub`](../../docs/core_catalog/bindings/number.lm2#L16729)


<a id="family-f32-3"></a>
### binary32 format

| Arguments | Meaning and use |
| --- | --- |
| `arg1`, `arg2` | First and second operands. `M` forms receive representation addresses. |
| `arg3` | In ordinary `mulAdd`, `arg3` is the third addend. In `M_add/sub/mul/div/rem`, `arg3` is output; in `M_mulAdd`, the third value is `arg3` and output is `arg4`. |

- [`number\float\f32_add`](../../docs/core_catalog/bindings/number.lm2#L16734)
- [`number\float\f32_div`](../../docs/core_catalog/bindings/number.lm2#L16739)
- [`number\float\f32_mul`](../../docs/core_catalog/bindings/number.lm2#L16774)
- [`number\float\f32_mulAdd`](../../docs/core_catalog/bindings/number.lm2#L16861)
- [`number\float\f32_rem`](../../docs/core_catalog/bindings/number.lm2#L16779)
- [`number\float\f32_sub`](../../docs/core_catalog/bindings/number.lm2#L16784)


<a id="family-f64-3"></a>
### binary64 format

| Arguments | Meaning and use |
| --- | --- |
| `arg1`, `arg2` | First and second operands. `M` forms receive representation addresses. |
| `arg3` | In ordinary `mulAdd`, `arg3` is the third addend. In `M_add/sub/mul/div/rem`, `arg3` is output; in `M_mulAdd`, the third value is `arg3` and output is `arg4`. |

- [`number\float\f64_add`](../../docs/core_catalog/bindings/number.lm2#L16789)
- [`number\float\f64_div`](../../docs/core_catalog/bindings/number.lm2#L16794)
- [`number\float\f64_mul`](../../docs/core_catalog/bindings/number.lm2#L16829)
- [`number\float\f64_mulAdd`](../../docs/core_catalog/bindings/number.lm2#L16866)
- [`number\float\f64_rem`](../../docs/core_catalog/bindings/number.lm2#L16834)
- [`number\float\f64_sub`](../../docs/core_catalog/bindings/number.lm2#L16839)


<a id="purpose-transcendental"></a>
## Powers, roots and special functions

| Arguments | Meaning and use |
| --- | --- |
| `arg1` | Number whose square root is computed. |
| `arg2` | Output representation in `extF80M_sqrt` and `f128M_sqrt`; other forms return the value directly. |

- [`number\float\extF80M_sqrt`](../../docs/core_catalog/bindings/number.lm2#L16953)
- [`number\float\extF80_sqrt`](../../docs/core_catalog/bindings/number.lm2#L16418)
- [`number\float\f128M_sqrt`](../../docs/core_catalog/bindings/number.lm2#L16993)
- [`number\float\f128_sqrt`](../../docs/core_catalog/bindings/number.lm2#L16448)
- [`number\float\f16_sqrt`](../../docs/core_catalog/bindings/number.lm2#L16478)
- [`number\float\f32_sqrt`](../../docs/core_catalog/bindings/number.lm2#L16508)
- [`number\float\f64_sqrt`](../../docs/core_catalog/bindings/number.lm2#L16538)

<a id="purpose-context"></a>
## Contexts, memory and diagnostics

**Arguments:** `arg1` — IEEE 754 flag bitmask added to the current SoftFloat exception state.

- [`number\float\softfloat_raiseFlags`](../../docs/core_catalog/bindings/number.lm2#L16402)

[All operator groups](../operators.en.md)
