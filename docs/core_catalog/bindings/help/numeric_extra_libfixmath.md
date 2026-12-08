# numeric_extra:libfixmath — method reference

Pinned source version: `snapshot aa19cbf9142c`. License: MIT.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a reviewed interpretation from the argument name, type and function context; supporting sources appear with the function.

<a id="method-capi_f581149da0d44ac4"></a>
## `fix16_abs`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `fix16_t` | 16.16 fixed-point value used for absolute value. † |

**LMX result type:** `fix16_t`.

```c
static inline fix16_t fix16_abs ( fix16_t x )
```

Macro for defining fix16_t constant values. The functions above can't be used from e.g. global variable initializers, and their names are quite long also. This macro is useful for constants springled alongside code, e.g. F16(1.234).

Note that the argument is evaluated multiple times, and also otherwise
you should only use this for constant values. For runtime-conversions,
use the functions above.

**Native result:** `fix16_t`.

**Call shape [`fix16_abs`](../number.lm2#L12426):**

```lm2
number\fixed\libfixmath\fix16_abs(input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [fix16.h:106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-106)

Source: [fix16.h:95](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L95) · [fix16.h:106](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L106)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [Repository: libfixmath: fix16_abs](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L106)


<a id="method-capi_6054a6a29935a63c"></a>
## `fix16_acos`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `inValue` | `fix16_t` | 16.16 operand of the inverse trigonometric function, whose result is an angle in radians. † |

**LMX result type:** `fix16_t`.

```c
extern fix16_t fix16_acos ( fix16_t inValue ) FIXMATH_FUNC_ATTRS
```

Returns the arccosine of the given fix16_t.

**Native result:** `fix16_t`.

**Call shape [`fix16_acos`](../number.lm2#L12354):**

```lm2
number\fixed\libfixmath\fix16_acos(input_inValue)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fix16_trig.c:156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_trig.c&lang=en#line-156)

Source: [fix16.h:188](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L188) · [fix16.h:190](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L190)

**Further reading:** [DevDocs: acos (related C operation)](https://devdocs.io/c/numeric/math/acos) · [Wikipedia: Inverse trigonometric functions](https://en.wikipedia.org/wiki/Inverse_trigonometric_functions) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [Repository: libfixmath: fix16_acos](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L190)


<a id="method-capi_be05e5e850bf4240"></a>
## `fix16_add`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `fix16_t` | Signed 16.16 fixed-point addend. † |
| `b` | `fix16_t` | Signed 16.16 fixed-point addend. † |

**LMX result type:** `fix16_t`.

```c
extern fix16_t fix16_add ( fix16_t a , fix16_t b ) FIXMATH_FUNC_ATTRS
```

Subtraction and addition with overflow detection. The versions without overflow detection are inlined in the header.

**Native result:** `fix16_t`.

**Call shape [`fix16_add`](../number.lm2#L12255):**

```lm2
number\fixed\libfixmath\fix16_add(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fix16.c:9](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=en#line-9)

**Implementation in header:** [fix16.h:122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-122)

Source: [fix16.c:5](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.c#L5) · [fix16.h:127](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L127)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [Repository: libfixmath: fix16_add](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L127)


<a id="method-capi_30833f9368e6b123"></a>
## `fix16_asin`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `inValue` | `fix16_t` | 16.16 operand of the inverse trigonometric function, whose result is an angle in radians. † |

**LMX result type:** `fix16_t`.

```c
extern fix16_t fix16_asin ( fix16_t inValue ) FIXMATH_FUNC_ATTRS
```

Returns the arcsine of the given fix16_t.

**Native result:** `fix16_t`.

**Call shape [`fix16_asin`](../number.lm2#L12360):**

```lm2
number\fixed\libfixmath\fix16_asin(input_inValue)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fix16_trig.c:134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_trig.c&lang=en#line-134)

Source: [fix16.h:184](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L184) · [fix16.h:186](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L186)

**Further reading:** [DevDocs: asin (related C operation)](https://devdocs.io/c/numeric/math/asin) · [Wikipedia: Inverse trigonometric functions](https://en.wikipedia.org/wiki/Inverse_trigonometric_functions) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [Repository: libfixmath: fix16_asin](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L186)


<a id="method-capi_2eb2d97760baedd6"></a>
## `fix16_atan`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `inValue` | `fix16_t` | 16.16 operand of the inverse trigonometric function, whose result is an angle in radians. † |

**LMX result type:** `fix16_t`.

```c
extern fix16_t fix16_atan ( fix16_t inValue ) FIXMATH_FUNC_ATTRS
```

Returns the arctangent of the given fix16_t.

**Native result:** `fix16_t`.

**Call shape [`fix16_atan`](../number.lm2#L12366):**

```lm2
number\fixed\libfixmath\fix16_atan(input_inValue)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fix16_trig.c:230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_trig.c&lang=en#line-230)

Source: [fix16.h:192](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L192) · [fix16.h:194](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L194)

**Further reading:** [DevDocs: atan (related C operation)](https://devdocs.io/c/numeric/math/atan) · [Wikipedia: Inverse trigonometric functions](https://en.wikipedia.org/wiki/Inverse_trigonometric_functions) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [Repository: libfixmath: fix16_atan](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L194)


<a id="method-capi_faa89674796e4407"></a>
## `fix16_atan2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `inY` | `fix16_t` | Horizontal (inX) or vertical (inY) component determining the quadrant-aware angle. † |
| `inX` | `fix16_t` | Horizontal (inX) or vertical (inY) component determining the quadrant-aware angle. † |

**LMX result type:** `fix16_t`.

```c
extern fix16_t fix16_atan2 ( fix16_t inY , fix16_t inX ) FIXMATH_FUNC_ATTRS
```

Returns the arctangent of inY/inX.

**Native result:** `fix16_t`.

**Call shape [`fix16_atan2`](../number.lm2#L12396):**

```lm2
number\fixed\libfixmath\fix16_atan2(input_inY input_inX)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fix16_trig.c:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_trig.c&lang=en#line-161)

Source: [fix16.h:196](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L196) · [fix16.h:198](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L198)

**Further reading:** [DevDocs: atan2 (related C operation)](https://devdocs.io/c/numeric/math/atan2) · [Wikipedia: Inverse trigonometric functions](https://en.wikipedia.org/wiki/Inverse_trigonometric_functions) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [Repository: libfixmath: fix16_atan2](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L198)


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

**Call shape [`fix16_ceil`](../number.lm2#L12431):**

```lm2
number\fixed\libfixmath\fix16_ceil(input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [fix16.h:110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-110)

Source: [fix16.h:110](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L110)

**Further reading:** [DevDocs: ceil (related C operation)](https://devdocs.io/c/numeric/math/ceil) · [Wikipedia: Rounding](https://en.wikipedia.org/wiki/Rounding) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [Repository: libfixmath: fix16_ceil](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L110)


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

**Call shape [`fix16_clamp`](../number.lm2#L12467):**

```lm2
number\fixed\libfixmath\fix16_clamp(input_x input_lo input_hi)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [fix16.h:116](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-116)

Source: [fix16.h:116](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L116)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [Repository: libfixmath: fix16_clamp](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L116)


<a id="method-capi_f2280b5d9af141f7"></a>
## `fix16_cos`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `inAngle` | `fix16_t` | Angle in radians represented as a signed 16.16 fixed-point value. † |

**LMX result type:** `fix16_t`.

```c
extern fix16_t fix16_cos ( fix16_t inAngle ) FIXMATH_FUNC_ATTRS
```

Returns the cosine of the given fix16_t.

**Native result:** `fix16_t`.

**Call shape [`fix16_cos`](../number.lm2#L12293):**

```lm2
number\fixed\libfixmath\fix16_cos(input_inAngle)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fix16_trig.c:118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_trig.c&lang=en#line-118)

Source: [fix16.h:176](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L176) · [fix16.h:178](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L178)

**Further reading:** [DevDocs: cos (related C operation)](https://devdocs.io/c/numeric/math/cos) · [Wikipedia: Trigonometric functions](https://en.wikipedia.org/wiki/Trigonometric_functions) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [Repository: libfixmath: fix16_cos](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L178)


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

**Call shape [`fix16_deg_to_rad`](../number.lm2#L12283):**

```lm2
number\fixed\libfixmath\fix16_deg_to_rad(input_degrees)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [fix16.h:205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-205)

Source: [fix16.h:205](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L205)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [Repository: libfixmath: fix16_deg_to_rad](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L205)


<a id="method-capi_472d068a83364174"></a>
## `fix16_div`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `inArg0` | `fix16_t` | Signed 16.16 fixed-point operand in inArg0 divided by inArg1. † |
| `inArg1` | `fix16_t` | Signed 16.16 fixed-point operand in inArg0 divided by inArg1. † |

**LMX result type:** `fix16_t`.

```c
extern fix16_t fix16_div ( fix16_t inArg0 , fix16_t inArg1 ) FIXMATH_FUNC_ATTRS
```

Divides the first given fix16_t by the second and returns the result.

Alternative 32-bit implementation of fix16_div. Fastest on e.g. Atmel AVR.
This does the division manually, and is therefore good for processors that
do not have hardware division.

**Native result:** `fix16_t`.

**Call shape [`fix16_div`](../number.lm2#L12323):**

```lm2
number\fixed\libfixmath\fix16_div(input_inArg0 input_inArg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [fix16.c:293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=en#line-293) · [fix16.c:379](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=en#line-379)

Source: [fix16.c:374](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.c#L374) · [fix16.h:140](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L140) · [fix16.h:142](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L142)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [Repository: libfixmath: fix16_div](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L142)


<a id="method-capi_e5be00fd202178d4"></a>
## `fix16_exp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `inValue` | `fix16_t` | 16.16 fixed-point value used for exponential e^x. † |

**LMX result type:** `fix16_t`.

```c
extern fix16_t fix16_exp ( fix16_t inValue ) FIXMATH_FUNC_ATTRS
```

Returns the exponent (e^) of the given fix16_t.

**Native result:** `fix16_t`.

**Call shape [`fix16_exp`](../number.lm2#L12372):**

```lm2
number\fixed\libfixmath\fix16_exp(input_inValue)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fix16_exp.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_exp.c&lang=en#line-17)

Source: [fix16.h:219](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L219) · [fix16.h:221](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L221)

**Further reading:** [DevDocs: exp (related C operation)](https://devdocs.io/c/numeric/math/exp) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [Repository: libfixmath: fix16_exp](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L221)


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

**Call shape [`fix16_floor`](../number.lm2#L12436):**

```lm2
number\fixed\libfixmath\fix16_floor(input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [fix16.h:108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-108)

Source: [fix16.h:108](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L108)

**Further reading:** [DevDocs: floor (related C operation)](https://devdocs.io/c/numeric/math/floor) · [Wikipedia: Rounding](https://en.wikipedia.org/wiki/Rounding) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [Repository: libfixmath: fix16_floor](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L108)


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

**Call shape [`fix16_from_dbl`](../number.lm2#L12204):**

```lm2
number\fixed\libfixmath\fix16_from_dbl(input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [fix16.h:85](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-85)

Source: [fix16.h:85](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L85)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [Repository: libfixmath: fix16_from_dbl](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L85)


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

**Call shape [`fix16_from_float`](../number.lm2#L12501):**

```lm2
number\fixed\libfixmath\fix16_from_float(input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [fix16.h:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-76)

Source: [fix16.h:76](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L76)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [Repository: libfixmath: fix16_from_float](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L76)


<a id="method-capi_cd4c00569622717f"></a>
## `fix16_from_int`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `int` | Native numeric value to encode in signed 16.16 fixed point. † |

**LMX result type:** `fix16_t`.

```c
static inline fix16_t fix16_from_int ( int a )
```

Conversion functions between fix16_t and float/integer. These are inlined to allow compiler to optimize away constant numbers

**Native result:** `fix16_t`.

**Call shape [`fix16_from_int`](../number.lm2#L12534):**

```lm2
number\fixed\libfixmath\fix16_from_int(input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [fix16.h:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-57)

Source: [fix16.h:54](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L54) · [fix16.h:57](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L57)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [Repository: libfixmath: fix16_from_int](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L57)


<a id="method-capi_98f8c7b426021d21"></a>
## `fix16_from_str`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buf` | `const_char_ptr` | Decimal text parsed into a signed 16.16 value. † |

**LMX result type:** `fix16_t`.

```c
extern fix16_t fix16_from_str ( const char * buf )
```

Convert string to a fix16_t value Ignores spaces at beginning and end. Returns fix16_overflow if value is too large or there were garbage characters.

**Native result:** `fix16_t`.

**Call shape [`fix16_from_str`](../number.lm2#L12194):**

```lm2
number\fixed\libfixmath\fix16_from_str(input_buf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fix16_str.c:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_str.c&lang=en#line-76)

Source: [fix16.h:240](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L240) · [fix16.h:244](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L244)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [Repository: libfixmath: fix16_from_str](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L244)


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

**Call shape [`fix16_lerp16`](../number.lm2#L12548):**

```lm2
number\fixed\libfixmath\fix16_lerp16(input_inArg0 input_inArg1 input_inFract)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fix16.c:510](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=en#line-510)

Source: [fix16.h:163](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L163)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [Repository: libfixmath: fix16_lerp16](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L163)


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

**Call shape [`fix16_lerp32`](../number.lm2#L12562):**

```lm2
number\fixed\libfixmath\fix16_lerp32(input_inArg0 input_inArg1 input_inFract)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fix16.c:518](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=en#line-518)

Source: [fix16.h:164](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L164)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [Repository: libfixmath: fix16_lerp32](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L164)


<a id="method-capi_6a73e0cff94b57dd"></a>
## `fix16_lerp8`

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

Returns the linear interpolation: (inArg0 * (1 - inFract)) + (inArg1 * inFract)

**Native result:** `fix16_t`.

**Call shape [`fix16_lerp8`](../number.lm2#L12577):**

```lm2
number\fixed\libfixmath\fix16_lerp8(input_inArg0 input_inArg1 input_inFract)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fix16.c:502](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=en#line-502)

Source: [fix16.h:160](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L160) · [fix16.h:162](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L162)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [Repository: libfixmath: fix16_lerp8](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L162)


<a id="method-capi_bd92956fb2a056d2"></a>
## `fix16_log`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `inValue` | `fix16_t` | 16.16 fixed-point value used for natural logarithm. † |

**LMX result type:** `fix16_t`.

```c
extern fix16_t fix16_log ( fix16_t inValue ) FIXMATH_FUNC_ATTRS
```

Returns the natural logarithm of the given fix16_t.

**Native result:** `fix16_t`.

**Call shape [`fix16_log`](../number.lm2#L12378):**

```lm2
number\fixed\libfixmath\fix16_log(input_inValue)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fix16_exp.c:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_exp.c&lang=en#line-73)

Source: [fix16.h:223](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L223) · [fix16.h:225](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L225)

**Further reading:** [DevDocs: log (related C operation)](https://devdocs.io/c/numeric/math/log) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [Repository: libfixmath: fix16_log](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L225)


<a id="method-capi_ea6f20bd7953971d"></a>
## `fix16_log2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `fix16_t` | 16.16 fixed-point value used for base-two logarithm. † |

**LMX result type:** `fix16_t`.

```c
extern fix16_t fix16_log2 ( fix16_t x ) FIXMATH_FUNC_ATTRS
```

Returns the base 2 logarithm of the given fix16_t.

calculates the log base 2 of input.
Note that negative inputs are invalid! (will return fix16_overflow, since there are no exceptions)

i.e. 2 to the power output = input.
It's equivalent to the log or ln functions, except it uses base 2 instead of base 10 or base e.
This is useful as binary things like this are easy for binary devices, like modern microprocessros, to calculate.

This can be used as a helper function to calculate powers with non-integer powers and/or bases.

**Native result:** `fix16_t`.

**Call shape [`fix16_log2`](../number.lm2#L12442):**

```lm2
number\fixed\libfixmath\fix16_log2(input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fix16_exp.c:177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_exp.c&lang=en#line-177)

Source: [fix16_exp.c:167](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16_exp.c#L167) · [fix16.h:227](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L227) · [fix16.h:229](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L229)

**Further reading:** [DevDocs: log2 (related C operation)](https://devdocs.io/c/numeric/math/log2) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [Repository: libfixmath: fix16_log2](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L229)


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

**Call shape [`fix16_max`](../number.lm2#L12478):**

```lm2
number\fixed\libfixmath\fix16_max(input_x input_y)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [fix16.h:114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-114)

Source: [fix16.h:114](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L114)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [Repository: libfixmath: fix16_max](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L114)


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

**Call shape [`fix16_min`](../number.lm2#L12484):**

```lm2
number\fixed\libfixmath\fix16_min(input_x input_y)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [fix16.h:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-112)

Source: [fix16.h:112](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L112)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [Repository: libfixmath: fix16_min](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L112)


<a id="method-capi_498a72045e026dfe"></a>
## `fix16_mod`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `fix16_t` | Dividend of the fixed-point remainder operation. † |
| `y` | `fix16_t` | Divisor of the fixed-point remainder operation. † |

**LMX result type:** `fix16_t`.

```c
extern fix16_t fix16_mod ( fix16_t x , fix16_t y ) FIXMATH_FUNC_ATTRS
```

Divides the first given fix16_t by the second and returns the result.

**Native result:** `fix16_t`.

**Call shape [`fix16_mod`](../number.lm2#L12491):**

```lm2
number\fixed\libfixmath\fix16_mod(input_x input_y)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fix16.c:475](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=en#line-475)

Source: [fix16.h:154](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L154) · [fix16.h:156](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L156)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [Repository: libfixmath: fix16_mod](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L156)


<a id="method-capi_dd1cc40a9a41698c"></a>
## `fix16_mul`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `inArg0` | `fix16_t` | Signed 16.16 fixed-point multiplicand. † |
| `inArg1` | `fix16_t` | Signed 16.16 fixed-point multiplicand. † |

**LMX result type:** `fix16_t`.

```c
extern fix16_t fix16_mul ( fix16_t inArg0 , fix16_t inArg1 ) FIXMATH_FUNC_ATTRS
```

Multiplies the two given fix16_t's and returns the result.

**Native result:** `fix16_t`.

**Call shape [`fix16_mul`](../number.lm2#L12330):**

```lm2
number\fixed\libfixmath\fix16_mul(input_inArg0 input_inArg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [fix16.c:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=en#line-71) · [fix16.c:116](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=en#line-116) · [fix16.c:177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=en#line-177)

Source: [fix16.h:136](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L136) · [fix16.h:138](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L138)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [Repository: libfixmath: fix16_mul](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L138)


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

**Call shape [`fix16_rad_to_deg`](../number.lm2#L12414):**

```lm2
number\fixed\libfixmath\fix16_rad_to_deg(input_radians)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [fix16.h:201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-201)

Source: [fix16.h:201](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L201)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [Repository: libfixmath: fix16_rad_to_deg](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L201)


<a id="method-capi_42c3fc7a50803630"></a>
## `fix16_sadd`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `fix16_t` | Signed 16.16 fixed-point addend. † |
| `b` | `fix16_t` | Signed 16.16 fixed-point addend. † |

**LMX result type:** `fix16_t`.

```c
extern fix16_t fix16_sadd ( fix16_t a , fix16_t b ) FIXMATH_FUNC_ATTRS
```

Saturating arithmetic

**Native result:** `fix16_t`.

**Call shape [`fix16_sadd`](../number.lm2#L12262):**

```lm2
number\fixed\libfixmath\fix16_sadd(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fix16.c:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=en#line-40)

Source: [fix16.c:39](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.c#L39) · [fix16.h:130](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L130) · [fix16.h:131](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L131)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [Repository: libfixmath: fix16_sadd](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L131)


<a id="method-capi_3767905c9b5ab296"></a>
## `fix16_sdiv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `inArg0` | `fix16_t` | Signed 16.16 fixed-point operand in inArg0 divided by inArg1. † |
| `inArg1` | `fix16_t` | Signed 16.16 fixed-point operand in inArg0 divided by inArg1. † |

**LMX result type:** `fix16_t`.

```c
extern fix16_t fix16_sdiv ( fix16_t inArg0 , fix16_t inArg1 ) FIXMATH_FUNC_ATTRS
```

Performs a saturated division (overflow-protected) of the first fix16_t by the second and returns the result.

Wrapper around fix16_div to add saturating arithmetic.

**Native result:** `fix16_t`.

**Call shape [`fix16_sdiv`](../number.lm2#L12337):**

```lm2
number\fixed\libfixmath\fix16_sdiv(input_inArg0 input_inArg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fix16.c:459](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=en#line-459)

Source: [fix16.c:458](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.c#L458) · [fix16.h:149](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L149) · [fix16.h:151](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L151)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [Repository: libfixmath: fix16_sdiv](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L151)


<a id="method-capi_fec4d45ce59e88c5"></a>
## `fix16_sin`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `inAngle` | `fix16_t` | Angle in radians represented as a signed 16.16 fixed-point value. † |

**LMX result type:** `fix16_t`.

```c
extern fix16_t fix16_sin ( fix16_t inAngle ) FIXMATH_FUNC_ATTRS
```

Returns the sine of the given fix16_t.

**Native result:** `fix16_t`.

**Call shape [`fix16_sin`](../number.lm2#L12299):**

```lm2
number\fixed\libfixmath\fix16_sin(input_inAngle)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fix16_trig.c:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_trig.c&lang=en#line-56)

Source: [fix16.h:172](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L172) · [fix16.h:174](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L174)

**Further reading:** [DevDocs: sin (related C operation)](https://devdocs.io/c/numeric/math/sin) · [Wikipedia: Trigonometric functions](https://en.wikipedia.org/wiki/Trigonometric_functions) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [Repository: libfixmath: fix16_sin](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L174)


<a id="method-capi_e120abc61c965d4c"></a>
## `fix16_sin_parabola`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `inAngle` | `fix16_t` | Angle in radians represented as a signed 16.16 fixed-point value. † |

**LMX result type:** `fix16_t`.

```c
extern fix16_t fix16_sin_parabola ( fix16_t inAngle ) FIXMATH_FUNC_ATTRS
```

Returns the sine of the given fix16_t.

**Native result:** `fix16_t`.

**Call shape [`fix16_sin_parabola`](../number.lm2#L12305):**

```lm2
number\fixed\libfixmath\fix16_sin_parabola(input_inAngle)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fix16_trig.c:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_trig.c&lang=en#line-23)

Source: [fix16.h:168](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L168) · [fix16.h:170](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L170)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [Repository: libfixmath: fix16_sin_parabola](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L170)


<a id="method-capi_5ead741d9d33ef88"></a>
## `fix16_slog2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `fix16_t` | 16.16 fixed-point value used for saturating base-two logarithm. † |

**LMX result type:** `fix16_t`.

```c
extern fix16_t fix16_slog2 ( fix16_t x ) FIXMATH_FUNC_ATTRS
```

Returns the saturated base 2 logarithm of the given fix16_t.

This is a wrapper for fix16_log2 which implements saturation arithmetic.

**Native result:** `fix16_t`.

**Call shape [`fix16_slog2`](../number.lm2#L12448):**

```lm2
number\fixed\libfixmath\fix16_slog2(input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fix16_exp.c:204](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_exp.c&lang=en#line-204)

Source: [fix16_exp.c:201](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16_exp.c#L201) · [fix16.h:231](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L231) · [fix16.h:233](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L233)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [Repository: libfixmath: fix16_slog2](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L233)


<a id="method-capi_18cdc5209b5d00e9"></a>
## `fix16_smul`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `inArg0` | `fix16_t` | Signed 16.16 fixed-point multiplicand. † |
| `inArg1` | `fix16_t` | Signed 16.16 fixed-point multiplicand. † |

**LMX result type:** `fix16_t`.

```c
extern fix16_t fix16_smul ( fix16_t inArg0 , fix16_t inArg1 ) FIXMATH_FUNC_ATTRS
```

Performs a saturated multiplication (overflow-protected) of the two given fix16_t's and returns the result.

Wrapper around fix16_mul to add saturating arithmetic.

**Native result:** `fix16_t`.

**Call shape [`fix16_smul`](../number.lm2#L12344):**

```lm2
number\fixed\libfixmath\fix16_smul(input_inArg0 input_inArg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fix16.c:258](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=en#line-258)

Source: [fix16.c:257](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.c#L257) · [fix16.h:145](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L145) · [fix16.h:147](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L147)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [Repository: libfixmath: fix16_smul](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L147)


<a id="method-capi_0516cccff336be1e"></a>
## `fix16_sq`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `fix16_t` | 16.16 fixed-point value used for square. † |

**LMX result type:** `fix16_t`.

```c
static inline fix16_t fix16_sq ( fix16_t x )
```

Returns the square of the given fix16_t.

**Native result:** `fix16_t`.

**Call shape [`fix16_sq`](../number.lm2#L12454):**

```lm2
number\fixed\libfixmath\fix16_sq(input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [fix16.h:216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-216)

Source: [fix16.h:214](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L214) · [fix16.h:216](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L216)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [Repository: libfixmath: fix16_sq](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L216)


<a id="method-capi_160cee2b171c190d"></a>
## `fix16_sqrt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `inValue` | `fix16_t` | 16.16 fixed-point value used for square root. † |

**LMX result type:** `fix16_t`.

```c
extern fix16_t fix16_sqrt ( fix16_t inValue ) FIXMATH_FUNC_ATTRS
```

Returns the square root of the given fix16_t.

The square root algorithm is quite directly from
http://en.wikipedia.org/wiki/Methods_of_computing_square_roots#Binary_numeral_system_.28base_2.29
An important difference is that it is split to two parts
in order to use only 32-bit operations.

Note that for negative numbers we return -sqrt(-inValue).
Not sure if someone relies on this behaviour, but not going
to break it for now. It doesn't slow the code much overall.

**Native result:** `fix16_t`.

**Call shape [`fix16_sqrt`](../number.lm2#L12384):**

```lm2
number\fixed\libfixmath\fix16_sqrt(input_inValue)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fix16_sqrt.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_sqrt.c&lang=en#line-12)

Source: [fix16_sqrt.c:3](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16_sqrt.c#L3) · [fix16.h:210](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L210) · [fix16.h:212](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L212)

**Further reading:** [DevDocs: sqrt (related C operation)](https://devdocs.io/c/numeric/math/sqrt) · [Wikipedia: Nth root](https://en.wikipedia.org/wiki/Nth_root) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [Repository: libfixmath: fix16_sqrt](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L212)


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

**Call shape [`fix16_ssub`](../number.lm2#L12268):**

```lm2
number\fixed\libfixmath\fix16_ssub(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fix16.c:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=en#line-51)

Source: [fix16.h:132](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L132)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [Repository: libfixmath: fix16_ssub](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L132)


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

**Call shape [`fix16_sub`](../number.lm2#L12274):**

```lm2
number\fixed\libfixmath\fix16_sub(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fix16.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=en#line-25)

**Implementation in header:** [fix16.h:123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-123)

Source: [fix16.h:128](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L128)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [Repository: libfixmath: fix16_sub](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L128)


<a id="method-capi_8627d20720866ff6"></a>
## `fix16_tan`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `inAngle` | `fix16_t` | Angle in radians represented as a signed 16.16 fixed-point value. † |

**LMX result type:** `fix16_t`.

```c
extern fix16_t fix16_tan ( fix16_t inAngle ) FIXMATH_FUNC_ATTRS
```

Returns the tangent of the given fix16_t.

**Native result:** `fix16_t`.

**Call shape [`fix16_tan`](../number.lm2#L12311):**

```lm2
number\fixed\libfixmath\fix16_tan(input_inAngle)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fix16_trig.c:125](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_trig.c&lang=en#line-125)

Source: [fix16.h:180](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L180) · [fix16.h:182](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L182)

**Further reading:** [DevDocs: tan (related C operation)](https://devdocs.io/c/numeric/math/tan) · [Wikipedia: Trigonometric functions](https://en.wikipedia.org/wiki/Trigonometric_functions) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [Repository: libfixmath: fix16_tan](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L182)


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

**Call shape [`fix16_to_dbl`](../number.lm2#L12224):**

```lm2
number\fixed\libfixmath\fix16_to_dbl(input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [fix16.h:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-59)

Source: [fix16.h:59](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L59)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [Repository: libfixmath: fix16_to_dbl](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L59)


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

**Call shape [`fix16_to_float`](../number.lm2#L12233):**

```lm2
number\fixed\libfixmath\fix16_to_float(input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [fix16.h:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-58)

Source: [fix16.h:58](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L58)

**Further reading:** [DevDocs: Numeric conversions (related C reference)](https://devdocs.io/c/language/conversion) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [Repository: libfixmath: fix16_to_float](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L58)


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

**Call shape [`fix16_to_int`](../number.lm2#L12242):**

```lm2
number\fixed\libfixmath\fix16_to_int(input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [fix16.h:61](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-61)

Source: [fix16.h:61](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L61)

**Further reading:** [DevDocs: Numeric conversions (related C reference)](https://devdocs.io/c/language/conversion) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [Repository: libfixmath: fix16_to_int](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L61)


<a id="method-capi_1cde697f21d1a5fd"></a>
## `fix16_to_str`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `fix16_t` | 16.16 fixed-point value to format as decimal text. † |
| `buf` | `@char` | Destination for the zero-terminated decimal representation. † |
| `decimals` | `int` | Requested number of fractional decimal places in the formatted string. † |

```c
extern void fix16_to_str ( fix16_t value , char * buf , int decimals )
```

Convert fix16_t value to a string. Required buffer length for largest values is 13 bytes.

**Native result:** `void`.

**Call shape [`fix16_to_str`](../number.lm2#L12591):**

```lm2
number\fixed\libfixmath\fix16_to_str(input_value input_buf input_decimals)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fix16_str.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_str.c&lang=en#line-44)

Source: [fix16.h:235](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L235) · [fix16.h:238](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L238)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [Repository: libfixmath: fix16_to_str](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L238)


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

**Call shape [`fix_abs`](../number.lm2#L12405):**

```lm2
number\fixed\libfixmath\fix_abs(input_in)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [fix16.h:246](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=en#line-246)

Source: [fix16.h:246](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L246)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [Repository: libfixmath: fix_abs](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fix16.h#L246)


<a id="method-capi_618bdcb3cef9e74d"></a>
## `fract32_create`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `inNumerator` | `uint32_t` | the unsigned integer numerator |
| `inDenominator` | `uint32_t` | the unsigned integer denominator |

**LMX result type:** `fract32_t`.

```c
extern fract32_t fract32_create ( uint32_t inNumerator , uint32_t inDenominator )
```

Creates a fraction using unsigned integers.

**Result:** a fraction using the given numerator and denominator

**Call shape [`fract32_create`](../number.lm2#L12633):**

```lm2
number\fixed\libfixmath\fract32_create(input_inNumerator input_inDenominator)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fract32.c:5](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffract32.c&lang=en#line-5)

Source: [fract32.h:17](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fract32.h#L17) · [fract32.h:22](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fract32.h#L22)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [Repository: libfixmath: fract32_create](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fract32.h#L22)


<a id="method-capi_2ba7596543c72b46"></a>
## `fract32_invert`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `inFract` | `fract32_t` | Encoded fraction used as the multiplier or inverted by swapping its numerator and denominator. † |

**LMX result type:** `fract32_t`.

```c
extern fract32_t fract32_invert ( fract32_t inFract )
```

Inverts the given fraction, swapping the numerator and the denominator.

**Native result:** `fract32_t`.

**Call shape [`fract32_invert`](../number.lm2#L12522):**

```lm2
number\fixed\libfixmath\fract32_invert(input_inFract)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fract32.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffract32.c&lang=en#line-27)

Source: [fract32.h:24](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fract32.h#L24) · [fract32.h:26](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fract32.h#L26)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [Repository: libfixmath: fract32_invert](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fract32.h#L26)


<a id="method-capi_c700a5e255bdb3df"></a>
## `fract32_smul`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `inVal` | `int32_t` | Native integer multiplied by the encoded fraction with saturation on overflow. † |
| `inFract` | `fract32_t` | Encoded fraction used as the multiplier or inverted by swapping its numerator and denominator. † |

**LMX result type:** `int32_t`.

```c
extern int32_t fract32_smul ( int32_t inVal , fract32_t inFract )
```

Performs saturated (overflow-protected) multiplication with the two given fractions and returns the result as a signed integer.

**Native result:** `int32_t`.

**Call shape [`fract32_smul`](../number.lm2#L12605):**

```lm2
number\fixed\libfixmath\fract32_smul(input_inVal input_inFract)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fract32.c:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffract32.c&lang=en#line-36)

Source: [fract32.h:33](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fract32.h#L33) · [fract32.h:35](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fract32.h#L35)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [Repository: libfixmath: fract32_smul](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fract32.h#L35)


<a id="method-capi_3bb07d635308c741"></a>
## `fract32_usmul`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `inVal` | `uint32_t` | Native integer multiplied by the encoded fraction with saturation on overflow. † |
| `inFract` | `fract32_t` | Encoded fraction used as the multiplier or inverted by swapping its numerator and denominator. † |

**LMX result type:** `uint32_t`.

```c
extern uint32_t fract32_usmul ( uint32_t inVal , fract32_t inFract )
```

Performs unsigned saturated (overflow-protected) multiplication with the two given fractions and returns the result as an unsigned integer.

**Native result:** `uint32_t`.

**Call shape [`fract32_usmul`](../number.lm2#L12619):**

```lm2
number\fixed\libfixmath\fract32_usmul(input_inVal input_inFract)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fract32.c:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffract32.c&lang=en#line-32)

Source: [fract32.h:29](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fract32.h#L29) · [fract32.h:31](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fract32.h#L31)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [Repository: libfixmath: fract32_usmul](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/fract32.h#L31)


<a id="method-capi_f94f26a077d4e61b"></a>
## `uint32_log2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `inVal` | `uint32_t` | Unsigned integer whose base-two logarithm is evaluated. † |

**LMX result type:** `uint32_t`.

```c
extern uint32_t uint32_log2 ( uint32_t inVal )
```

Performs an unsigned log-base2 on the specified unsigned integer and returns the result.

**Native result:** `uint32_t`.

**Call shape [`uint32_log2`](../number.lm2#L12643):**

```lm2
number\fixed\libfixmath\uint32_log2(input_inVal)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [uint32.c:5](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Fuint32.c&lang=en#line-5)

Source: [uint32.h:15](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/uint32.h#L15) · [uint32.h:17](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/uint32.h#L17)

**Further reading:** [DevDocs: log2 (related C operation)](https://devdocs.io/c/numeric/math/log2) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Fixed-point arithmetic](https://en.wikipedia.org/wiki/Fixed-point_arithmetic) · [Repository: libfixmath: uint32_log2](https://github.com/PetteriAimonen/libfixmath/blob/aa19cbf9142cc41344608bd2dec07fa12e35b55a/libfixmath/uint32.h#L17)
