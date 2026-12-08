# numeric_extra:fp16 — method reference

Pinned source version: `snapshot 782eea126dc5`. License: MIT.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a reviewed interpretation from the argument name, type and function context; supporting sources appear with the function.

<a id="method-capi_787b339a01eaeb12"></a>
## `fp16_alt_from_fp32_value`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `float` | 32-bit floating-point value to encode in alternative ARM half-precision format. † |

**LMX result type:** `uint16_t`.

```c
static inline uint16_t fp16_alt_from_fp32_value ( float f )
```

Convert a 32-bit floating-point number in IEEE single-precision format to a 16-bit floating-point number in ARM alternative half-precision format, in bit representation.

**Native result:** `uint16_t`.

note: The implementation relies on IEEE-like (no assumption about rounding mode and no operations on denormals)
floating-point operations and bitcasts between integer and floating-point variables.

**Call shape [`fp16_alt_from_fp32_value`](../number.lm2#L12780):**

```lm2
number\float\fp16\fp16_alt_from_fp32_value(input_f)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [fp16.h:494](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=en#line-494)

Source: [fp16.h:487](https://github.com/Maratyszcza/FP16/blob/782eea126dc5c755827be751a099eb01826175cf/include/fp16/fp16.h#L487) · [fp16.h:494](https://github.com/Maratyszcza/FP16/blob/782eea126dc5c755827be751a099eb01826175cf/include/fp16/fp16.h#L494)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Half-precision floating-point format](https://en.wikipedia.org/wiki/Half-precision_floating-point_format) · [Repository: fp16: fp16_alt_from_fp32_value](https://github.com/Maratyszcza/FP16/blob/782eea126dc5c755827be751a099eb01826175cf/include/fp16/fp16.h#L494)


<a id="method-capi_e9c66d559c0d3541"></a>
## `fp16_alt_to_fp32_bits`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `h` | `uint16_t` | 16-bit alternative ARM half-precision representation to decode into binary32. † |

**LMX result type:** `uint32_t`.

```c
static inline uint32_t fp16_alt_to_fp32_bits ( uint16_t h )
```

Convert a 16-bit floating-point number in ARM alternative half-precision format, in bit representation, to a 32-bit floating-point number in IEEE single-precision format, in bit representation.

**Native result:** `uint32_t`.

note: The implementation doesn't use any floating-point operations.

**Call shape [`fp16_alt_to_fp32_bits`](../number.lm2#L12846):**

```lm2
number\float\fp16\fp16_alt_to_fp32_bits(input_h)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [fp16.h:319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=en#line-319)

Source: [fp16.h:313](https://github.com/Maratyszcza/FP16/blob/782eea126dc5c755827be751a099eb01826175cf/include/fp16/fp16.h#L313) · [fp16.h:319](https://github.com/Maratyszcza/FP16/blob/782eea126dc5c755827be751a099eb01826175cf/include/fp16/fp16.h#L319)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Half-precision floating-point format](https://en.wikipedia.org/wiki/Half-precision_floating-point_format) · [Repository: fp16: fp16_alt_to_fp32_bits](https://github.com/Maratyszcza/FP16/blob/782eea126dc5c755827be751a099eb01826175cf/include/fp16/fp16.h#L319)


<a id="method-capi_d4fe9dfd00889900"></a>
## `fp16_alt_to_fp32_value`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `h` | `uint16_t` | 16-bit alternative ARM half-precision representation to decode into binary32. † |

**LMX result type:** `float`.

```c
static inline float fp16_alt_to_fp32_value ( uint16_t h )
```

Convert a 16-bit floating-point number in ARM alternative half-precision format, in bit representation, to a 32-bit floating-point number in IEEE single-precision format.

**Native result:** `float`.

note: The implementation relies on IEEE-like (no assumption about rounding mode and no operations on denormals)
floating-point operations and bitcasts between integer and floating-point variables.

**Call shape [`fp16_alt_to_fp32_value`](../number.lm2#L12828):**

```lm2
number\float\fp16\fp16_alt_to_fp32_value(input_h)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [fp16.h:392](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=en#line-392)

Source: [fp16.h:385](https://github.com/Maratyszcza/FP16/blob/782eea126dc5c755827be751a099eb01826175cf/include/fp16/fp16.h#L385) · [fp16.h:392](https://github.com/Maratyszcza/FP16/blob/782eea126dc5c755827be751a099eb01826175cf/include/fp16/fp16.h#L392)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Half-precision floating-point format](https://en.wikipedia.org/wiki/Half-precision_floating-point_format) · [Repository: fp16: fp16_alt_to_fp32_value](https://github.com/Maratyszcza/FP16/blob/782eea126dc5c755827be751a099eb01826175cf/include/fp16/fp16.h#L392)


<a id="method-capi_e913ebfed223b8ee"></a>
## `fp16_ieee_from_fp32_value`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `float` | 32-bit floating-point value to encode in IEEE binary16 format. † |

**LMX result type:** `uint16_t`.

```c
static inline uint16_t fp16_ieee_from_fp32_value ( float f )
```

Convert a 32-bit floating-point number in IEEE single-precision format to a 16-bit floating-point number in IEEE half-precision format, in bit representation.

**Native result:** `uint16_t`.

note: The implementation relies on IEEE-like (no assumption about rounding mode and no operations on denormals)
floating-point operations and bitcasts between integer and floating-point variables.

**Call shape [`fp16_ieee_from_fp32_value`](../number.lm2#L12787):**

```lm2
number\float\fp16\fp16_ieee_from_fp32_value(input_f)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [fp16.h:256](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=en#line-256)

Source: [fp16.h:249](https://github.com/Maratyszcza/FP16/blob/782eea126dc5c755827be751a099eb01826175cf/include/fp16/fp16.h#L249) · [fp16.h:256](https://github.com/Maratyszcza/FP16/blob/782eea126dc5c755827be751a099eb01826175cf/include/fp16/fp16.h#L256)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Half-precision floating-point format](https://en.wikipedia.org/wiki/Half-precision_floating-point_format) · [Repository: fp16: fp16_ieee_from_fp32_value](https://github.com/Maratyszcza/FP16/blob/782eea126dc5c755827be751a099eb01826175cf/include/fp16/fp16.h#L256)


<a id="method-capi_28c5f578890d1dbf"></a>
## `fp16_ieee_to_fp32_bits`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `h` | `uint16_t` | 16-bit IEEE binary16 representation to decode into binary32. † |

**LMX result type:** `uint32_t`.

```c
static inline uint32_t fp16_ieee_to_fp32_bits ( uint16_t h )
```

Convert a 16-bit floating-point number in IEEE half-precision format, in bit representation, to a 32-bit floating-point number in IEEE single-precision format, in bit representation.

**Native result:** `uint32_t`.

note: The implementation doesn't use any floating-point operations.

**Call shape [`fp16_ieee_to_fp32_bits`](../number.lm2#L12853):**

```lm2
number\float\fp16\fp16_ieee_to_fp32_bits(input_h)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [fp16.h:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=en#line-33)

Source: [fp16.h:27](https://github.com/Maratyszcza/FP16/blob/782eea126dc5c755827be751a099eb01826175cf/include/fp16/fp16.h#L27) · [fp16.h:33](https://github.com/Maratyszcza/FP16/blob/782eea126dc5c755827be751a099eb01826175cf/include/fp16/fp16.h#L33)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Half-precision floating-point format](https://en.wikipedia.org/wiki/Half-precision_floating-point_format) · [Repository: fp16: fp16_ieee_to_fp32_bits](https://github.com/Maratyszcza/FP16/blob/782eea126dc5c755827be751a099eb01826175cf/include/fp16/fp16.h#L33)


<a id="method-capi_489e42148ed8b5b6"></a>
## `fp16_ieee_to_fp32_value`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `h` | `uint16_t` | 16-bit IEEE binary16 representation to decode into binary32. † |

**LMX result type:** `float`.

```c
static inline float fp16_ieee_to_fp32_value ( uint16_t h )
```

Convert a 16-bit floating-point number in IEEE half-precision format, in bit representation, to a 32-bit floating-point number in IEEE single-precision format.

**Native result:** `float`.

note: The implementation relies on IEEE-like (no assumption about rounding mode and no operations on denormals)
floating-point operations and bitcasts between integer and floating-point variables.

**Call shape [`fp16_ieee_to_fp32_value`](../number.lm2#L12835):**

```lm2
number\float\fp16\fp16_ieee_to_fp32_value(input_h)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [fp16.h:115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=en#line-115)

Source: [fp16.h:108](https://github.com/Maratyszcza/FP16/blob/782eea126dc5c755827be751a099eb01826175cf/include/fp16/fp16.h#L108) · [fp16.h:115](https://github.com/Maratyszcza/FP16/blob/782eea126dc5c755827be751a099eb01826175cf/include/fp16/fp16.h#L115)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Half-precision floating-point format](https://en.wikipedia.org/wiki/Half-precision_floating-point_format) · [Repository: fp16: fp16_ieee_to_fp32_value](https://github.com/Maratyszcza/FP16/blob/782eea126dc5c755827be751a099eb01826175cf/include/fp16/fp16.h#L115)


<a id="method-capi_116ba00baa7b24a7"></a>
## `lmx_fp16_alt_from_float`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `float` | 32-bit floating-point value to encode in alternative ARM half-precision format. † |

**LMX result type:** `uint16_t`.

```c
uint16_t lmx_fp16_alt_from_float ( float value )
```

**Native result:** `uint16_t`.

**Call shape [`lmx_fp16_alt_from_float`](../number.lm2#L12796):**

```lm2
number\float\fp16\lmx_fp16_alt_from_float(input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [lmx_fp16.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnumeric_extra%2Fsrc%2Flmx_fp16.c&lang=en#line-6)

Source: [lmx_fp16.h:8](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/numeric_extra/include/lmx_fp16.h#L8)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Half-precision floating-point format](https://en.wikipedia.org/wiki/Half-precision_floating-point_format) · [Repository: fp16](https://github.com/Maratyszcza/FP16)


<a id="method-capi_21e753e6992e30af"></a>
## `lmx_fp16_alt_to_float`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `encoded` | `uint16_t` | 16-bit alternative ARM half-precision representation to decode into binary32. † |

**LMX result type:** `float`.

```c
float lmx_fp16_alt_to_float ( uint16_t encoded )
```

**Native result:** `float`.

**Call shape [`lmx_fp16_alt_to_float`](../number.lm2#L12811):**

```lm2
number\float\fp16\lmx_fp16_alt_to_float(input_encoded)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [lmx_fp16.c:5](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnumeric_extra%2Fsrc%2Flmx_fp16.c&lang=en#line-5)

Source: [lmx_fp16.h:7](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/numeric_extra/include/lmx_fp16.h#L7)

**Further reading:** [DevDocs: Numeric conversions (related C reference)](https://devdocs.io/c/language/conversion) · [Wikipedia: Half-precision floating-point format](https://en.wikipedia.org/wiki/Half-precision_floating-point_format) · [Repository: fp16](https://github.com/Maratyszcza/FP16)


<a id="method-capi_13a34a69631f0371"></a>
## `lmx_fp16_ieee_from_float`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `float` | 32-bit floating-point value to encode in IEEE binary16 format. † |

**LMX result type:** `uint16_t`.

```c
uint16_t lmx_fp16_ieee_from_float ( float value )
```

**Native result:** `uint16_t`.

**Call shape [`lmx_fp16_ieee_from_float`](../number.lm2#L12801):**

```lm2
number\float\fp16\lmx_fp16_ieee_from_float(input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [lmx_fp16.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnumeric_extra%2Fsrc%2Flmx_fp16.c&lang=en#line-4)

Source: [lmx_fp16.h:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/numeric_extra/include/lmx_fp16.h#L6)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Half-precision floating-point format](https://en.wikipedia.org/wiki/Half-precision_floating-point_format) · [Repository: fp16](https://github.com/Maratyszcza/FP16)


<a id="method-capi_e39a35e284e54833"></a>
## `lmx_fp16_ieee_to_float`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `encoded` | `uint16_t` | 16-bit IEEE binary16 representation to decode into binary32. † |

**LMX result type:** `float`.

```c
float lmx_fp16_ieee_to_float ( uint16_t encoded )
```

Explicit scalar C entries for header-only FP16; no native half ABI needed.

**Native result:** `float`.

**Call shape [`lmx_fp16_ieee_to_float`](../number.lm2#L12817):**

```lm2
number\float\fp16\lmx_fp16_ieee_to_float(input_encoded)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [lmx_fp16.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnumeric_extra%2Fsrc%2Flmx_fp16.c&lang=en#line-3)

Source: [lmx_fp16.h:4](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/numeric_extra/include/lmx_fp16.h#L4) · [lmx_fp16.h:5](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/numeric_extra/include/lmx_fp16.h#L5)

**Further reading:** [DevDocs: Numeric conversions (related C reference)](https://devdocs.io/c/language/conversion) · [Wikipedia: Half-precision floating-point format](https://en.wikipedia.org/wiki/Half-precision_floating-point_format) · [Repository: fp16](https://github.com/Maratyszcza/FP16)
