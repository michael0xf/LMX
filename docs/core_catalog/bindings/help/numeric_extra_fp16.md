# numeric_extra:fp16 — method reference

Pinned source version: `snapshot 782eea126dc5`. License: MIT.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

<a id="method-capi_787b339a01eaeb12"></a>
## `fp16_alt_from_fp32_value`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `f` | `float` | Parameter of the source C declaration. |

```c
static inline uint16_t fp16_alt_from_fp32_value ( float f )
```

Convert a 32-bit floating-point number in IEEE single-precision format to a 16-bit floating-point number in ARM alternative half-precision format, in bit representation.

**Native result:** `uint16_t`.

note: The implementation relies on IEEE-like (no assumption about rounding mode and no operations on denormals)
floating-point operations and bitcasts between integer and floating-point variables.

**Call shape:**

```lm2
number\float\fp16\fp16_alt_from_fp32_value(f := input_f)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fp16.h:487](https://github.com/Maratyszcza/FP16/blob/782eea126dc5c755827be751a099eb01826175cf/include/fp16/fp16.h#L487) · [fp16.h:494](https://github.com/Maratyszcza/FP16/blob/782eea126dc5c755827be751a099eb01826175cf/include/fp16/fp16.h#L494)


<a id="method-capi_e9c66d559c0d3541"></a>
## `fp16_alt_to_fp32_bits`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `h` | `uint16_t` | Parameter of the source C declaration. |

```c
static inline uint32_t fp16_alt_to_fp32_bits ( uint16_t h )
```

Convert a 16-bit floating-point number in ARM alternative half-precision format, in bit representation, to a 32-bit floating-point number in IEEE single-precision format, in bit representation.

**Native result:** `uint32_t`.

note: The implementation doesn't use any floating-point operations.

**Call shape:**

```lm2
number\float\fp16\fp16_alt_to_fp32_bits(h := input_h)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fp16.h:313](https://github.com/Maratyszcza/FP16/blob/782eea126dc5c755827be751a099eb01826175cf/include/fp16/fp16.h#L313) · [fp16.h:319](https://github.com/Maratyszcza/FP16/blob/782eea126dc5c755827be751a099eb01826175cf/include/fp16/fp16.h#L319)


<a id="method-capi_d4fe9dfd00889900"></a>
## `fp16_alt_to_fp32_value`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `h` | `uint16_t` | Parameter of the source C declaration. |

```c
static inline float fp16_alt_to_fp32_value ( uint16_t h )
```

Convert a 16-bit floating-point number in ARM alternative half-precision format, in bit representation, to a 32-bit floating-point number in IEEE single-precision format.

**Native result:** `float`.

note: The implementation relies on IEEE-like (no assumption about rounding mode and no operations on denormals)
floating-point operations and bitcasts between integer and floating-point variables.

**Call shape:**

```lm2
number\float\fp16\fp16_alt_to_fp32_value(h := input_h)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fp16.h:385](https://github.com/Maratyszcza/FP16/blob/782eea126dc5c755827be751a099eb01826175cf/include/fp16/fp16.h#L385) · [fp16.h:392](https://github.com/Maratyszcza/FP16/blob/782eea126dc5c755827be751a099eb01826175cf/include/fp16/fp16.h#L392)


<a id="method-capi_e913ebfed223b8ee"></a>
## `fp16_ieee_from_fp32_value`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `f` | `float` | Parameter of the source C declaration. |

```c
static inline uint16_t fp16_ieee_from_fp32_value ( float f )
```

Convert a 32-bit floating-point number in IEEE single-precision format to a 16-bit floating-point number in IEEE half-precision format, in bit representation.

**Native result:** `uint16_t`.

note: The implementation relies on IEEE-like (no assumption about rounding mode and no operations on denormals)
floating-point operations and bitcasts between integer and floating-point variables.

**Call shape:**

```lm2
number\float\fp16\fp16_ieee_from_fp32_value(f := input_f)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fp16.h:249](https://github.com/Maratyszcza/FP16/blob/782eea126dc5c755827be751a099eb01826175cf/include/fp16/fp16.h#L249) · [fp16.h:256](https://github.com/Maratyszcza/FP16/blob/782eea126dc5c755827be751a099eb01826175cf/include/fp16/fp16.h#L256)


<a id="method-capi_28c5f578890d1dbf"></a>
## `fp16_ieee_to_fp32_bits`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `h` | `uint16_t` | Parameter of the source C declaration. |

```c
static inline uint32_t fp16_ieee_to_fp32_bits ( uint16_t h )
```

Convert a 16-bit floating-point number in IEEE half-precision format, in bit representation, to a 32-bit floating-point number in IEEE single-precision format, in bit representation.

**Native result:** `uint32_t`.

note: The implementation doesn't use any floating-point operations.

**Call shape:**

```lm2
number\float\fp16\fp16_ieee_to_fp32_bits(h := input_h)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fp16.h:27](https://github.com/Maratyszcza/FP16/blob/782eea126dc5c755827be751a099eb01826175cf/include/fp16/fp16.h#L27) · [fp16.h:33](https://github.com/Maratyszcza/FP16/blob/782eea126dc5c755827be751a099eb01826175cf/include/fp16/fp16.h#L33)


<a id="method-capi_489e42148ed8b5b6"></a>
## `fp16_ieee_to_fp32_value`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `h` | `uint16_t` | Parameter of the source C declaration. |

```c
static inline float fp16_ieee_to_fp32_value ( uint16_t h )
```

Convert a 16-bit floating-point number in IEEE half-precision format, in bit representation, to a 32-bit floating-point number in IEEE single-precision format.

**Native result:** `float`.

note: The implementation relies on IEEE-like (no assumption about rounding mode and no operations on denormals)
floating-point operations and bitcasts between integer and floating-point variables.

**Call shape:**

```lm2
number\float\fp16\fp16_ieee_to_fp32_value(h := input_h)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fp16.h:108](https://github.com/Maratyszcza/FP16/blob/782eea126dc5c755827be751a099eb01826175cf/include/fp16/fp16.h#L108) · [fp16.h:115](https://github.com/Maratyszcza/FP16/blob/782eea126dc5c755827be751a099eb01826175cf/include/fp16/fp16.h#L115)


<a id="method-capi_116ba00baa7b24a7"></a>
## `lmx_fp16_alt_from_float`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `value` | `float` | Parameter of the source C declaration. |

```c
uint16_t lmx_fp16_alt_from_float ( float value )
```

**Native result:** `uint16_t`.

**Call shape:**

```lm2
number\float\fp16\lmx_fp16_alt_from_float(value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_fp16.h:8](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/numeric_extra/include/lmx_fp16.h#L8)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_21e753e6992e30af"></a>
## `lmx_fp16_alt_to_float`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `encoded` | `uint16_t` | Parameter of the source C declaration. |

```c
float lmx_fp16_alt_to_float ( uint16_t encoded )
```

**Native result:** `float`.

**Call shape:**

```lm2
number\float\fp16\lmx_fp16_alt_to_float(encoded := input_encoded)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_fp16.h:7](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/numeric_extra/include/lmx_fp16.h#L7)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_13a34a69631f0371"></a>
## `lmx_fp16_ieee_from_float`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `value` | `float` | Parameter of the source C declaration. |

```c
uint16_t lmx_fp16_ieee_from_float ( float value )
```

**Native result:** `uint16_t`.

**Call shape:**

```lm2
number\float\fp16\lmx_fp16_ieee_from_float(value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_fp16.h:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/numeric_extra/include/lmx_fp16.h#L6)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e39a35e284e54833"></a>
## `lmx_fp16_ieee_to_float`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `encoded` | `uint16_t` | Parameter of the source C declaration. |

```c
float lmx_fp16_ieee_to_float ( uint16_t encoded )
```

Explicit scalar C entries for header-only FP16; no native half ABI needed.

**Native result:** `float`.

**Call shape:**

```lm2
number\float\fp16\lmx_fp16_ieee_to_float(encoded := input_encoded)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_fp16.h:4](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/numeric_extra/include/lmx_fp16.h#L4) · [lmx_fp16.h:5](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/numeric_extra/include/lmx_fp16.h#L5)
