# numeric_extra:fp16 — method reference

Pinned source version: `snapshot 782eea126dc5`. License: MIT.

<a id="example"></a>
## LMX example · `lmx_fp16_ieee_to_float`

The file holds an IEEE binary16 value. Decode bit pattern `0x3E00` as a float.

```lm2
DecodeHalf:
    return: float
    run:
        uint16_t: bits := 0x3E00
        return: number\float\fp16\lmx_fp16_ieee_to_float(bits)
```

The value is 1.5. Converting the pattern as an ordinary integer would produce a different number.

[`lmx_fp16_ieee_to_float`](#method-capi_e39a35e284e54833)

## Practical examples

- [Storing a sample in half precision](#scenario-more_science_half_precision_storage)

## Function examples

[`fp16_ieee_to_fp32_value`](#worked-capi_489e42148ed8b5b6)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_787b339a01eaeb12"></a>
## `fp16_alt_from_fp32_value`

Convert a 32-bit floating-point number in IEEE single-precision format to a 16-bit floating-point number in ARM alternative half-precision format, in bit representation.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `float` | 32-bit floating-point value to encode in alternative ARM half-precision format. † |

**LMX result type:** `uint16_t`.

```c
static inline uint16_t fp16_alt_from_fp32_value ( float f )
```

**Native result:** `uint16_t`.

**Call shape [`fp16_alt_from_fp32_value`](../number.lm2#L13039):**

```lm2
number\float\fp16\fp16_alt_from_fp32_value(input_f)
```

<details>
<summary>Details from the library documentation</summary>

note: The implementation relies on IEEE-like (no assumption about rounding mode and no operations on denormals)
floating-point operations and bitcasts between integer and floating-point variables.

</details>

**Implementation in header:** [fp16.h:494](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=en#line-494) · [LMX adapter: number.lm2:13032](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13032)

Source: [fp16.h:487](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=en#line-487) · [LMX adapter: number.lm2:13032](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13032) · [fp16.h:494](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=en#line-494) · [LMX adapter: number.lm2:13032](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13032)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Half-precision floating-point format](https://en.wikipedia.org/wiki/Half-precision_floating-point_format) · [C source: fp16.h:494 (fp16: fp16_alt_from_fp32_value)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=en#line-494) · [LMX adapter: number.lm2:13032](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13032)


<a id="method-capi_e9c66d559c0d3541"></a>
## `fp16_alt_to_fp32_bits`

Convert a 16-bit floating-point number in ARM alternative half-precision format, in bit representation, to a 32-bit floating-point number in IEEE single-precision format, in bit representation.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `h` | `uint16_t` | 16-bit alternative ARM half-precision representation to decode into binary32. † |

**LMX result type:** `uint32_t`.

```c
static inline uint32_t fp16_alt_to_fp32_bits ( uint16_t h )
```

**Native result:** `uint32_t`.

**Call shape [`fp16_alt_to_fp32_bits`](../number.lm2#L13105):**

```lm2
number\float\fp16\fp16_alt_to_fp32_bits(input_h)
```

<details>
<summary>Details from the library documentation</summary>

note: The implementation doesn't use any floating-point operations.

</details>

**Implementation in header:** [fp16.h:319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=en#line-319) · [LMX adapter: number.lm2:13098](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13098)

Source: [fp16.h:313](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=en#line-313) · [LMX adapter: number.lm2:13098](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13098) · [fp16.h:319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=en#line-319) · [LMX adapter: number.lm2:13098](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13098)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Half-precision floating-point format](https://en.wikipedia.org/wiki/Half-precision_floating-point_format) · [C source: fp16.h:319 (fp16: fp16_alt_to_fp32_bits)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=en#line-319) · [LMX adapter: number.lm2:13098](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13098)


<a id="method-capi_d4fe9dfd00889900"></a>
## `fp16_alt_to_fp32_value`

Convert a 16-bit floating-point number in ARM alternative half-precision format, in bit representation, to a 32-bit floating-point number in IEEE single-precision format.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `h` | `uint16_t` | 16-bit alternative ARM half-precision representation to decode into binary32. † |

**LMX result type:** `float`.

```c
static inline float fp16_alt_to_fp32_value ( uint16_t h )
```

**Native result:** `float`.

**Call shape [`fp16_alt_to_fp32_value`](../number.lm2#L13087):**

```lm2
number\float\fp16\fp16_alt_to_fp32_value(input_h)
```

<details>
<summary>Details from the library documentation</summary>

note: The implementation relies on IEEE-like (no assumption about rounding mode and no operations on denormals)
floating-point operations and bitcasts between integer and floating-point variables.

</details>

**Implementation in header:** [fp16.h:392](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=en#line-392) · [LMX adapter: number.lm2:13080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13080)

Source: [fp16.h:385](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=en#line-385) · [LMX adapter: number.lm2:13080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13080) · [fp16.h:392](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=en#line-392) · [LMX adapter: number.lm2:13080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13080)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Half-precision floating-point format](https://en.wikipedia.org/wiki/Half-precision_floating-point_format) · [C source: fp16.h:392 (fp16: fp16_alt_to_fp32_value)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=en#line-392) · [LMX adapter: number.lm2:13080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13080)


<a id="method-capi_e913ebfed223b8ee"></a>
## `fp16_ieee_from_fp32_value`

Convert a 32-bit floating-point number in IEEE single-precision format to a 16-bit floating-point number in IEEE half-precision format, in bit representation.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `float` | 32-bit floating-point value to encode in IEEE binary16 format. † |

**LMX result type:** `uint16_t`.

```c
static inline uint16_t fp16_ieee_from_fp32_value ( float f )
```

**Native result:** `uint16_t`.

**Call shape [`fp16_ieee_from_fp32_value`](../number.lm2#L13046):**

```lm2
number\float\fp16\fp16_ieee_from_fp32_value(input_f)
```

<details>
<summary>Details from the library documentation</summary>

note: The implementation relies on IEEE-like (no assumption about rounding mode and no operations on denormals)
floating-point operations and bitcasts between integer and floating-point variables.

</details>

**Implementation in header:** [fp16.h:256](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=en#line-256) · [LMX adapter: number.lm2:13032](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13032)

Source: [fp16.h:249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=en#line-249) · [LMX adapter: number.lm2:13032](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13032) · [fp16.h:256](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=en#line-256) · [LMX adapter: number.lm2:13032](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13032)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Half-precision floating-point format](https://en.wikipedia.org/wiki/Half-precision_floating-point_format) · [C source: fp16.h:256 (fp16: fp16_ieee_from_fp32_value)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=en#line-256) · [LMX adapter: number.lm2:13032](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13032)

<a id="scenario-more_science_half_precision_storage"></a>
**Storing a sample in half precision**

Pack the sample 1.5 into the 16-bit IEEE 754 binary16 format and restore it to float. This value is exactly representable in both formats.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/number.lm2"

HalfPrecisionStorage:
    return: int
    run:
        uint16_t: stored := number\float\fp16_ieee_from_fp32_value(1.5)
        float: restored := number\float\fp16_ieee_to_fp32_value(stored)
        Standard\assert(stored = 0x3E00)
        Standard\assert(restored = 1.5)
        Standard\puts("binary16 = 0x3E00; restored = 1.5")
        return: 0
```

Its binary16 code is 0x3E00 and the restored sample is 1.5. The checks cover both the stored representation and exact recovery for this input.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_half_precision_storage.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_half_precision_storage.lm3&lang=en&ref=main#line-1)


<a id="method-capi_28c5f578890d1dbf"></a>
## `fp16_ieee_to_fp32_bits`

Convert a 16-bit floating-point number in IEEE half-precision format, in bit representation, to a 32-bit floating-point number in IEEE single-precision format, in bit representation.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `h` | `uint16_t` | 16-bit IEEE binary16 representation to decode into binary32. † |

**LMX result type:** `uint32_t`.

```c
static inline uint32_t fp16_ieee_to_fp32_bits ( uint16_t h )
```

**Native result:** `uint32_t`.

**Call shape [`fp16_ieee_to_fp32_bits`](../number.lm2#L13112):**

```lm2
number\float\fp16\fp16_ieee_to_fp32_bits(input_h)
```

<details>
<summary>Details from the library documentation</summary>

note: The implementation doesn't use any floating-point operations.

</details>

**Implementation in header:** [fp16.h:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=en#line-33) · [LMX adapter: number.lm2:13098](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13098)

Source: [fp16.h:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=en#line-27) · [LMX adapter: number.lm2:13098](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13098) · [fp16.h:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=en#line-33) · [LMX adapter: number.lm2:13098](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13098)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Half-precision floating-point format](https://en.wikipedia.org/wiki/Half-precision_floating-point_format) · [C source: fp16.h:33 (fp16: fp16_ieee_to_fp32_bits)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=en#line-33) · [LMX adapter: number.lm2:13098](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13098)


<a id="method-capi_489e42148ed8b5b6"></a>
## `fp16_ieee_to_fp32_value`

Convert a 16-bit floating-point number in IEEE half-precision format, in bit representation, to a 32-bit floating-point number in IEEE single-precision format.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `h` | `uint16_t` | 16-bit IEEE binary16 representation to decode into binary32. † |

**LMX result type:** `float`.

```c
static inline float fp16_ieee_to_fp32_value ( uint16_t h )
```

**Native result:** `float`.

**Call shape [`fp16_ieee_to_fp32_value`](../number.lm2#L13094):**

```lm2
number\float\fp16\fp16_ieee_to_fp32_value(input_h)
```

<a id="worked-capi_489e42148ed8b5b6"></a>
**LMX example · `fp16_ieee_to_fp32_value`**

Read a 16-bit IEEE 754 pixel value as a float.

```lm2
uint16_t: bits := 0x3800
float: intensity := number\float\fp16\fp16_ieee_to_fp32_value(bits)
```

The pattern 0x3800 represents 0.5, half of full intensity.

<details>
<summary>Details from the library documentation</summary>

note: The implementation relies on IEEE-like (no assumption about rounding mode and no operations on denormals)
floating-point operations and bitcasts between integer and floating-point variables.

</details>

**Implementation in header:** [fp16.h:115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=en#line-115) · [LMX adapter: number.lm2:13080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13080)

Source: [fp16.h:108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=en#line-108) · [LMX adapter: number.lm2:13080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13080) · [fp16.h:115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=en#line-115) · [LMX adapter: number.lm2:13080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13080)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Half-precision floating-point format](https://en.wikipedia.org/wiki/Half-precision_floating-point_format) · [C source: fp16.h:115 (fp16: fp16_ieee_to_fp32_value)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffp16%2Finclude%2Ffp16%2Ffp16.h&lang=en#line-115) · [LMX adapter: number.lm2:13080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13080)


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

**Call shape [`lmx_fp16_alt_from_float`](../number.lm2#L13055):**

```lm2
number\float\fp16\lmx_fp16_alt_from_float(input_value)
```

**C implementation:** [lmx_fp16.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnumeric_extra%2Fsrc%2Flmx_fp16.c&lang=en#line-6)

Source: [lmx_fp16.h:8](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnumeric_extra%2Finclude%2Flmx_fp16.h&lang=en#line-8) · [LMX adapter: number.lm2:13050](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13050)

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

**Call shape [`lmx_fp16_alt_to_float`](../number.lm2#L13070):**

```lm2
number\float\fp16\lmx_fp16_alt_to_float(input_encoded)
```

**C implementation:** [lmx_fp16.c:5](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnumeric_extra%2Fsrc%2Flmx_fp16.c&lang=en#line-5)

Source: [lmx_fp16.h:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnumeric_extra%2Finclude%2Flmx_fp16.h&lang=en#line-7) · [LMX adapter: number.lm2:13065](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13065)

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

**Call shape [`lmx_fp16_ieee_from_float`](../number.lm2#L13060):**

```lm2
number\float\fp16\lmx_fp16_ieee_from_float(input_value)
```

**C implementation:** [lmx_fp16.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnumeric_extra%2Fsrc%2Flmx_fp16.c&lang=en#line-4)

Source: [lmx_fp16.h:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnumeric_extra%2Finclude%2Flmx_fp16.h&lang=en#line-6) · [LMX adapter: number.lm2:13050](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13050)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Half-precision floating-point format](https://en.wikipedia.org/wiki/Half-precision_floating-point_format) · [Repository: fp16](https://github.com/Maratyszcza/FP16)


<a id="method-capi_e39a35e284e54833"></a>
## `lmx_fp16_ieee_to_float`

Explicit scalar C entries for header-only FP16; no native half ABI needed.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `encoded` | `uint16_t` | 16-bit IEEE binary16 representation to decode into binary32. † |

**LMX result type:** `float`.

```c
float lmx_fp16_ieee_to_float ( uint16_t encoded )
```

**Native result:** `float`.

**Call shape [`lmx_fp16_ieee_to_float`](../number.lm2#L13076):**

```lm2
number\float\fp16\lmx_fp16_ieee_to_float(input_encoded)
```

**C implementation:** [lmx_fp16.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnumeric_extra%2Fsrc%2Flmx_fp16.c&lang=en#line-3)

Source: [lmx_fp16.h:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnumeric_extra%2Finclude%2Flmx_fp16.h&lang=en#line-4) · [LMX adapter: number.lm2:13065](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13065) · [lmx_fp16.h:5](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fnumeric_extra%2Finclude%2Flmx_fp16.h&lang=en#line-5) · [LMX adapter: number.lm2:13065](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13065)

**Further reading:** [DevDocs: Numeric conversions (related C reference)](https://devdocs.io/c/language/conversion) · [Wikipedia: Half-precision floating-point format](https://en.wikipedia.org/wiki/Half-precision_floating-point_format) · [Repository: fp16](https://github.com/Maratyszcza/FP16)
