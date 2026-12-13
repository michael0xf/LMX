# numeric_extra:libfixmath — method reference

Pinned source version: `snapshot aa19cbf9142c`. License: MIT.

<a id="example"></a>
## LMX example · `fix16_to_float`

Q16.16 reserves 16 binary digits for the fractional part. Convert the raw integer 98304 to a floating-point value.

```lm2
DecodeFixed:
    return: float
    run:
        number\fixed\libfixmath\fix16_t: encoded := 98304
        return: number\fixed\libfixmath\fix16_to_float(encoded)
```

Dividing by 65536 gives 1.5, the value returned by the conversion.

[`fix16_to_float`](#method-capi_1dd2bf772f44f74d)

## Practical examples

- [A vector length in fixed point](#scenario-more_science_fixed_point_distance)

## Function examples

[`fix16_ceil`](#worked-capi_5c0074ee8322ff16) · [`fix16_cos`](#worked-capi_f2280b5d9af141f7) · [`fix16_exp`](#worked-capi_e5be00fd202178d4) · [`fix16_from_int`](#worked-capi_cd4c00569622717f)

[`fix16_max`](#worked-capi_f1fe33966d5d494f) · [`fix16_sq`](#worked-capi_0516cccff336be1e) · [`fract32_create`](#worked-capi_618bdcb3cef9e74d) · [`uint32_log2`](#worked-capi_f94f26a077d4e61b)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_f581149da0d44ac4"></a>
## `fix16_abs`

Macro for defining fix16_t constant values. The functions above can't be used from e.g. global variable initializers, and their names are quite long also. This macro is useful for constants springled alongside code, e.g. F16(1.234).

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `fix16_t` | 16.16 fixed-point value used for absolute value. † |

**LMX result type:** `fix16_t`.

```c
static inline fix16_t fix16_abs ( fix16_t x )
```

**Native result:** `fix16_t`.

**Call shape [`fix16_abs`](../number.lm2#L12679):**

```lm2
number\fixed\libfixmath\fix16_abs(input_x)
```

<details>
<summary>Details from the library documentation</summary>

Note that the argument is evaluated multiple times, and also otherwise
you should only use this for constant values. For runtime-conversions,
use the functions above.

</details>

**Implementation in header:** [fix16.h:106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-106) · [LMX adapter: number.lm2:12671](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12671)

Source: [fix16.h:95](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-95) · [LMX adapter: number.lm2:12671](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12671) · [fix16.h:106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-106) · [LMX adapter: number.lm2:12671](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12671)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [C source: fix16.h:106 (libfixmath: fix16_abs)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-106) · [LMX adapter: number.lm2:12671](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12671)


<a id="method-capi_6054a6a29935a63c"></a>
## `fix16_acos`

Returns the arccosine of the given fix16_t.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `inValue` | `fix16_t` | 16.16 operand of the inverse trigonometric function, whose result is an angle in radians. † |

**LMX result type:** `fix16_t`.

```c
extern fix16_t fix16_acos ( fix16_t inValue ) FIXMATH_FUNC_ATTRS
```

**Native result:** `fix16_t`.

**Call shape [`fix16_acos`](../number.lm2#L12607):**

```lm2
number\fixed\libfixmath\fix16_acos(input_inValue)
```

**C implementation:** [fix16_trig.c:156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_trig.c&lang=en#line-156)

Source: [fix16.h:188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-188) · [LMX adapter: number.lm2:12601](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12601) · [fix16.h:190](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-190) · [LMX adapter: number.lm2:12601](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12601)

**Further reading:** [DevDocs: acos (related C operation)](https://devdocs.io/c/numeric/math/acos) · [Wikipedia: Inverse trigonometric functions](https://en.wikipedia.org/wiki/Inverse_trigonometric_functions) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [C source: fix16.h:190 (libfixmath: fix16_acos)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-190) · [LMX adapter: number.lm2:12601](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12601)


<a id="method-capi_be05e5e850bf4240"></a>
## `fix16_add`

Subtraction and addition with overflow detection. The versions without overflow detection are inlined in the header.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `fix16_t` | Signed 16.16 fixed-point addend. † |
| `b` | `fix16_t` | Signed 16.16 fixed-point addend. † |

**LMX result type:** `fix16_t`.

```c
extern fix16_t fix16_add ( fix16_t a , fix16_t b ) FIXMATH_FUNC_ATTRS
```

**Native result:** `fix16_t`.

**Call shape [`fix16_add`](../number.lm2#L12508):**

```lm2
number\fixed\libfixmath\fix16_add(input_a input_b)
```

**C implementation:** [fix16.c:9](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=en#line-9)

**Implementation in header:** [fix16.h:122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-122) · [LMX adapter: number.lm2:12499](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12499)

Source: [fix16.c:5](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=en#line-5) · [fix16.h:127](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-127) · [LMX adapter: number.lm2:12499](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12499)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [C source: fix16.h:127 (libfixmath: fix16_add)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-127) · [LMX adapter: number.lm2:12499](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12499)


<a id="method-capi_30833f9368e6b123"></a>
## `fix16_asin`

Returns the arcsine of the given fix16_t.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `inValue` | `fix16_t` | 16.16 operand of the inverse trigonometric function, whose result is an angle in radians. † |

**LMX result type:** `fix16_t`.

```c
extern fix16_t fix16_asin ( fix16_t inValue ) FIXMATH_FUNC_ATTRS
```

**Native result:** `fix16_t`.

**Call shape [`fix16_asin`](../number.lm2#L12613):**

```lm2
number\fixed\libfixmath\fix16_asin(input_inValue)
```

**C implementation:** [fix16_trig.c:134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_trig.c&lang=en#line-134)

Source: [fix16.h:184](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-184) · [LMX adapter: number.lm2:12601](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12601) · [fix16.h:186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-186) · [LMX adapter: number.lm2:12601](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12601)

**Further reading:** [DevDocs: asin (related C operation)](https://devdocs.io/c/numeric/math/asin) · [Wikipedia: Inverse trigonometric functions](https://en.wikipedia.org/wiki/Inverse_trigonometric_functions) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [C source: fix16.h:186 (libfixmath: fix16_asin)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-186) · [LMX adapter: number.lm2:12601](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12601)


<a id="method-capi_2eb2d97760baedd6"></a>
## `fix16_atan`

Returns the arctangent of the given fix16_t.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `inValue` | `fix16_t` | 16.16 operand of the inverse trigonometric function, whose result is an angle in radians. † |

**LMX result type:** `fix16_t`.

```c
extern fix16_t fix16_atan ( fix16_t inValue ) FIXMATH_FUNC_ATTRS
```

**Native result:** `fix16_t`.

**Call shape [`fix16_atan`](../number.lm2#L12619):**

```lm2
number\fixed\libfixmath\fix16_atan(input_inValue)
```

**C implementation:** [fix16_trig.c:230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_trig.c&lang=en#line-230)

Source: [fix16.h:192](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-192) · [LMX adapter: number.lm2:12601](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12601) · [fix16.h:194](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-194) · [LMX adapter: number.lm2:12601](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12601)

**Further reading:** [DevDocs: atan (related C operation)](https://devdocs.io/c/numeric/math/atan) · [Wikipedia: Inverse trigonometric functions](https://en.wikipedia.org/wiki/Inverse_trigonometric_functions) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [C source: fix16.h:194 (libfixmath: fix16_atan)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-194) · [LMX adapter: number.lm2:12601](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12601)


<a id="method-capi_faa89674796e4407"></a>
## `fix16_atan2`

Returns the arctangent of inY/inX.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `inY` | `fix16_t` | Horizontal (inX) or vertical (inY) component determining the quadrant-aware angle. † |
| `inX` | `fix16_t` | Horizontal (inX) or vertical (inY) component determining the quadrant-aware angle. † |

**LMX result type:** `fix16_t`.

```c
extern fix16_t fix16_atan2 ( fix16_t inY , fix16_t inX ) FIXMATH_FUNC_ATTRS
```

**Native result:** `fix16_t`.

**Call shape [`fix16_atan2`](../number.lm2#L12649):**

```lm2
number\fixed\libfixmath\fix16_atan2(input_inY input_inX)
```

**C implementation:** [fix16_trig.c:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_trig.c&lang=en#line-161)

Source: [fix16.h:196](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-196) · [LMX adapter: number.lm2:12641](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12641) · [fix16.h:198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-198) · [LMX adapter: number.lm2:12641](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12641)

**Further reading:** [DevDocs: atan2 (related C operation)](https://devdocs.io/c/numeric/math/atan2) · [Wikipedia: Inverse trigonometric functions](https://en.wikipedia.org/wiki/Inverse_trigonometric_functions) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [C source: fix16.h:198 (libfixmath: fix16_atan2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-198) · [LMX adapter: number.lm2:12641](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12641)


<a id="method-capi_5c0074ee8322ff16"></a>
## `fix16_ceil`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `fix16_t` | 16.16 fixed-point value used for upward integral rounding. † |

**LMX result type:** `fix16_t`.

```c
static inline fix16_t fix16_ceil ( fix16_t x )
```

**Native result:** `fix16_t`.

**Call shape [`fix16_ceil`](../number.lm2#L12684):**

```lm2
number\fixed\libfixmath\fix16_ceil(input_x)
```

<a id="worked-capi_5c0074ee8322ff16"></a>
**LMX example · `fix16_ceil`**

Collect the inputs of `fix16_ceil` in one method description.

```lm2
ReadFix16Ceil:
    number\fixed\libfixmath\fix16_t: x
    return: number\fixed\libfixmath\fix16_t
    run:
        return: number\fixed\libfixmath\fix16_ceil(x)
```

Calling `run` yields a `fix16_t` value that another method of the same input type can receive.

**Implementation in header:** [fix16.h:110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-110) · [LMX adapter: number.lm2:12671](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12671)

Source: [fix16.h:110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-110) · [LMX adapter: number.lm2:12671](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12671)

**Further reading:** [DevDocs: ceil (related C operation)](https://devdocs.io/c/numeric/math/ceil) · [Wikipedia: Rounding](https://en.wikipedia.org/wiki/Rounding) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [C source: fix16.h:110 (libfixmath: fix16_ceil)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-110) · [LMX adapter: number.lm2:12671](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12671)


<a id="method-capi_bfe4e31e1a1a5f32"></a>
## `fix16_clamp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `fix16_t` | 16.16 value clamped to the closed interval from lo to hi. † |
| `lo` | `fix16_t` | Lower (lo) or upper (hi) bound of the clamping interval. † |
| `hi` | `fix16_t` | Lower (lo) or upper (hi) bound of the clamping interval. † |

**LMX result type:** `fix16_t`.

```c
static inline fix16_t fix16_clamp ( fix16_t x , fix16_t lo , fix16_t hi )
```

**Native result:** `fix16_t`.

**Call shape [`fix16_clamp`](../number.lm2#L12720):**

```lm2
number\fixed\libfixmath\fix16_clamp(input_x input_lo input_hi)
```

**Implementation in header:** [fix16.h:116](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-116) · [LMX adapter: number.lm2:12711](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12711)

Source: [fix16.h:116](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-116) · [LMX adapter: number.lm2:12711](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12711)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [C source: fix16.h:116 (libfixmath: fix16_clamp)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-116) · [LMX adapter: number.lm2:12711](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12711)


<a id="method-capi_f2280b5d9af141f7"></a>
## `fix16_cos`

Returns the cosine of the given fix16_t.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `inAngle` | `fix16_t` | Angle in radians represented as a signed 16.16 fixed-point value. † |

**LMX result type:** `fix16_t`.

```c
extern fix16_t fix16_cos ( fix16_t inAngle ) FIXMATH_FUNC_ATTRS
```

**Native result:** `fix16_t`.

**Call shape [`fix16_cos`](../number.lm2#L12546):**

```lm2
number\fixed\libfixmath\fix16_cos(input_inAngle)
```

<a id="worked-capi_f2280b5d9af141f7"></a>
**LMX example · `fix16_cos`**

Collect the inputs of `fix16_cos` in one method description.

```lm2
ReadFix16Cos:
    number\fixed\libfixmath\fix16_t: inAngle
    return: number\fixed\libfixmath\fix16_t
    run:
        return: number\fixed\libfixmath\fix16_cos(inAngle)
```

Calling `run` yields a `fix16_t` value that another method of the same input type can receive.

**C implementation:** [fix16_trig.c:118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_trig.c&lang=en#line-118)

Source: [fix16.h:176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-176) · [LMX adapter: number.lm2:12540](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12540) · [fix16.h:178](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-178) · [LMX adapter: number.lm2:12540](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12540)

**Further reading:** [DevDocs: cos (related C operation)](https://devdocs.io/c/numeric/math/cos) · [Wikipedia: Trigonometric functions](https://en.wikipedia.org/wiki/Trigonometric_functions) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [C source: fix16.h:178 (libfixmath: fix16_cos)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-178) · [LMX adapter: number.lm2:12540](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12540)


<a id="method-capi_4ced96fa229099f7"></a>
## `fix16_deg_to_rad`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `degrees` | `fix16_t` | Angle in degrees, encoded in 16.16 fixed point, to convert to radians. † |

**LMX result type:** `fix16_t`.

```c
static inline fix16_t fix16_deg_to_rad ( fix16_t degrees )
```

**Native result:** `fix16_t`.

**Call shape [`fix16_deg_to_rad`](../number.lm2#L12536):**

```lm2
number\fixed\libfixmath\fix16_deg_to_rad(input_degrees)
```

**Implementation in header:** [fix16.h:205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-205) · [LMX adapter: number.lm2:12531](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12531)

Source: [fix16.h:205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-205) · [LMX adapter: number.lm2:12531](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12531)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [C source: fix16.h:205 (libfixmath: fix16_deg_to_rad)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-205) · [LMX adapter: number.lm2:12531](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12531)


<a id="method-capi_472d068a83364174"></a>
## `fix16_div`

Divides the first given fix16_t by the second and returns the result.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `inArg0` | `fix16_t` | Signed 16.16 fixed-point operand in inArg0 divided by inArg1. † |
| `inArg1` | `fix16_t` | Signed 16.16 fixed-point operand in inArg0 divided by inArg1. † |

**LMX result type:** `fix16_t`.

```c
extern fix16_t fix16_div ( fix16_t inArg0 , fix16_t inArg1 ) FIXMATH_FUNC_ATTRS
```

**Native result:** `fix16_t`.

**Call shape [`fix16_div`](../number.lm2#L12576):**

```lm2
number\fixed\libfixmath\fix16_div(input_inArg0 input_inArg1)
```

<details>
<summary>Details from the library documentation</summary>

Alternative 32-bit implementation of fix16_div. Fastest on e.g. Atmel AVR.
This does the division manually, and is therefore good for processors that
do not have hardware division.

</details>

**C implementation — source variants:** [fix16.c:293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=en#line-293) · [fix16.c:379](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=en#line-379)

Source: [fix16.c:374](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=en#line-374) · [fix16.h:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-140) · [LMX adapter: number.lm2:12568](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12568) · [fix16.h:142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-142) · [LMX adapter: number.lm2:12568](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12568)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [C source: fix16.h:142 (libfixmath: fix16_div)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-142) · [LMX adapter: number.lm2:12568](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12568)


<a id="method-capi_e5be00fd202178d4"></a>
## `fix16_exp`

Returns the exponent (e^) of the given fix16_t.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `inValue` | `fix16_t` | 16.16 fixed-point value used for exponential e^x. † |

**LMX result type:** `fix16_t`.

```c
extern fix16_t fix16_exp ( fix16_t inValue ) FIXMATH_FUNC_ATTRS
```

**Native result:** `fix16_t`.

**Call shape [`fix16_exp`](../number.lm2#L12625):**

```lm2
number\fixed\libfixmath\fix16_exp(input_inValue)
```

<a id="worked-capi_e5be00fd202178d4"></a>
**LMX example · `fix16_exp`**

Collect the inputs of `fix16_exp` in one method description.

```lm2
ReadFix16Exp:
    number\fixed\libfixmath\fix16_t: inValue
    return: number\fixed\libfixmath\fix16_t
    run:
        return: number\fixed\libfixmath\fix16_exp(inValue)
```

Calling `run` yields a `fix16_t` value that another method of the same input type can receive.

**C implementation:** [fix16_exp.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_exp.c&lang=en#line-17)

Source: [fix16.h:219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-219) · [LMX adapter: number.lm2:12601](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12601) · [fix16.h:221](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-221) · [LMX adapter: number.lm2:12601](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12601)

**Further reading:** [DevDocs: exp (related C operation)](https://devdocs.io/c/numeric/math/exp) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [C source: fix16.h:221 (libfixmath: fix16_exp)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-221) · [LMX adapter: number.lm2:12601](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12601)


<a id="method-capi_c3a4ffc35ab3cc8a"></a>
## `fix16_floor`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `fix16_t` | 16.16 fixed-point value used for downward integral rounding. † |

**LMX result type:** `fix16_t`.

```c
static inline fix16_t fix16_floor ( fix16_t x )
```

**Native result:** `fix16_t`.

**Call shape [`fix16_floor`](../number.lm2#L12689):**

```lm2
number\fixed\libfixmath\fix16_floor(input_x)
```

**Implementation in header:** [fix16.h:108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-108) · [LMX adapter: number.lm2:12671](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12671)

Source: [fix16.h:108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-108) · [LMX adapter: number.lm2:12671](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12671)

**Further reading:** [DevDocs: floor (related C operation)](https://devdocs.io/c/numeric/math/floor) · [Wikipedia: Rounding](https://en.wikipedia.org/wiki/Rounding) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [C source: fix16.h:108 (libfixmath: fix16_floor)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-108) · [LMX adapter: number.lm2:12671](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12671)


<a id="method-capi_0b74335b08296221"></a>
## `fix16_from_dbl`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `double` | Native numeric value to encode in signed 16.16 fixed point. † |

**LMX result type:** `fix16_t`.

```c
static inline fix16_t fix16_from_dbl ( double a )
```

**Native result:** `fix16_t`.

**Call shape [`fix16_from_dbl`](../number.lm2#L12457):**

```lm2
number\fixed\libfixmath\fix16_from_dbl(input_a)
```

**Implementation in header:** [fix16.h:85](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-85) · [LMX adapter: number.lm2:12452](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12452)

Source: [fix16.h:85](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-85) · [LMX adapter: number.lm2:12452](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12452)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [C source: fix16.h:85 (libfixmath: fix16_from_dbl)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-85) · [LMX adapter: number.lm2:12452](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12452)


<a id="method-capi_cb945eb05321070c"></a>
## `fix16_from_float`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `float` | Native numeric value to encode in signed 16.16 fixed point. † |

**LMX result type:** `fix16_t`.

```c
static inline fix16_t fix16_from_float ( float a )
```

**Native result:** `fix16_t`.

**Call shape [`fix16_from_float`](../number.lm2#L12754):**

```lm2
number\fixed\libfixmath\fix16_from_float(input_a)
```

**Implementation in header:** [fix16.h:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-76) · [LMX adapter: number.lm2:12749](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12749)

Source: [fix16.h:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-76) · [LMX adapter: number.lm2:12749](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12749)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [C source: fix16.h:76 (libfixmath: fix16_from_float)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-76) · [LMX adapter: number.lm2:12749](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12749)


<a id="method-capi_cd4c00569622717f"></a>
## `fix16_from_int`

Conversion functions between fix16_t and float/integer. These are inlined to allow compiler to optimize away constant numbers

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `int` | Native numeric value to encode in signed 16.16 fixed point. † |

**LMX result type:** `fix16_t`.

```c
static inline fix16_t fix16_from_int ( int a )
```

**Native result:** `fix16_t`.

**Call shape [`fix16_from_int`](../number.lm2#L12788):**

```lm2
number\fixed\libfixmath\fix16_from_int(input_a)
```

<a id="worked-capi_cd4c00569622717f"></a>
**LMX example · `fix16_from_int`**

Collect the inputs of `fix16_from_int` in one method description.

```lm2
ReadFix16FromInt:
    int: a
    return: number\fixed\libfixmath\fix16_t
    run:
        return: number\fixed\libfixmath\fix16_from_int(a)
```

Calling `run` yields a `fix16_t` value that another method of the same input type can receive.

**Implementation in header:** [fix16.h:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-57) · [LMX adapter: number.lm2:12781](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12781)

Source: [fix16.h:54](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-54) · [LMX adapter: number.lm2:12781](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12781) · [fix16.h:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-57) · [LMX adapter: number.lm2:12781](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12781)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [C source: fix16.h:57 (libfixmath: fix16_from_int)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-57) · [LMX adapter: number.lm2:12781](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12781)


<a id="method-capi_98f8c7b426021d21"></a>
## `fix16_from_str`

Convert string to a fix16_t value Ignores spaces at beginning and end. Returns fix16_overflow if value is too large or there were garbage characters.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buf` | `const: @char` | Decimal text parsed into a signed 16.16 value. † |

**LMX result type:** `fix16_t`.

```c
extern fix16_t fix16_from_str ( const char * buf )
```

**Native result:** `fix16_t`.

**Call shape [`fix16_from_str`](../number.lm2#L12447):**

```lm2
number\fixed\libfixmath\fix16_from_str(input_buf)
```

**C implementation:** [fix16_str.c:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_str.c&lang=en#line-76)

Source: [fix16.h:240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-240) · [LMX adapter: number.lm2:12440](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12440) · [fix16.h:244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-244) · [LMX adapter: number.lm2:12440](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12440)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [C source: fix16.h:244 (libfixmath: fix16_from_str)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-244) · [LMX adapter: number.lm2:12440](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12440)


<a id="method-capi_55ece7578072760e"></a>
## `fix16_lerp16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `inArg0` | `fix16_t` | First (inArg0) or second (inArg1) endpoint of linear interpolation. † |
| `inArg1` | `fix16_t` | First (inArg0) or second (inArg1) endpoint of linear interpolation. † |
| `inFract` | `uint16_t` | Unsigned fractional weight toward inArg1, using the bit width selected by this interpolation variant. † |

**LMX result type:** `fix16_t`.

```c
extern fix16_t fix16_lerp16 ( fix16_t inArg0 , fix16_t inArg1 , uint16_t inFract ) FIXMATH_FUNC_ATTRS
```

**Native result:** `fix16_t`.

**Call shape [`fix16_lerp16`](../number.lm2#L12803):**

```lm2
number\fixed\libfixmath\fix16_lerp16(input_inArg0 input_inArg1 input_inFract)
```

**C implementation:** [fix16.c:510](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=en#line-510)

Source: [fix16.h:163](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-163) · [LMX adapter: number.lm2:12793](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12793)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [C source: fix16.h:163 (libfixmath: fix16_lerp16)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-163) · [LMX adapter: number.lm2:12793](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12793)


<a id="method-capi_5dcf640c7bc03370"></a>
## `fix16_lerp32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `inArg0` | `fix16_t` | First (inArg0) or second (inArg1) endpoint of linear interpolation. † |
| `inArg1` | `fix16_t` | First (inArg0) or second (inArg1) endpoint of linear interpolation. † |
| `inFract` | `uint32_t` | Unsigned fractional weight toward inArg1, using the bit width selected by this interpolation variant. † |

**LMX result type:** `fix16_t`.

```c
extern fix16_t fix16_lerp32 ( fix16_t inArg0 , fix16_t inArg1 , uint32_t inFract ) FIXMATH_FUNC_ATTRS
```

**Native result:** `fix16_t`.

**Call shape [`fix16_lerp32`](../number.lm2#L12818):**

```lm2
number\fixed\libfixmath\fix16_lerp32(input_inArg0 input_inArg1 input_inFract)
```

**C implementation:** [fix16.c:518](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=en#line-518)

Source: [fix16.h:164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-164) · [LMX adapter: number.lm2:12808](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12808)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [C source: fix16.h:164 (libfixmath: fix16_lerp32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-164) · [LMX adapter: number.lm2:12808](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12808)


<a id="method-capi_6a73e0cff94b57dd"></a>
## `fix16_lerp8`

Returns the linear interpolation: (inArg0 * (1 - inFract)) + (inArg1 * inFract)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `inArg0` | `fix16_t` | First (inArg0) or second (inArg1) endpoint of linear interpolation. † |
| `inArg1` | `fix16_t` | First (inArg0) or second (inArg1) endpoint of linear interpolation. † |
| `inFract` | `uint8_t` | Unsigned fractional weight toward inArg1, using the bit width selected by this interpolation variant. † |

**LMX result type:** `fix16_t`.

```c
extern fix16_t fix16_lerp8 ( fix16_t inArg0 , fix16_t inArg1 , uint8_t inFract ) FIXMATH_FUNC_ATTRS
```

**Native result:** `fix16_t`.

**Call shape [`fix16_lerp8`](../number.lm2#L12834):**

```lm2
number\fixed\libfixmath\fix16_lerp8(input_inArg0 input_inArg1 input_inFract)
```

**C implementation:** [fix16.c:502](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=en#line-502)

Source: [fix16.h:160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-160) · [LMX adapter: number.lm2:12823](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12823) · [fix16.h:162](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-162) · [LMX adapter: number.lm2:12823](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12823)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [C source: fix16.h:162 (libfixmath: fix16_lerp8)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-162) · [LMX adapter: number.lm2:12823](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12823)


<a id="method-capi_bd92956fb2a056d2"></a>
## `fix16_log`

Returns the natural logarithm of the given fix16_t.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `inValue` | `fix16_t` | 16.16 fixed-point value used for natural logarithm. † |

**LMX result type:** `fix16_t`.

```c
extern fix16_t fix16_log ( fix16_t inValue ) FIXMATH_FUNC_ATTRS
```

**Native result:** `fix16_t`.

**Call shape [`fix16_log`](../number.lm2#L12631):**

```lm2
number\fixed\libfixmath\fix16_log(input_inValue)
```

**C implementation:** [fix16_exp.c:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_exp.c&lang=en#line-73)

Source: [fix16.h:223](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-223) · [LMX adapter: number.lm2:12601](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12601) · [fix16.h:225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-225) · [LMX adapter: number.lm2:12601](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12601)

**Further reading:** [DevDocs: log (related C operation)](https://devdocs.io/c/numeric/math/log) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [C source: fix16.h:225 (libfixmath: fix16_log)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-225) · [LMX adapter: number.lm2:12601](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12601)


<a id="method-capi_ea6f20bd7953971d"></a>
## `fix16_log2`

Returns the base 2 logarithm of the given fix16_t.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `fix16_t` | 16.16 fixed-point value used for base-two logarithm. † |

**LMX result type:** `fix16_t`.

```c
extern fix16_t fix16_log2 ( fix16_t x ) FIXMATH_FUNC_ATTRS
```

**Native result:** `fix16_t`.

**Call shape [`fix16_log2`](../number.lm2#L12695):**

```lm2
number\fixed\libfixmath\fix16_log2(input_x)
```

<details>
<summary>Details from the library documentation</summary>

calculates the log base 2 of input.
Note that negative inputs are invalid! (will return fix16_overflow, since there are no exceptions)

i.e. 2 to the power output = input.
It's equivalent to the log or ln functions, except it uses base 2 instead of base 10 or base e.
This is useful as binary things like this are easy for binary devices, like modern microprocessros, to calculate.

This can be used as a helper function to calculate powers with non-integer powers and/or bases.

</details>

**C implementation:** [fix16_exp.c:177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_exp.c&lang=en#line-177)

Source: [fix16_exp.c:167](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_exp.c&lang=en#line-167) · [fix16.h:227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-227) · [LMX adapter: number.lm2:12671](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12671) · [fix16.h:229](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-229) · [LMX adapter: number.lm2:12671](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12671)

**Further reading:** [DevDocs: log2 (related C operation)](https://devdocs.io/c/numeric/math/log2) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [C source: fix16.h:229 (libfixmath: fix16_log2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-229) · [LMX adapter: number.lm2:12671](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12671)


<a id="method-capi_f1fe33966d5d494f"></a>
## `fix16_max`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `fix16_t` | 16.16 fixed-point value used for maximum comparison. † |
| `y` | `fix16_t` | 16.16 fixed-point value used for maximum comparison. † |

**LMX result type:** `fix16_t`.

```c
static inline fix16_t fix16_max ( fix16_t x , fix16_t y )
```

**Native result:** `fix16_t`.

**Call shape [`fix16_max`](../number.lm2#L12731):**

```lm2
number\fixed\libfixmath\fix16_max(input_x input_y)
```

<a id="worked-capi_f1fe33966d5d494f"></a>
**LMX example · `fix16_max`**

Collect the inputs of `fix16_max` in one method description.

```lm2
ReadFix16Max:
    number\fixed\libfixmath\fix16_t: x
    number\fixed\libfixmath\fix16_t: y
    return: number\fixed\libfixmath\fix16_t
    run:
        return: number\fixed\libfixmath\fix16_max(x y)
```

Calling `run` yields a `fix16_t` value that another method of the same input type can receive.

**Implementation in header:** [fix16.h:114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-114) · [LMX adapter: number.lm2:12724](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12724)

Source: [fix16.h:114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-114) · [LMX adapter: number.lm2:12724](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12724)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [C source: fix16.h:114 (libfixmath: fix16_max)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-114) · [LMX adapter: number.lm2:12724](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12724)


<a id="method-capi_b5ca9808dbb2600b"></a>
## `fix16_min`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `fix16_t` | 16.16 fixed-point value used for minimum comparison. † |
| `y` | `fix16_t` | 16.16 fixed-point value used for minimum comparison. † |

**LMX result type:** `fix16_t`.

```c
static inline fix16_t fix16_min ( fix16_t x , fix16_t y )
```

**Native result:** `fix16_t`.

**Call shape [`fix16_min`](../number.lm2#L12737):**

```lm2
number\fixed\libfixmath\fix16_min(input_x input_y)
```

**Implementation in header:** [fix16.h:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-112) · [LMX adapter: number.lm2:12724](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12724)

Source: [fix16.h:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-112) · [LMX adapter: number.lm2:12724](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12724)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [C source: fix16.h:112 (libfixmath: fix16_min)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-112) · [LMX adapter: number.lm2:12724](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12724)


<a id="method-capi_498a72045e026dfe"></a>
## `fix16_mod`

Divides the first given fix16_t by the second and returns the result.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `fix16_t` | Dividend of the fixed-point remainder operation. † |
| `y` | `fix16_t` | Divisor of the fixed-point remainder operation. † |

**LMX result type:** `fix16_t`.

```c
extern fix16_t fix16_mod ( fix16_t x , fix16_t y ) FIXMATH_FUNC_ATTRS
```

**Native result:** `fix16_t`.

**Call shape [`fix16_mod`](../number.lm2#L12744):**

```lm2
number\fixed\libfixmath\fix16_mod(input_x input_y)
```

**C implementation:** [fix16.c:475](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=en#line-475)

Source: [fix16.h:154](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-154) · [LMX adapter: number.lm2:12724](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12724) · [fix16.h:156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-156) · [LMX adapter: number.lm2:12724](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12724)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [C source: fix16.h:156 (libfixmath: fix16_mod)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-156) · [LMX adapter: number.lm2:12724](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12724)


<a id="method-capi_dd1cc40a9a41698c"></a>
## `fix16_mul`

Multiplies the two given fix16_t's and returns the result.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `inArg0` | `fix16_t` | Signed 16.16 fixed-point multiplicand. † |
| `inArg1` | `fix16_t` | Signed 16.16 fixed-point multiplicand. † |

**LMX result type:** `fix16_t`.

```c
extern fix16_t fix16_mul ( fix16_t inArg0 , fix16_t inArg1 ) FIXMATH_FUNC_ATTRS
```

**Native result:** `fix16_t`.

**Call shape [`fix16_mul`](../number.lm2#L12583):**

```lm2
number\fixed\libfixmath\fix16_mul(input_inArg0 input_inArg1)
```

**C implementation — source variants:** [fix16.c:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=en#line-71) · [fix16.c:116](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=en#line-116) · [fix16.c:177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=en#line-177)

Source: [fix16.h:136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-136) · [LMX adapter: number.lm2:12568](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12568) · [fix16.h:138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-138) · [LMX adapter: number.lm2:12568](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12568)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [C source: fix16.h:138 (libfixmath: fix16_mul)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-138) · [LMX adapter: number.lm2:12568](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12568)


<a id="method-capi_0b3b143c38652344"></a>
## `fix16_rad_to_deg`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `radians` | `fix16_t` | Angle in radians, encoded in 16.16 fixed point, to convert to degrees. † |

**LMX result type:** `fix16_t`.

```c
static inline fix16_t fix16_rad_to_deg ( fix16_t radians )
```

**Native result:** `fix16_t`.

**Call shape [`fix16_rad_to_deg`](../number.lm2#L12667):**

```lm2
number\fixed\libfixmath\fix16_rad_to_deg(input_radians)
```

**Implementation in header:** [fix16.h:201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-201) · [LMX adapter: number.lm2:12662](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12662)

Source: [fix16.h:201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-201) · [LMX adapter: number.lm2:12662](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12662)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [C source: fix16.h:201 (libfixmath: fix16_rad_to_deg)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-201) · [LMX adapter: number.lm2:12662](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12662)


<a id="method-capi_42c3fc7a50803630"></a>
## `fix16_sadd`

Saturating arithmetic

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `fix16_t` | Signed 16.16 fixed-point addend. † |
| `b` | `fix16_t` | Signed 16.16 fixed-point addend. † |

**LMX result type:** `fix16_t`.

```c
extern fix16_t fix16_sadd ( fix16_t a , fix16_t b ) FIXMATH_FUNC_ATTRS
```

**Native result:** `fix16_t`.

**Call shape [`fix16_sadd`](../number.lm2#L12515):**

```lm2
number\fixed\libfixmath\fix16_sadd(input_a input_b)
```

**C implementation:** [fix16.c:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=en#line-40)

Source: [fix16.c:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=en#line-39) · [fix16.h:130](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-130) · [LMX adapter: number.lm2:12499](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12499) · [fix16.h:131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-131) · [LMX adapter: number.lm2:12499](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12499)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [C source: fix16.h:131 (libfixmath: fix16_sadd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-131) · [LMX adapter: number.lm2:12499](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12499)


<a id="method-capi_3767905c9b5ab296"></a>
## `fix16_sdiv`

Performs a saturated division (overflow-protected) of the first fix16_t by the second and returns the result.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `inArg0` | `fix16_t` | Signed 16.16 fixed-point operand in inArg0 divided by inArg1. † |
| `inArg1` | `fix16_t` | Signed 16.16 fixed-point operand in inArg0 divided by inArg1. † |

**LMX result type:** `fix16_t`.

```c
extern fix16_t fix16_sdiv ( fix16_t inArg0 , fix16_t inArg1 ) FIXMATH_FUNC_ATTRS
```

**Native result:** `fix16_t`.

**Call shape [`fix16_sdiv`](../number.lm2#L12590):**

```lm2
number\fixed\libfixmath\fix16_sdiv(input_inArg0 input_inArg1)
```

<details>
<summary>Details from the library documentation</summary>

Wrapper around fix16_div to add saturating arithmetic.

</details>

**C implementation:** [fix16.c:459](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=en#line-459)

Source: [fix16.c:458](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=en#line-458) · [fix16.h:149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-149) · [LMX adapter: number.lm2:12568](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12568) · [fix16.h:151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-151) · [LMX adapter: number.lm2:12568](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12568)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [C source: fix16.h:151 (libfixmath: fix16_sdiv)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-151) · [LMX adapter: number.lm2:12568](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12568)


<a id="method-capi_fec4d45ce59e88c5"></a>
## `fix16_sin`

Returns the sine of the given fix16_t.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `inAngle` | `fix16_t` | Angle in radians represented as a signed 16.16 fixed-point value. † |

**LMX result type:** `fix16_t`.

```c
extern fix16_t fix16_sin ( fix16_t inAngle ) FIXMATH_FUNC_ATTRS
```

**Native result:** `fix16_t`.

**Call shape [`fix16_sin`](../number.lm2#L12552):**

```lm2
number\fixed\libfixmath\fix16_sin(input_inAngle)
```

**C implementation:** [fix16_trig.c:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_trig.c&lang=en#line-56)

Source: [fix16.h:172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-172) · [LMX adapter: number.lm2:12540](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12540) · [fix16.h:174](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-174) · [LMX adapter: number.lm2:12540](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12540)

**Further reading:** [DevDocs: sin (related C operation)](https://devdocs.io/c/numeric/math/sin) · [Wikipedia: Trigonometric functions](https://en.wikipedia.org/wiki/Trigonometric_functions) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [C source: fix16.h:174 (libfixmath: fix16_sin)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-174) · [LMX adapter: number.lm2:12540](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12540)


<a id="method-capi_e120abc61c965d4c"></a>
## `fix16_sin_parabola`

Returns the sine of the given fix16_t.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `inAngle` | `fix16_t` | Angle in radians represented as a signed 16.16 fixed-point value. † |

**LMX result type:** `fix16_t`.

```c
extern fix16_t fix16_sin_parabola ( fix16_t inAngle ) FIXMATH_FUNC_ATTRS
```

**Native result:** `fix16_t`.

**Call shape [`fix16_sin_parabola`](../number.lm2#L12558):**

```lm2
number\fixed\libfixmath\fix16_sin_parabola(input_inAngle)
```

**C implementation:** [fix16_trig.c:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_trig.c&lang=en#line-23)

Source: [fix16.h:168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-168) · [LMX adapter: number.lm2:12540](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12540) · [fix16.h:170](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-170) · [LMX adapter: number.lm2:12540](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12540)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [C source: fix16.h:170 (libfixmath: fix16_sin_parabola)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-170) · [LMX adapter: number.lm2:12540](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12540)


<a id="method-capi_5ead741d9d33ef88"></a>
## `fix16_slog2`

Returns the saturated base 2 logarithm of the given fix16_t.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `fix16_t` | 16.16 fixed-point value used for saturating base-two logarithm. † |

**LMX result type:** `fix16_t`.

```c
extern fix16_t fix16_slog2 ( fix16_t x ) FIXMATH_FUNC_ATTRS
```

**Native result:** `fix16_t`.

**Call shape [`fix16_slog2`](../number.lm2#L12701):**

```lm2
number\fixed\libfixmath\fix16_slog2(input_x)
```

<details>
<summary>Details from the library documentation</summary>

This is a wrapper for fix16_log2 which implements saturation arithmetic.

</details>

**C implementation:** [fix16_exp.c:204](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_exp.c&lang=en#line-204)

Source: [fix16_exp.c:201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_exp.c&lang=en#line-201) · [fix16.h:231](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-231) · [LMX adapter: number.lm2:12671](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12671) · [fix16.h:233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-233) · [LMX adapter: number.lm2:12671](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12671)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [C source: fix16.h:233 (libfixmath: fix16_slog2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-233) · [LMX adapter: number.lm2:12671](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12671)


<a id="method-capi_18cdc5209b5d00e9"></a>
## `fix16_smul`

Performs a saturated multiplication (overflow-protected) of the two given fix16_t's and returns the result.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `inArg0` | `fix16_t` | Signed 16.16 fixed-point multiplicand. † |
| `inArg1` | `fix16_t` | Signed 16.16 fixed-point multiplicand. † |

**LMX result type:** `fix16_t`.

```c
extern fix16_t fix16_smul ( fix16_t inArg0 , fix16_t inArg1 ) FIXMATH_FUNC_ATTRS
```

**Native result:** `fix16_t`.

**Call shape [`fix16_smul`](../number.lm2#L12597):**

```lm2
number\fixed\libfixmath\fix16_smul(input_inArg0 input_inArg1)
```

<details>
<summary>Details from the library documentation</summary>

Wrapper around fix16_mul to add saturating arithmetic.

</details>

**C implementation:** [fix16.c:258](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=en#line-258)

Source: [fix16.c:257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=en#line-257) · [fix16.h:145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-145) · [LMX adapter: number.lm2:12568](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12568) · [fix16.h:147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-147) · [LMX adapter: number.lm2:12568](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12568)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [C source: fix16.h:147 (libfixmath: fix16_smul)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-147) · [LMX adapter: number.lm2:12568](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12568)


<a id="method-capi_0516cccff336be1e"></a>
## `fix16_sq`

Returns the square of the given fix16_t.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `fix16_t` | 16.16 fixed-point value used for square. † |

**LMX result type:** `fix16_t`.

```c
static inline fix16_t fix16_sq ( fix16_t x )
```

**Native result:** `fix16_t`.

**Call shape [`fix16_sq`](../number.lm2#L12707):**

```lm2
number\fixed\libfixmath\fix16_sq(input_x)
```

<a id="worked-capi_0516cccff336be1e"></a>
**LMX example · `fix16_sq`**

Collect the inputs of `fix16_sq` in one method description.

```lm2
ReadFix16Sq:
    number\fixed\libfixmath\fix16_t: x
    return: number\fixed\libfixmath\fix16_t
    run:
        return: number\fixed\libfixmath\fix16_sq(x)
```

Calling `run` yields a `fix16_t` value that another method of the same input type can receive.

**Implementation in header:** [fix16.h:216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-216) · [LMX adapter: number.lm2:12671](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12671)

Source: [fix16.h:214](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-214) · [LMX adapter: number.lm2:12671](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12671) · [fix16.h:216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-216) · [LMX adapter: number.lm2:12671](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12671)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [C source: fix16.h:216 (libfixmath: fix16_sq)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-216) · [LMX adapter: number.lm2:12671](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12671)


<a id="method-capi_160cee2b171c190d"></a>
## `fix16_sqrt`

Returns the square root of the given fix16_t.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `inValue` | `fix16_t` | 16.16 fixed-point value used for square root. † |

**LMX result type:** `fix16_t`.

```c
extern fix16_t fix16_sqrt ( fix16_t inValue ) FIXMATH_FUNC_ATTRS
```

**Native result:** `fix16_t`.

**Call shape [`fix16_sqrt`](../number.lm2#L12637):**

```lm2
number\fixed\libfixmath\fix16_sqrt(input_inValue)
```

<details>
<summary>Details from the library documentation</summary>

The square root algorithm is quite directly from
http://en.wikipedia.org/wiki/Methods_of_computing_square_roots#Binary_numeral_system_.28base_2.29
An important difference is that it is split to two parts
in order to use only 32-bit operations.

Note that for negative numbers we return -sqrt(-inValue).
Not sure if someone relies on this behaviour, but not going
to break it for now. It doesn't slow the code much overall.

</details>

**C implementation:** [fix16_sqrt.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_sqrt.c&lang=en#line-12)

Source: [fix16_sqrt.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_sqrt.c&lang=en#line-3) · [fix16.h:210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-210) · [LMX adapter: number.lm2:12601](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12601) · [fix16.h:212](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-212) · [LMX adapter: number.lm2:12601](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12601)

**Further reading:** [DevDocs: sqrt (related C operation)](https://devdocs.io/c/numeric/math/sqrt) · [Wikipedia: Nth root](https://en.wikipedia.org/wiki/Nth_root) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [C source: fix16.h:212 (libfixmath: fix16_sqrt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-212) · [LMX adapter: number.lm2:12601](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12601)

<a id="scenario-more_science_fixed_point_distance"></a>
**A vector length in fixed point**

Store vector coordinates 3 and 4 in Q16.16 format, with 16 bits each for the integer and fractional parts. Compute the squared length and take its square root.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/number.lm2"

FixedPointDistance:
    return: int
    run:
        number\fixed\libfixmath\fix16_t: x := number\fixed\fix16_from_int(3)
        number\fixed\libfixmath\fix16_t: y := number\fixed\fix16_from_int(4)
        number\fixed\libfixmath\fix16_t: squared := number\fixed\fix16_add(number\fixed\fix16_mul(x x) number\fixed\fix16_mul(y y))
        number\fixed\libfixmath\fix16_t: length := number\fixed\fix16_sqrt(squared)
        Standard\assert(number\fixed\fix16_to_float(length) = 5.0)
        Standard\puts("Q16.16 vector length = 5")
        return: 0
```

These inputs produce length 5 exactly. The calculation uses fixed-point operations; conversion to float is used only to check the result.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_fixed_point_distance.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_fixed_point_distance.lm3&lang=en&ref=main#line-1)


<a id="method-capi_c0e4bdc947968493"></a>
## `fix16_ssub`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `fix16_t` | Signed 16.16 fixed-point operand in a minus b. † |
| `b` | `fix16_t` | Signed 16.16 fixed-point operand in a minus b. † |

**LMX result type:** `fix16_t`.

```c
extern fix16_t fix16_ssub ( fix16_t a , fix16_t b ) FIXMATH_FUNC_ATTRS
```

**Native result:** `fix16_t`.

**Call shape [`fix16_ssub`](../number.lm2#L12521):**

```lm2
number\fixed\libfixmath\fix16_ssub(input_a input_b)
```

**C implementation:** [fix16.c:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=en#line-51)

Source: [fix16.h:132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-132) · [LMX adapter: number.lm2:12499](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12499)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [C source: fix16.h:132 (libfixmath: fix16_ssub)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-132) · [LMX adapter: number.lm2:12499](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12499)


<a id="method-capi_0844185161ffa34f"></a>
## `fix16_sub`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `fix16_t` | Signed 16.16 fixed-point operand in a minus b. † |
| `b` | `fix16_t` | Signed 16.16 fixed-point operand in a minus b. † |

**LMX result type:** `fix16_t`.

```c
extern fix16_t fix16_sub ( fix16_t a , fix16_t b ) FIXMATH_FUNC_ATTRS
```

**Native result:** `fix16_t`.

**Call shape [`fix16_sub`](../number.lm2#L12527):**

```lm2
number\fixed\libfixmath\fix16_sub(input_a input_b)
```

**C implementation:** [fix16.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=en#line-25)

**Implementation in header:** [fix16.h:123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-123) · [LMX adapter: number.lm2:12499](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12499)

Source: [fix16.h:128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-128) · [LMX adapter: number.lm2:12499](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12499)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [C source: fix16.h:128 (libfixmath: fix16_sub)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-128) · [LMX adapter: number.lm2:12499](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12499)


<a id="method-capi_8627d20720866ff6"></a>
## `fix16_tan`

Returns the tangent of the given fix16_t.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `inAngle` | `fix16_t` | Angle in radians represented as a signed 16.16 fixed-point value. † |

**LMX result type:** `fix16_t`.

```c
extern fix16_t fix16_tan ( fix16_t inAngle ) FIXMATH_FUNC_ATTRS
```

**Native result:** `fix16_t`.

**Call shape [`fix16_tan`](../number.lm2#L12564):**

```lm2
number\fixed\libfixmath\fix16_tan(input_inAngle)
```

**C implementation:** [fix16_trig.c:125](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_trig.c&lang=en#line-125)

Source: [fix16.h:180](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-180) · [LMX adapter: number.lm2:12540](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12540) · [fix16.h:182](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-182) · [LMX adapter: number.lm2:12540](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12540)

**Further reading:** [DevDocs: tan (related C operation)](https://devdocs.io/c/numeric/math/tan) · [Wikipedia: Trigonometric functions](https://en.wikipedia.org/wiki/Trigonometric_functions) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [C source: fix16.h:182 (libfixmath: fix16_tan)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-182) · [LMX adapter: number.lm2:12540](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12540)


<a id="method-capi_c269317eb1c9bd72"></a>
## `fix16_to_dbl`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `fix16_t` | Signed 16.16 value converted to the returned native numeric type. † |

**LMX result type:** `double`.

```c
static inline double fix16_to_dbl ( fix16_t a )
```

**Native result:** `double`.

**Call shape [`fix16_to_dbl`](../number.lm2#L12477):**

```lm2
number\fixed\libfixmath\fix16_to_dbl(input_a)
```

**Implementation in header:** [fix16.h:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-59) · [LMX adapter: number.lm2:12472](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12472)

Source: [fix16.h:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-59) · [LMX adapter: number.lm2:12472](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12472)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [C source: fix16.h:59 (libfixmath: fix16_to_dbl)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-59) · [LMX adapter: number.lm2:12472](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12472)


<a id="method-capi_1dd2bf772f44f74d"></a>
## `fix16_to_float`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `fix16_t` | Signed 16.16 value converted to the returned native numeric type. † |

**LMX result type:** `float`.

```c
static inline float fix16_to_float ( fix16_t a )
```

**Native result:** `float`.

**Call shape [`fix16_to_float`](../number.lm2#L12486):**

```lm2
number\fixed\libfixmath\fix16_to_float(input_a)
```

**Implementation in header:** [fix16.h:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-58) · [LMX adapter: number.lm2:12481](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12481)

Source: [fix16.h:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-58) · [LMX adapter: number.lm2:12481](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12481)

**Further reading:** [DevDocs: Numeric conversions (related C reference)](https://devdocs.io/c/language/conversion) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [C source: fix16.h:58 (libfixmath: fix16_to_float)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-58) · [LMX adapter: number.lm2:12481](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12481)


<a id="method-capi_52b512171b319b92"></a>
## `fix16_to_int`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `fix16_t` | Signed 16.16 value converted to the returned native numeric type. † |

**LMX result type:** `int`.

```c
static inline int fix16_to_int ( fix16_t a )
```

**Native result:** `int`.

**Call shape [`fix16_to_int`](../number.lm2#L12495):**

```lm2
number\fixed\libfixmath\fix16_to_int(input_a)
```

**Implementation in header:** [fix16.h:61](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-61) · [LMX adapter: number.lm2:12490](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12490)

Source: [fix16.h:61](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-61) · [LMX adapter: number.lm2:12490](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12490)

**Further reading:** [DevDocs: Numeric conversions (related C reference)](https://devdocs.io/c/language/conversion) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [C source: fix16.h:61 (libfixmath: fix16_to_int)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-61) · [LMX adapter: number.lm2:12490](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12490)


<a id="method-capi_1cde697f21d1a5fd"></a>
## `fix16_to_str`

Convert fix16_t value to a string. Required buffer length for largest values is 13 bytes.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `fix16_t` | 16.16 fixed-point value to format as decimal text. † |
| `buf` | `@char` | Destination for the zero-terminated decimal representation. † |
| `decimals` | `int` | Requested number of fractional decimal places in the formatted string. † |

```c
extern void fix16_to_str ( fix16_t value , char * buf , int decimals )
```

**Native result:** `void`.

**Call shape [`fix16_to_str`](../number.lm2#L12848):**

```lm2
number\fixed\libfixmath\fix16_to_str(input_value input_buf input_decimals)
```

**C implementation:** [fix16_str.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_str.c&lang=en#line-44)

Source: [fix16.h:235](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-235) · [LMX adapter: number.lm2:12839](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12839) · [fix16.h:238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-238) · [LMX adapter: number.lm2:12839](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12839)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [C source: fix16.h:238 (libfixmath: fix16_to_str)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-238) · [LMX adapter: number.lm2:12839](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12839)


<a id="method-capi_1a4383b698cc066d"></a>
## `fix_abs`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `in` | `fix16_t` | 16.16 fixed-point value whose absolute magnitude is returned. † |

**LMX result type:** `uint32_t`.

```c
static inline uint32_t fix_abs ( fix16_t in )
```

**Native result:** `uint32_t`.

**Call shape [`fix_abs`](../number.lm2#L12658):**

```lm2
number\fixed\libfixmath\fix_abs(input_in)
```

**Implementation in header:** [fix16.h:246](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-246) · [LMX adapter: number.lm2:12653](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12653)

Source: [fix16.h:246](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-246) · [LMX adapter: number.lm2:12653](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12653)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [C source: fix16.h:246 (libfixmath: fix_abs)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-246) · [LMX adapter: number.lm2:12653](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12653)


<a id="method-capi_618bdcb3cef9e74d"></a>
## `fract32_create`

Creates a fraction using unsigned integers.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `inNumerator` | `uint32_t` | the unsigned integer numerator |
| `inDenominator` | `uint32_t` | the unsigned integer denominator |

**LMX result type:** `fract32_t`.

```c
extern fract32_t fract32_create ( uint32_t inNumerator , uint32_t inDenominator )
```

**Result:** a fraction using the given numerator and denominator

**Call shape [`fract32_create`](../number.lm2#L12892):**

```lm2
number\fixed\libfixmath\fract32_create(input_inNumerator input_inDenominator)
```

<a id="worked-capi_618bdcb3cef9e74d"></a>
**LMX example · `fract32_create`**

Collect the inputs of `fract32_create` in one method description.

```lm2
ReadFract32Create:
    uint32_t: inNumerator
    uint32_t: inDenominator
    return: number\fixed\libfixmath\fract32_t
    run:
        return: number\fixed\libfixmath\fract32_create(inNumerator inDenominator)
```

Calling `run` yields a `fract32_t` value that another method of the same input type can receive.

**C implementation:** [fract32.c:5](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffract32.c&lang=en#line-5)

Source: [fract32.h:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffract32.h&lang=en#line-17) · [LMX adapter: number.lm2:12883](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12883) · [fract32.h:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffract32.h&lang=en#line-22) · [LMX adapter: number.lm2:12883](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12883)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [C source: fract32.h:22 (libfixmath: fract32_create)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffract32.h&lang=en#line-22) · [LMX adapter: number.lm2:12883](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12883)


<a id="method-capi_2ba7596543c72b46"></a>
## `fract32_invert`

Inverts the given fraction, swapping the numerator and the denominator.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `inFract` | `fract32_t` | Encoded fraction used as the multiplier or inverted by swapping its numerator and denominator. † |

**LMX result type:** `fract32_t`.

```c
extern fract32_t fract32_invert ( fract32_t inFract )
```

**Native result:** `fract32_t`.

**Call shape [`fract32_invert`](../number.lm2#L12776):**

```lm2
number\fixed\libfixmath\fract32_invert(input_inFract)
```

**C implementation:** [fract32.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffract32.c&lang=en#line-27)

Source: [fract32.h:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffract32.h&lang=en#line-24) · [LMX adapter: number.lm2:12769](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12769) · [fract32.h:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffract32.h&lang=en#line-26) · [LMX adapter: number.lm2:12769](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12769)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [C source: fract32.h:26 (libfixmath: fract32_invert)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffract32.h&lang=en#line-26) · [LMX adapter: number.lm2:12769](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12769)


<a id="method-capi_c700a5e255bdb3df"></a>
## `fract32_smul`

Performs saturated (overflow-protected) multiplication with the two given fractions and returns the result as a signed integer.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `inVal` | `int32_t` | Native integer multiplied by the encoded fraction with saturation on overflow. † |
| `inFract` | `fract32_t` | Encoded fraction used as the multiplier or inverted by swapping its numerator and denominator. † |

**LMX result type:** `int32_t`.

```c
extern int32_t fract32_smul ( int32_t inVal , fract32_t inFract )
```

**Native result:** `int32_t`.

**Call shape [`fract32_smul`](../number.lm2#L12863):**

```lm2
number\fixed\libfixmath\fract32_smul(input_inVal input_inFract)
```

**C implementation:** [fract32.c:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffract32.c&lang=en#line-36)

Source: [fract32.h:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffract32.h&lang=en#line-33) · [LMX adapter: number.lm2:12853](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12853) · [fract32.h:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffract32.h&lang=en#line-35) · [LMX adapter: number.lm2:12853](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12853)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [C source: fract32.h:35 (libfixmath: fract32_smul)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffract32.h&lang=en#line-35) · [LMX adapter: number.lm2:12853](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12853)


<a id="method-capi_3bb07d635308c741"></a>
## `fract32_usmul`

Performs unsigned saturated (overflow-protected) multiplication with the two given fractions and returns the result as an unsigned integer.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `inVal` | `uint32_t` | Native integer multiplied by the encoded fraction with saturation on overflow. † |
| `inFract` | `fract32_t` | Encoded fraction used as the multiplier or inverted by swapping its numerator and denominator. † |

**LMX result type:** `uint32_t`.

```c
extern uint32_t fract32_usmul ( uint32_t inVal , fract32_t inFract )
```

**Native result:** `uint32_t`.

**Call shape [`fract32_usmul`](../number.lm2#L12878):**

```lm2
number\fixed\libfixmath\fract32_usmul(input_inVal input_inFract)
```

**C implementation:** [fract32.c:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffract32.c&lang=en#line-32)

Source: [fract32.h:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffract32.h&lang=en#line-29) · [LMX adapter: number.lm2:12868](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12868) · [fract32.h:31](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffract32.h&lang=en#line-31) · [LMX adapter: number.lm2:12868](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12868)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [C source: fract32.h:31 (libfixmath: fract32_usmul)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffract32.h&lang=en#line-31) · [LMX adapter: number.lm2:12868](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12868)


<a id="method-capi_f94f26a077d4e61b"></a>
## `uint32_log2`

Performs an unsigned log-base2 on the specified unsigned integer and returns the result.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `inVal` | `uint32_t` | Unsigned integer whose base-two logarithm is evaluated. † |

**LMX result type:** `uint32_t`.

```c
extern uint32_t uint32_log2 ( uint32_t inVal )
```

**Native result:** `uint32_t`.

**Call shape [`uint32_log2`](../number.lm2#L12902):**

```lm2
number\fixed\libfixmath\uint32_log2(input_inVal)
```

<a id="worked-capi_f94f26a077d4e61b"></a>
**LMX example · `uint32_log2`**

Compare the result of `uint32_log2` with a reference value `expected` of the same type.

```lm2
uint32_t: observed := number\fixed\libfixmath\uint32_log2(inVal)
int: matches := observed = expected
```

The call runs once. On a mismatch both the actual and expected values remain available.

**C implementation:** [uint32.c:5](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Fuint32.c&lang=en#line-5)

Source: [uint32.h:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Fuint32.h&lang=en#line-15) · [LMX adapter: number.lm2:12896](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12896) · [uint32.h:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Fuint32.h&lang=en#line-17) · [LMX adapter: number.lm2:12896](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12896)

**Further reading:** [DevDocs: log2 (related C operation)](https://devdocs.io/c/numeric/math/log2) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [C source: uint32.h:17 (libfixmath: uint32_log2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Fuint32.h&lang=en#line-17) · [LMX adapter: number.lm2:12896](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-12896)
