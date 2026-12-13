# numeric_extra:imath — method reference

Pinned source version: `snapshot b7271d046214`. License: MIT.

<a id="example"></a>
## LMX example · `mp_int_compare_zero`

Initialize an arbitrary-precision `mp_int` to 42 and compare it with zero.

```lm2
PositiveInteger:
    number\bigint\imath\mp_int: integerValue
    return: int
    run:
        int: sign := number\bigint\imath\mp_int_compare_zero(integerValue)
        return: sign > 0
```

Result 1 indicates a positive number. No conversion to a machine integer is needed.

[`mp_int_compare_zero`](#method-capi_c005a5e48cc4df6e)

## Practical examples

- [Adding exact fractions](#scenario-more_science_exact_fraction_sum)

## Function examples

[`mp_int_binary_len`](#worked-capi_4d775b35e5bd191f) · [`mp_int_count_bits`](#worked-capi_4035b2b0b90684c3) · [`mp_int_default_precision`](#worked-capi_c4a5d88c5d657b33) · [`mp_int_divisible_value`](#worked-capi_931e35ff38e82c55)

[`mp_int_is_odd`](#worked-capi_dfac7ebaa3ab30bf) · [`mp_int_sqrt`](#worked-capi_329d8178587c8d73) · [`mp_rat_init_size`](#worked-capi_99022c396b0b89b3) · [`mp_rat_numer_ref`](#worked-capi_34578fcb3935d52c)

[`mp_rat_reduce`](#worked-capi_6729cd18774009a5) · [`mp_rat_zero`](#worked-capi_6b770423b24a6e73)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_ceb94e7caef29233"></a>
## `MP_ALLOC`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `Z` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |

**LMX result type:** `mp_size`.

```c
static inline mp_size MP_ALLOC ( mp_int Z )
```

**Native result:** `mp_size`.

**Call shape [`MP_ALLOC`](../number.lm2#L830):**

```lm2
number\bigint\imath\MP_ALLOC(input_Z)
```

**Implementation in header:** [imath.h:67](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-67) · [LMX adapter: number.lm2:824](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-824)

Source: [imath.h:67](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-67) · [LMX adapter: number.lm2:824](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-824) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-45) · [LMX adapter: number.lm2:824](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-824)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:67 (imath: MP_ALLOC)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-67) · [LMX adapter: number.lm2:824](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-824)


<a id="method-capi_6c029f92d5d97c0f"></a>
## `MP_DENOM_P`

Return a pointer to the denominator.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `Q` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |

**LMX result type:** `mp_int`.

```c
static inline mp_int MP_DENOM_P ( mp_rat Q )
```

**Native result:** `mp_int`.

**Call shape [`MP_DENOM_P`](../number.lm2#L1275):**

```lm2
number\bigint\imath\MP_DENOM_P(input_Q)
```

**Implementation in header:** [imrat.h:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-47) · [LMX adapter: number.lm2:1269](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1269)

Source: [imrat.h:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-46) · [LMX adapter: number.lm2:1269](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1269) · [imrat.h:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-47) · [LMX adapter: number.lm2:1269](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1269) · [imrat.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-39) · [LMX adapter: number.lm2:1269](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1269)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imrat.h:47 (imath: MP_DENOM_P)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-47) · [LMX adapter: number.lm2:1269](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1269)


<a id="method-capi_cf43fab1583f7689"></a>
## `MP_DIGITS`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `Z` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |

**LMX result type:** `@mp_digit`.

```c
static inline mp_digit * MP_DIGITS ( mp_int Z )
```

**Native result:** `mp_digit *`.

**Call shape [`MP_DIGITS`](../number.lm2#L846):**

```lm2
number\bigint\imath\MP_DIGITS(input_Z)
```

**Implementation in header:** [imath.h:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-66) · [LMX adapter: number.lm2:840](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-840)

Source: [imath.h:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-66) · [LMX adapter: number.lm2:840](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-840) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-45) · [LMX adapter: number.lm2:840](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-840)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:66 (imath: MP_DIGITS)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-66) · [LMX adapter: number.lm2:840](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-840)


<a id="method-capi_2066ad8a01c5a038"></a>
## `MP_NUMER_P`

Return a pointer to the numerator.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `Q` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |

**LMX result type:** `mp_int`.

```c
static inline mp_int MP_NUMER_P ( mp_rat Q )
```

**Native result:** `mp_int`.

**Call shape [`MP_NUMER_P`](../number.lm2#L1281):**

```lm2
number\bigint\imath\MP_NUMER_P(input_Q)
```

**Implementation in header:** [imrat.h:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-44) · [LMX adapter: number.lm2:1269](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1269)

Source: [imrat.h:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-43) · [LMX adapter: number.lm2:1269](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1269) · [imrat.h:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-44) · [LMX adapter: number.lm2:1269](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1269) · [imrat.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-39) · [LMX adapter: number.lm2:1269](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1269)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imrat.h:44 (imath: MP_NUMER_P)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-44) · [LMX adapter: number.lm2:1269](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1269)


<a id="method-capi_0241d12befccdc4d"></a>
## `MP_SIGN`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `Z` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |

**LMX result type:** `mp_sign`.

```c
static inline mp_sign MP_SIGN ( mp_int Z )
```

**Native result:** `mp_sign`.

**Call shape [`MP_SIGN`](../number.lm2#L820):**

```lm2
number\bigint\imath\MP_SIGN(input_Z)
```

**Implementation in header:** [imath.h:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-69) · [LMX adapter: number.lm2:814](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-814)

Source: [imath.h:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-69) · [LMX adapter: number.lm2:814](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-814) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-45) · [LMX adapter: number.lm2:814](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-814)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:69 (imath: MP_SIGN)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-69) · [LMX adapter: number.lm2:814](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-814)


<a id="method-capi_8259ec6d432ff155"></a>
## `MP_USED`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `Z` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |

**LMX result type:** `mp_size`.

```c
static inline mp_size MP_USED ( mp_int Z )
```

**Native result:** `mp_size`.

**Call shape [`MP_USED`](../number.lm2#L836):**

```lm2
number\bigint\imath\MP_USED(input_Z)
```

**Implementation in header:** [imath.h:68](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-68) · [LMX adapter: number.lm2:824](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-824)

Source: [imath.h:68](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-68) · [LMX adapter: number.lm2:824](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-824) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-45) · [LMX adapter: number.lm2:824](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-824)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:68 (imath: MP_USED)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-68) · [LMX adapter: number.lm2:824](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-824)


<a id="method-capi_61613ec43d1f13c1"></a>
## `mp_error_string`

Returns a pointer to a brief, human-readable, zero-terminated string describing `res`. The returned string is statically allocated and must not be freed by the caller.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `res` | `mp_result` | Imath result/status code to describe. † |

**LMX result type:** `const: @char`.

```c
const char * mp_error_string ( mp_result res )
```

**Native result:** `const char *`.

**Call shape [`mp_error_string`](../number.lm2#L1492):**

```lm2
number\bigint\imath\mp_error_string(input_res)
```

**C implementation:** [imath.c:1630](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-1630)

Source: [imath.h:414](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-414) · [LMX adapter: number.lm2:1485](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1485) · [imath.h:417](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-417) · [LMX adapter: number.lm2:1485](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1485)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:417 (imath: mp_error_string)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-417) · [LMX adapter: number.lm2:1485](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1485)


<a id="method-capi_31a805f6f25f2a2e"></a>
## `mp_int_abs`

Sets `c` to the absolute value of `a`.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `c` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_int_abs ( mp_int a , mp_int c )
```

**Native result:** `mp_result`.

**Call shape [`mp_int_abs`](../number.lm2#L1046):**

```lm2
number\bigint\imath\mp_int_abs(input_a input_c)
```

**C implementation:** [imath.c:476](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-476)

Source: [imath.h:159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-159) · [LMX adapter: number.lm2:1036](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1036) · [imath.h:160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-160) · [LMX adapter: number.lm2:1036](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1036) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-45) · [LMX adapter: number.lm2:1036](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1036)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:160 (imath: mp_int_abs)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-160) · [LMX adapter: number.lm2:1036](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1036)


<a id="method-capi_8c73713c543b2e41"></a>
## `mp_int_add`

Sets `c` to the sum of `a` and `b`.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `b` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `c` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_int_add ( mp_int a , mp_int b , mp_int c )
```

**Native result:** `mp_result`.

**Call shape [`mp_int_add`](../number.lm2#L911):**

```lm2
number\bigint\imath\mp_int_add(input_a input_b input_c)
```

**C implementation:** [imath.c:497](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-497)

Source: [imath.h:165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-165) · [LMX adapter: number.lm2:898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-898) · [imath.h:166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-166) · [LMX adapter: number.lm2:898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-898) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-45) · [LMX adapter: number.lm2:898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-898)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:166 (imath: mp_int_add)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-166) · [LMX adapter: number.lm2:898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-898)


<a id="method-capi_6c32e66a4cd2e18c"></a>
## `mp_int_add_value`

Sets `c` to the sum of `a` and `value`.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `value` | `mp_small` | Native integer addend. † |
| `c` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_int_add_value ( mp_int a , mp_small value , mp_int c )
```

**Native result:** `mp_result`.

**Call shape [`mp_int_add_value`](../number.lm2#L178):**

```lm2
number\bigint\imath\mp_int_add_value(input_a input_value input_c)
```

**C implementation:** [imath.c:554](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-554)

Source: [imath.h:168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-168) · [LMX adapter: number.lm2:166](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-166) · [imath.h:169](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-169) · [LMX adapter: number.lm2:166](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-166) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-45) · [LMX adapter: number.lm2:166](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-166)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:169 (imath: mp_int_add_value)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-169) · [LMX adapter: number.lm2:166](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-166)


<a id="method-capi_5d2ffadd6783e2b3"></a>
## `mp_int_alloc`

Allocates a fresh zero-valued `mpz_t` on the heap, returning NULL in case of error. The only possible error is out-of-memory.

### Arguments

No arguments.

**LMX result type:** `mp_int`.

```c
mp_int mp_int_alloc ( void )
```

**Native result:** `mp_int`.

**Call shape [`mp_int_alloc`](../number.lm2#L1572):**

```lm2
number\bigint\imath\mp_int_alloc()
```

**C implementation:** [imath.c:338](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-338)

Source: [imath.h:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-117) · [LMX adapter: number.lm2:1565](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1565) · [imath.h:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-119) · [LMX adapter: number.lm2:1565](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1565)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:119 (imath: mp_int_alloc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-119) · [LMX adapter: number.lm2:1565](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1565)


<a id="method-capi_4d775b35e5bd191f"></a>
## `mp_int_binary_len`

Returns the number of bytes to represent `z` in 2's complement binary.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `z` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |

**LMX result type:** `mp_size`.

```c
mp_size mp_int_binary_len ( mp_int z )
```

**Native result:** `mp_size`.

**Call shape [`mp_int_binary_len`](../number.lm2#L1197):**

```lm2
number\bigint\imath\mp_int_binary_len(input_z)
```

<a id="worked-capi_4d775b35e5bd191f"></a>
**LMX example · `mp_int_binary_len`**

Collect the inputs of `mp_int_binary_len` in one method description.

```lm2
ReadMpIntBinaryLen:
    number\bigint\imath\mp_int: z
    return: number\bigint\imath\mp_size
    run:
        return: number\bigint\imath\mp_int_binary_len(z)
```

Calling `run` yields a `mp_size` value that another method of the same input type can receive.

**C implementation:** [imath.c:1584](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-1584)

Source: [imath.h:391](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-391) · [LMX adapter: number.lm2:1190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1190) · [imath.h:392](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-392) · [LMX adapter: number.lm2:1190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1190) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-45) · [LMX adapter: number.lm2:1190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1190)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:392 (imath: mp_int_binary_len)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-392) · [LMX adapter: number.lm2:1190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1190)


<a id="method-capi_f6555e5f00705415"></a>
## `mp_int_clear`

Releases the storage used by `z`.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `z` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |

```c
void mp_int_clear ( mp_int z )
```

**Native result:** `void`.

**Call shape [`mp_int_clear`](../number.lm2#L1239):**

```lm2
number\bigint\imath\mp_int_clear(input_z)
```

**C implementation:** [imath.c:419](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-419)

Source: [imath.h:142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-142) · [LMX adapter: number.lm2:1233](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1233) · [imath.h:143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-143) · [LMX adapter: number.lm2:1233](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1233) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-45) · [LMX adapter: number.lm2:1233](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1233)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:143 (imath: mp_int_clear)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-143) · [LMX adapter: number.lm2:1233](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1233)


<a id="method-capi_28ef9e3874b200d0"></a>
## `mp_int_compare`

Returns the comparator of `a` and `b`.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `b` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |

**LMX result type:** `int`.

```c
int mp_int_compare ( mp_int a , mp_int b )
```

**Native result:** `int`.

**Call shape [`mp_int_compare`](../number.lm2#L884):**

```lm2
number\bigint\imath\mp_int_compare(input_a input_b)
```

**C implementation:** [imath.c:939](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-939)

Source: [imath.h:232](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-232) · [LMX adapter: number.lm2:874](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-874) · [imath.h:233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-233) · [LMX adapter: number.lm2:874](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-874) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-45) · [LMX adapter: number.lm2:874](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-874)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:233 (imath: mp_int_compare)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-233) · [LMX adapter: number.lm2:874](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-874)


<a id="method-capi_58741ae668a8c73a"></a>
## `mp_int_compare_unsigned`

Returns the comparator of the magnitudes of `a` and `b`, disregarding their signs. Neither `a` nor `b` is modified by the comparison.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `b` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |

**LMX result type:** `int`.

```c
int mp_int_compare_unsigned ( mp_int a , mp_int b )
```

**Native result:** `int`.

**Call shape [`mp_int_compare_unsigned`](../number.lm2#L894):**

```lm2
number\bigint\imath\mp_int_compare_unsigned(input_a input_b)
```

**C implementation:** [imath.c:960](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-960)

Source: [imath.h:235](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-235) · [LMX adapter: number.lm2:874](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-874) · [imath.h:237](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-237) · [LMX adapter: number.lm2:874](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-874) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-45) · [LMX adapter: number.lm2:874](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-874)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:237 (imath: mp_int_compare_unsigned)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-237) · [LMX adapter: number.lm2:874](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-874)


<a id="method-capi_ed591dcb02fc1dd1"></a>
## `mp_int_compare_uvalue`

Returns the comparator of `z` and the unsigned value `uv`.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `z` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `uv` | `mp_usmall` | Native integer compared against the multiprecision value. † |

**LMX result type:** `int`.

```c
int mp_int_compare_uvalue ( mp_int z , mp_usmall uv )
```

**Native result:** `int`.

**Call shape [`mp_int_compare_uvalue`](../number.lm2#L317):**

```lm2
number\bigint\imath\mp_int_compare_uvalue(input_z input_uv)
```

**C implementation:** [imath.c:991](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-991)

Source: [imath.h:245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-245) · [LMX adapter: number.lm2:308](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-308) · [imath.h:246](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-246) · [LMX adapter: number.lm2:308](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-308) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-45) · [LMX adapter: number.lm2:308](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-308)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:246 (imath: mp_int_compare_uvalue)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-246) · [LMX adapter: number.lm2:308](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-308)


<a id="method-capi_49f432690079a7f5"></a>
## `mp_int_compare_value`

Returns the comparator of `z` and the signed value `v`.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `z` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `v` | `mp_small` | Native integer compared against the multiprecision value. † |

**LMX result type:** `int`.

```c
int mp_int_compare_value ( mp_int z , mp_small v )
```

**Native result:** `int`.

**Call shape [`mp_int_compare_value`](../number.lm2#L145):**

```lm2
number\bigint\imath\mp_int_compare_value(input_z input_v)
```

**C implementation:** [imath.c:978](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-978)

Source: [imath.h:242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-242) · [LMX adapter: number.lm2:136](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-136) · [imath.h:243](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-243) · [LMX adapter: number.lm2:136](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-136) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-45) · [LMX adapter: number.lm2:136](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-136)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:243 (imath: mp_int_compare_value)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-243) · [LMX adapter: number.lm2:136](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-136)


<a id="method-capi_c005a5e48cc4df6e"></a>
## `mp_int_compare_zero`

Returns the comparator of `z` and zero.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `z` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |

**LMX result type:** `int`.

```c
int mp_int_compare_zero ( mp_int z )
```

**Native result:** `int`.

**Call shape [`mp_int_compare_zero`](../number.lm2#L1168):**

```lm2
number\bigint\imath\mp_int_compare_zero(input_z)
```

**C implementation:** [imath.c:966](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-966)

Source: [imath.h:239](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-239) · [LMX adapter: number.lm2:1161](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1161) · [imath.h:240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-240) · [LMX adapter: number.lm2:1161](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1161) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-45) · [LMX adapter: number.lm2:1161](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1161)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:240 (imath: mp_int_compare_zero)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-240) · [LMX adapter: number.lm2:1161](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1161)


<a id="method-capi_d243b2a5a275e3e0"></a>
## `mp_int_copy`

Replaces the value of `c` with a copy of the value of `a`. No new memory is allocated unless `a` has more significant digits than `c` has allocated.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `c` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_int_copy ( mp_int a , mp_int c )
```

**Native result:** `mp_result`.

**Call shape [`mp_int_copy`](../number.lm2#L1056):**

```lm2
number\bigint\imath\mp_int_copy(input_a input_c)
```

**C implementation:** [imath.c:436](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-436)

Source: [imath.h:149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-149) · [LMX adapter: number.lm2:1036](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1036) · [imath.h:151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-151) · [LMX adapter: number.lm2:1036](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1036) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-45) · [LMX adapter: number.lm2:1036](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1036)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:151 (imath: mp_int_copy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-151) · [LMX adapter: number.lm2:1036](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1036)


<a id="method-capi_4035b2b0b90684c3"></a>
## `mp_int_count_bits`

Returns the number of significant bits in `z`.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `z` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |

**LMX result type:** `mp_size`.

```c
mp_size mp_int_count_bits ( mp_int z )
```

**Native result:** `mp_size`.

**Call shape [`mp_int_count_bits`](../number.lm2#L1204):**

```lm2
number\bigint\imath\mp_int_count_bits(input_z)
```

<a id="worked-capi_4035b2b0b90684c3"></a>
**LMX example · `mp_int_count_bits`**

Collect the inputs of `mp_int_count_bits` in one method description.

```lm2
ReadMpIntCountBits:
    number\bigint\imath\mp_int: z
    return: number\bigint\imath\mp_size
    run:
        return: number\bigint\imath\mp_int_count_bits(z)
```

Calling `run` yields a `mp_size` value that another method of the same input type can receive.

**C implementation:** [imath.c:1524](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-1524)

Source: [imath.h:368](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-368) · [LMX adapter: number.lm2:1190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1190) · [imath.h:369](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-369) · [LMX adapter: number.lm2:1190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1190) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-45) · [LMX adapter: number.lm2:1190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1190)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:369 (imath: mp_int_count_bits)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-369) · [LMX adapter: number.lm2:1190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1190)


<a id="method-capi_c4a5d88c5d657b33"></a>
## `mp_int_default_precision`

Sets the default number of digits allocated to an `mp_int` constructed by `mp_int_init_size()` with `prec == 0`. Allocations are rounded up to multiples of this value. `MP_DEFAULT_PREC` is the default value. Requires `ndigits > 0`.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ndigits` | `mp_size` | Default allocation precision measured in internal digits. † |

```c
void mp_int_default_precision ( mp_size ndigits )
```

**Native result:** `void`.

**Call shape [`mp_int_default_precision`](../number.lm2#L1534):**

```lm2
number\bigint\imath\mp_int_default_precision(input_ndigits)
```

<a id="worked-capi_c4a5d88c5d657b33"></a>
**LMX example · `mp_int_default_precision`**

Count calls to `mp_int_default_precision` while processing the next item.

```lm2
if: hasItem
    number\bigint\imath\mp_int_default_precision(ndigits)
    calls += 1
```

Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

**C implementation:** [imath.c:158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-158)

Source: [imath.h:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-90) · [LMX adapter: number.lm2:1527](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1527) · [imath.h:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-94) · [LMX adapter: number.lm2:1527](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1527)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:94 (imath: mp_int_default_precision)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-94) · [LMX adapter: number.lm2:1527](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1527)


<a id="method-capi_31417285b56fcab7"></a>
## `mp_int_div`

Sets `q` and `r` to the quotient and remainder of `a / b`, so that the equation `a == b*q + r` is satisfied and `0 <= |r| < |b|`. Division by powers of 2 is detected and handled efficiently.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `b` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `q` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `r` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_int_div ( mp_int a , mp_int b , mp_int q , mp_int r )
```

**Native result:** `mp_result`.

**Call shape [`mp_int_div`](../number.lm2#L1032):**

```lm2
number\bigint\imath\mp_int_div(input_a input_b input_q input_r)
```

<details>
<summary>Details from the library documentation</summary>

Either of `q` or `r` may be NULL, but not both, and `q` and `r` may not
point to the same value.

</details>

**C implementation:** [imath.c:734](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-734)

Source: [imath.h:189](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-189) · [LMX adapter: number.lm2:1015](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1015) · [imath.h:195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-195) · [LMX adapter: number.lm2:1015](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1015) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-45) · [LMX adapter: number.lm2:1015](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1015)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:195 (imath: mp_int_div)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-195) · [LMX adapter: number.lm2:1015](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1015)


<a id="method-capi_3f3907bcb31b2ee0"></a>
## `mp_int_div_pow2`

Sets `q` and `r` to the quotient and remainder of `a / 2^p2`. This is a special case for division by powers of two that is more efficient than using ordinary division. Note that `mp_int_div()` will automatically handle this case, this function is for cases where you have only the exponent.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `p2` | `mp_small` | Binary exponent of the power-of-two multiplier or divisor. † |
| `q` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `r` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_int_div_pow2 ( mp_int a , mp_small p2 , mp_int q , mp_int r )
```

**Native result:** `mp_result`.

**Call shape [`mp_int_div_pow2`](../number.lm2#L247):**

```lm2
number\bigint\imath\mp_int_div_pow2(input_a input_p2 input_q input_r)
```

**C implementation:** [imath.c:850](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-850)

Source: [imath.h:202](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-202) · [LMX adapter: number.lm2:230](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-230) · [imath.h:206](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-206) · [LMX adapter: number.lm2:230](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-230) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-45) · [LMX adapter: number.lm2:230](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-230)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Exponentiation](https://en.wikipedia.org/wiki/Exponentiation) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:206 (imath: mp_int_div_pow2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-206) · [LMX adapter: number.lm2:230](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-230)


<a id="method-capi_226aaceb3fbbdfe0"></a>
## `mp_int_div_value`

Sets `q` and `*r` to the quotient and remainder of `a / value`. Division by powers of 2 is detected and handled efficiently. The remainder is pinned to `0 <= *r < b`. Either of `q` or `r` may be NULL.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `value` | `mp_small` | Native integer divisor or modulus. † |
| `q` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `r` | `@mp_small` | Destination for the native integer remainder. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_int_div_value ( mp_int a , mp_small value , mp_int q , mp_small * r )
```

**Native result:** `mp_result`.

**Call shape [`mp_int_div_value`](../number.lm2#L287):**

```lm2
number\bigint\imath\mp_int_div_value(input_a input_value input_q input_r)
```

**C implementation:** [imath.c:836](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-836)

Source: [imath.h:197](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-197) · [LMX adapter: number.lm2:272](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-272) · [imath.h:200](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-200) · [LMX adapter: number.lm2:272](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-272) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-45) · [LMX adapter: number.lm2:272](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-272)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:200 (imath: mp_int_div_value)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-200) · [LMX adapter: number.lm2:272](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-272)


<a id="method-capi_931e35ff38e82c55"></a>
## `mp_int_divisible_value`

Reports whether `a` is divisible by `v`.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `v` | `mp_small` | Native integer divisor used for the divisibility test. † |

**LMX result type:** `native_bool`.

```c
bool mp_int_divisible_value ( mp_int a , mp_small v )
```

**Native result:** `bool`.

**Call shape [`mp_int_divisible_value`](../number.lm2#L111):**

```lm2
number\bigint\imath\mp_int_divisible_value(input_a input_v)
```

<a id="worked-capi_931e35ff38e82c55"></a>
**LMX example · `mp_int_divisible_value`**

Record the answer from `mp_int_divisible_value` and count true results.

```lm2
int: matches := 0
native_bool: flag := number\bigint\imath\mp_int_divisible_value(a v)
if: flag
    matches += 1
```

After this call the count is 1 for true and 0 for false.

**C implementation:** [imath.c:1291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-1291)

Source: [imath.h:248](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-248) · [LMX adapter: number.lm2:102](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-102) · [imath.h:249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-249) · [LMX adapter: number.lm2:102](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-102) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-45) · [LMX adapter: number.lm2:102](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-102)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:249 (imath: mp_int_divisible_value)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-249) · [LMX adapter: number.lm2:102](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-102)


<a id="method-capi_0cd46d6c9fb571c6"></a>
## `mp_int_egcd`

Sets `c` to the greatest common divisor of `a` and `b`, and sets `x` and `y` to values satisfying Bezout's identity `gcd(a, b) = ax + by`.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `b` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `c` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `x` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `y` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_int_egcd ( mp_int a , mp_int b , mp_int c , mp_int x , mp_int y )
```

**Native result:** `mp_result`.

**Call shape [`mp_int_egcd`](../number.lm2#L990):**

```lm2
number\bigint\imath\mp_int_egcd(input_a input_b input_c input_x input_y)
```

<details>
<summary>Details from the library documentation</summary>

It returns `MP_UNDEF` if the GCD is undefined, such as for example if `a`
and `b` are both zero.

This is the binary GCD algorithm again, but this time we keep track of the
elementary matrix operations as we go, so we can get values x and y
satisfying c = ax + by.

</details>

**C implementation:** [imath.c:1175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-1175)

Source: [imath.c:1171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-1171) · [imath.h:291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-291) · [LMX adapter: number.lm2:970](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-970) · [imath.h:296](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-296) · [LMX adapter: number.lm2:970](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-970) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-45) · [LMX adapter: number.lm2:970](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-970)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Greatest common divisor](https://en.wikipedia.org/wiki/Greatest_common_divisor) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:296 (imath: mp_int_egcd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-296) · [LMX adapter: number.lm2:970](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-970)


<a id="method-capi_f662a9524940e68c"></a>
## `mp_int_expt`

Sets `c` to the value of `a` raised to the `b` power. It returns `MP_RANGE` if `b < 0`.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `b` | `mp_small` | Integer exponent applied to the integer or rational base. † |
| `c` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_int_expt ( mp_int a , mp_small b , mp_int c )
```

**Native result:** `mp_result`.

**Call shape [`mp_int_expt`](../number.lm2#L214):**

```lm2
number\bigint\imath\mp_int_expt(input_a input_b input_c)
```

**C implementation:** [imath.c:865](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-865)

Source: [imath.h:213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-213) · [LMX adapter: number.lm2:202](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-202) · [imath.h:215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-215) · [LMX adapter: number.lm2:202](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-202) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-45) · [LMX adapter: number.lm2:202](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-202)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:215 (imath: mp_int_expt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-215) · [LMX adapter: number.lm2:202](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-202)


<a id="method-capi_c1beb035c3b8a404"></a>
## `mp_int_expt_full`

Sets `c` to the value of `a` raised to the `b` power. It returns `MP_RANGE`) if `b < 0`.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `b` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `c` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_int_expt_full ( mp_int a , mp_int b , mp_int c )
```

**Native result:** `mp_result`.

**Call shape [`mp_int_expt_full`](../number.lm2#L922):**

```lm2
number\bigint\imath\mp_int_expt_full(input_a input_b input_c)
```

**C implementation:** [imath.c:913](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-913)

Source: [imath.h:221](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-221) · [LMX adapter: number.lm2:898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-898) · [imath.h:223](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-223) · [LMX adapter: number.lm2:898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-898) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-45) · [LMX adapter: number.lm2:898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-898)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:223 (imath: mp_int_expt_full)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-223) · [LMX adapter: number.lm2:898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-898)


<a id="method-capi_3797a1aa9e1d36b9"></a>
## `mp_int_expt_value`

Sets `c` to the value of `a` raised to the `b` power. It returns `MP_RANGE` if `b < 0`.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `mp_small` | Native integer base raised to b. † |
| `b` | `mp_small` | Integer exponent applied to the integer or rational base. † |
| `c` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_int_expt_value ( mp_small a , mp_small b , mp_int c )
```

**Native result:** `mp_result`.

**Call shape [`mp_int_expt_value`](../number.lm2#L789):**

```lm2
number\bigint\imath\mp_int_expt_value(input_a input_b input_c)
```

**C implementation:** [imath.c:889](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-889)

Source: [imath.h:217](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-217) · [LMX adapter: number.lm2:778](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-778) · [imath.h:219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-219) · [LMX adapter: number.lm2:778](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-778) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-45) · [LMX adapter: number.lm2:778](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-778)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:219 (imath: mp_int_expt_value)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-219) · [LMX adapter: number.lm2:778](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-778)


<a id="method-capi_e364ac30c62b8c42"></a>
## `mp_int_exptmod`

Sets `c` to the value of `a` raised to the `b` power, reduced modulo `m`. It returns `MP_RANGE` if `b < 0` or `MP_UNDEF` if `m == 0`.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `b` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `m` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `c` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_int_exptmod ( mp_int a , mp_int b , mp_int m , mp_int c )
```

**Native result:** `mp_result`.

**Call shape [`mp_int_exptmod`](../number.lm2#L1011):**

```lm2
number\bigint\imath\mp_int_exptmod(input_a input_b input_m input_c)
```

**C implementation:** [imath.c:1001](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-1001)

Source: [imath.h:255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-255) · [LMX adapter: number.lm2:994](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-994) · [imath.h:257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-257) · [LMX adapter: number.lm2:994](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-994) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-45) · [LMX adapter: number.lm2:994](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-994)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Modular arithmetic](https://en.wikipedia.org/wiki/Modular_arithmetic) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:257 (imath: mp_int_exptmod)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-257) · [LMX adapter: number.lm2:994](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-994)


<a id="method-capi_b2ba632e27016e7a"></a>
## `mp_int_exptmod_bvalue`

Sets `c` to the value of `value` raised to the `b` power, modulo `m`. It returns `MP_RANGE` if `b < 0` or `MP_UNDEF` if `m == 0`.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `mp_small` | Native integer base of the modular exponentiation. † |
| `b` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `m` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `c` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_int_exptmod_bvalue ( mp_small value , mp_int b , mp_int m , mp_int c )
```

**Native result:** `mp_result`.

**Call shape [`mp_int_exptmod_bvalue`](../number.lm2#L773):**

```lm2
number\bigint\imath\mp_int_exptmod_bvalue(input_value input_b input_m input_c)
```

**C implementation:** [imath.c:1039](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-1039)

Source: [imath.h:263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-263) · [LMX adapter: number.lm2:757](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-757) · [imath.h:265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-265) · [LMX adapter: number.lm2:757](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-757) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-45) · [LMX adapter: number.lm2:757](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-757)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Modular arithmetic](https://en.wikipedia.org/wiki/Modular_arithmetic) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:265 (imath: mp_int_exptmod_bvalue)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-265) · [LMX adapter: number.lm2:757](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-757)


<a id="method-capi_1310bc4b8815a33e"></a>
## `mp_int_exptmod_evalue`

Sets `c` to the value of `a` raised to the `value` power, modulo `m`. It returns `MP_RANGE` if `value < 0` or `MP_UNDEF` if `m == 0`.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `value` | `mp_small` | Native integer exponent of the modular exponentiation. † |
| `m` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `c` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_int_exptmod_evalue ( mp_int a , mp_small value , mp_int m , mp_int c )
```

**Native result:** `mp_result`.

**Call shape [`mp_int_exptmod_evalue`](../number.lm2#L267):**

```lm2
number\bigint\imath\mp_int_exptmod_evalue(input_a input_value input_m input_c)
```

**C implementation:** [imath.c:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-1030)

Source: [imath.h:259](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-259) · [LMX adapter: number.lm2:251](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-251) · [imath.h:261](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-261) · [LMX adapter: number.lm2:251](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-251) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-45) · [LMX adapter: number.lm2:251](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-251)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Modular arithmetic](https://en.wikipedia.org/wiki/Modular_arithmetic) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:261 (imath: mp_int_exptmod_evalue)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-261) · [LMX adapter: number.lm2:251](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-251)


<a id="method-capi_fea09f096e2b1d49"></a>
## `mp_int_exptmod_known`

Sets `c` to the value of `a` raised to the `b` power, reduced modulo `m`, given a precomputed reduction constant `mu` defined for Barrett's modular reduction algorithm.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `b` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `m` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `mu` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `c` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_int_exptmod_known ( mp_int a , mp_int b , mp_int m , mp_int mu , mp_int c )
```

**Native result:** `mp_result`.

**Call shape [`mp_int_exptmod_known`](../number.lm2#L870):**

```lm2
number\bigint\imath\mp_int_exptmod_known(input_a input_b input_m input_mu input_c)
```

<details>
<summary>Details from the library documentation</summary>

It returns `MP_RANGE` if `b < 0` or `MP_UNDEF` if `m == 0`.

</details>

**C implementation:** [imath.c:1048](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-1048)

Source: [imath.h:267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-267) · [LMX adapter: number.lm2:850](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-850) · [imath.h:272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-272) · [LMX adapter: number.lm2:850](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-850) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-45) · [LMX adapter: number.lm2:850](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-850)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Modular arithmetic](https://en.wikipedia.org/wiki/Modular_arithmetic) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:272 (imath: mp_int_exptmod_known)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-272) · [LMX adapter: number.lm2:850](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-850)


<a id="method-capi_1c6d156e5ad62687"></a>
## `mp_int_free`

Releases the storage used by `z` and also `z` itself. This should only be used for `z` allocated by `mp_int_alloc()`.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `z` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |

```c
void mp_int_free ( mp_int z )
```

**Native result:** `void`.

**Call shape [`mp_int_free`](../number.lm2#L1247):**

```lm2
number\bigint\imath\mp_int_free(input_z)
```

**C implementation:** [imath.c:429](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-429)

Source: [imath.h:145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-145) · [LMX adapter: number.lm2:1233](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1233) · [imath.h:147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-147) · [LMX adapter: number.lm2:1233](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1233) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-45) · [LMX adapter: number.lm2:1233](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1233)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:147 (imath: mp_int_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-147) · [LMX adapter: number.lm2:1233](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1233)


<a id="method-capi_f23ac49ce2bca728"></a>
## `mp_int_gcd`

Sets `c` to the greatest common divisor of `a` and `b`.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `b` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `c` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_int_gcd ( mp_int a , mp_int b , mp_int c )
```

**Native result:** `mp_result`.

**Call shape [`mp_int_gcd`](../number.lm2#L933):**

```lm2
number\bigint\imath\mp_int_gcd(input_a input_b input_c)
```

<details>
<summary>Details from the library documentation</summary>

It returns `MP_UNDEF` if the GCD is undefined, such as for example if `a`
and `b` are both zero.

Binary GCD algorithm due to Josef Stein, 1961

</details>

**C implementation:** [imath.c:1114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-1114)

Source: [imath.c:1113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-1113) · [imath.h:285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-285) · [LMX adapter: number.lm2:898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-898) · [imath.h:289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-289) · [LMX adapter: number.lm2:898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-898) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-45) · [LMX adapter: number.lm2:898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-898)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Greatest common divisor](https://en.wikipedia.org/wiki/Greatest_common_divisor) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:289 (imath: mp_int_gcd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-289) · [LMX adapter: number.lm2:898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-898)


<a id="method-capi_9cd02ab70e1ad721"></a>
## `mp_int_init`

Initializes `z` with 1-digit precision and sets it to zero. This function cannot fail unless `z == NULL`.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `z` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_int_init ( mp_int z )
```

**Native result:** `mp_result`.

**Call shape [`mp_int_init`](../number.lm2#L1186):**

```lm2
number\bigint\imath\mp_int_init(input_z)
```

**C implementation:** [imath.c:326](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-326)

Source: [imath.h:113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-113) · [LMX adapter: number.lm2:1179](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1179) · [imath.h:115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-115) · [LMX adapter: number.lm2:1179](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1179) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-45) · [LMX adapter: number.lm2:1179](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1179)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:115 (imath: mp_int_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-115) · [LMX adapter: number.lm2:1179](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1179)


<a id="method-capi_70ec603aec211b81"></a>
## `mp_int_init_copy`

Initializes `z` to be a copy of an already-initialized value in `old`. The new copy does not share storage with the original.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `z` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `old` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_int_init_copy ( mp_int z , mp_int old )
```

**Native result:** `mp_result`.

**Call shape [`mp_int_init_copy`](../number.lm2#L1157):**

```lm2
number\bigint\imath\mp_int_init_copy(input_z input_old)
```

**C implementation:** [imath.c:368](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-368)

Source: [imath.h:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-126) · [LMX adapter: number.lm2:1146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1146) · [imath.h:128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-128) · [LMX adapter: number.lm2:1146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1146) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-45) · [LMX adapter: number.lm2:1146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1146)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:128 (imath: mp_int_init_copy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-128) · [LMX adapter: number.lm2:1146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1146)


<a id="method-capi_59bd4bcdd34f3bda"></a>
## `mp_int_init_size`

Initializes `z` with at least `prec` digits of storage, and sets it to zero. If `prec` is zero, the default precision is used. In either case the size is rounded up to the nearest multiple of the word size.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `z` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `prec` | `mp_size` | Requested arithmetic precision for the operation. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_int_init_size ( mp_int z , mp_size prec )
```

**Native result:** `mp_result`.

**Call shape [`mp_int_init_size`](../number.lm2#L26):**

```lm2
number\bigint\imath\mp_int_init_size(input_z input_prec)
```

**C implementation:** [imath.c:346](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-346)

Source: [imath.h:121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-121) · [LMX adapter: number.lm2:16](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16) · [imath.h:124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-124) · [LMX adapter: number.lm2:16](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-45) · [LMX adapter: number.lm2:16](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:124 (imath: mp_int_init_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-124) · [LMX adapter: number.lm2:16](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16)


<a id="method-capi_5508fc498619a890"></a>
## `mp_int_init_uvalue`

Initializes `z` to the specified unsigned `value` at default precision.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `z` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `uvalue` | `mp_usmall` | Native integer value assigned to the multiprecision destination. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_int_init_uvalue ( mp_int z , mp_usmall uvalue )
```

**Native result:** `mp_result`.

**Call shape [`mp_int_init_uvalue`](../number.lm2#L330):**

```lm2
number\bigint\imath\mp_int_init_uvalue(input_z input_uvalue)
```

**C implementation:** [imath.c:395](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-395)

Source: [imath.h:133](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-133) · [LMX adapter: number.lm2:321](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-321) · [imath.h:134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-134) · [LMX adapter: number.lm2:321](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-321) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-45) · [LMX adapter: number.lm2:321](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-321)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:134 (imath: mp_int_init_uvalue)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-134) · [LMX adapter: number.lm2:321](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-321)


<a id="method-capi_b56e9ea04452b660"></a>
## `mp_int_init_value`

Initializes `z` to the specified signed `value` at default precision.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `z` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `value` | `mp_small` | Native integer value assigned to the multiprecision destination. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_int_init_value ( mp_int z , mp_small value )
```

**Native result:** `mp_result`.

**Call shape [`mp_int_init_value`](../number.lm2#L124):**

```lm2
number\bigint\imath\mp_int_init_value(input_z input_value)
```

**C implementation:** [imath.c:387](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-387)

Source: [imath.h:130](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-130) · [LMX adapter: number.lm2:115](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-115) · [imath.h:131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-131) · [LMX adapter: number.lm2:115](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-115) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-45) · [LMX adapter: number.lm2:115](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-115)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:131 (imath: mp_int_init_value)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-131) · [LMX adapter: number.lm2:115](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-115)


<a id="method-capi_bfef9b59978f030f"></a>
## `mp_int_invmod`

Sets `c` to the multiplicative inverse of `a` modulo `m`, if it exists. The least non-negative representative of the congruence class is computed.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `m` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `c` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_int_invmod ( mp_int a , mp_int m , mp_int c )
```

**Native result:** `mp_result`.

**Call shape [`mp_int_invmod`](../number.lm2#L1115):**

```lm2
number\bigint\imath\mp_int_invmod(input_a input_m input_c)
```

<details>
<summary>Details from the library documentation</summary>

It returns `MP_UNDEF` if the inverse does not exist, or `MP_RANGE` if `a ==
0` or `m <= 0`.

</details>

**C implementation:** [imath.c:1082](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-1082)

Source: [imath.h:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-278) · [LMX adapter: number.lm2:1101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1101) · [imath.h:283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-283) · [LMX adapter: number.lm2:1101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1101) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-45) · [LMX adapter: number.lm2:1101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1101)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Modular multiplicative inverse](https://en.wikipedia.org/wiki/Modular_multiplicative_inverse) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:283 (imath: mp_int_invmod)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-283) · [LMX adapter: number.lm2:1101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1101)


<a id="method-capi_c2a6fddac5e7cdd7"></a>
## `mp_int_is_even`

Reports whether `z` is even, having remainder 0 when divided by 2.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `z` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |

**LMX result type:** `native_bool`.

```c
static inline bool mp_int_is_even ( mp_int z )
```

**Native result:** `bool`.

**Call shape [`mp_int_is_even`](../number.lm2#L1222):**

```lm2
number\bigint\imath\mp_int_is_even(input_z)
```

**Implementation in header:** [imath.h:111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-111) · [LMX adapter: number.lm2:1215](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1215)

Source: [imath.h:110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-110) · [LMX adapter: number.lm2:1215](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1215) · [imath.h:111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-111) · [LMX adapter: number.lm2:1215](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1215) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-45) · [LMX adapter: number.lm2:1215](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1215)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:111 (imath: mp_int_is_even)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-111) · [LMX adapter: number.lm2:1215](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1215)


<a id="method-capi_dfac7ebaa3ab30bf"></a>
## `mp_int_is_odd`

Reports whether `z` is odd, having remainder 1 when divided by 2.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `z` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |

**LMX result type:** `native_bool`.

```c
static inline bool mp_int_is_odd ( mp_int z )
```

**Native result:** `bool`.

**Call shape [`mp_int_is_odd`](../number.lm2#L1229):**

```lm2
number\bigint\imath\mp_int_is_odd(input_z)
```

<a id="worked-capi_dfac7ebaa3ab30bf"></a>
**LMX example · `mp_int_is_odd`**

Record the answer from `mp_int_is_odd` and count true results.

```lm2
int: matches := 0
native_bool: flag := number\bigint\imath\mp_int_is_odd(z)
if: flag
    matches += 1
```

After this call the count is 1 for true and 0 for false.

**Implementation in header:** [imath.h:108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-108) · [LMX adapter: number.lm2:1215](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1215)

Source: [imath.h:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-107) · [LMX adapter: number.lm2:1215](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1215) · [imath.h:108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-108) · [LMX adapter: number.lm2:1215](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1215) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-45) · [LMX adapter: number.lm2:1215](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1215)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:108 (imath: mp_int_is_odd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-108) · [LMX adapter: number.lm2:1215](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1215)


<a id="method-capi_c6478bccac6c5fc4"></a>
## `mp_int_is_pow2`

Returns `k >= 0` such that `z` is `2^k`, if such a `k` exists. If no such `k` exists, the function returns -1.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `z` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |

**LMX result type:** `int`.

```c
int mp_int_is_pow2 ( mp_int z )
```

**Native result:** `int`.

**Call shape [`mp_int_is_pow2`](../number.lm2#L1175):**

```lm2
number\bigint\imath\mp_int_is_pow2(input_z)
```

**C implementation:** [imath.c:1300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-1300)

Source: [imath.h:251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-251) · [LMX adapter: number.lm2:1161](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1161) · [imath.h:253](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-253) · [LMX adapter: number.lm2:1161](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1161) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-45) · [LMX adapter: number.lm2:1161](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1161)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Exponentiation](https://en.wikipedia.org/wiki/Exponentiation) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:253 (imath: mp_int_is_pow2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-253) · [LMX adapter: number.lm2:1161](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1161)


<a id="method-capi_24fc9dc031de6058"></a>
## `mp_int_lcm`

Sets `c` to the least common multiple of `a` and `b`.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `b` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `c` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_int_lcm ( mp_int a , mp_int b , mp_int c )
```

**Native result:** `mp_result`.

**Call shape [`mp_int_lcm`](../number.lm2#L944):**

```lm2
number\bigint\imath\mp_int_lcm(input_a input_b input_c)
```

<details>
<summary>Details from the library documentation</summary>

It returns `MP_UNDEF` if the LCM is undefined, such as for example if `a`
and `b` are both zero.

</details>

**C implementation:** [imath.c:1272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-1272)

Source: [imath.h:298](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-298) · [LMX adapter: number.lm2:898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-898) · [imath.h:302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-302) · [LMX adapter: number.lm2:898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-898) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-45) · [LMX adapter: number.lm2:898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-898)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Least common multiple](https://en.wikipedia.org/wiki/Least_common_multiple) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:302 (imath: mp_int_lcm)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-302) · [LMX adapter: number.lm2:898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-898)


<a id="method-capi_f872e5d5283e216b"></a>
## `mp_int_mod`

Sets `c` to the remainder of `a / m`. It returns `MP_UNDEF` if `m == 0`, or `MP_RANGE` if `m < 0` . Otherwise the remainder is pinned to `0 <= c < m`.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `m` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `c` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_int_mod ( mp_int a , mp_int m , mp_int c )
```

**Native result:** `mp_result`.

**Call shape [`mp_int_mod`](../number.lm2#L1127):**

```lm2
number\bigint\imath\mp_int_mod(input_a input_m input_c)
```

**C implementation:** [imath.c:819](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-819)

Source: [imath.h:208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-208) · [LMX adapter: number.lm2:1101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1101) · [imath.h:211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-211) · [LMX adapter: number.lm2:1101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1101) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-45) · [LMX adapter: number.lm2:1101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1101)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Modular arithmetic](https://en.wikipedia.org/wiki/Modular_arithmetic) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:211 (imath: mp_int_mod)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-211) · [LMX adapter: number.lm2:1101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1101)


<a id="method-capi_17ed5bf29462926b"></a>
## `mp_int_mod_value`

Sets `*r` to the remainder of `a / value`. The remainder is pinned to `0 <= r < value`.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `value` | `mp_small` | Native integer divisor or modulus. † |
| `r` | `@mp_small` | Destination for the native integer remainder. † |

**LMX result type:** `mp_result`.

```c
static inline mp_result mp_int_mod_value ( mp_int a , mp_small value , mp_small * r )
```

**Native result:** `mp_result`.

**Call shape [`mp_int_mod_value`](../number.lm2#L303):**

```lm2
number\bigint\imath\mp_int_mod_value(input_a input_value input_r)
```

**Implementation in header:** [imath.h:228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-228) · [LMX adapter: number.lm2:292](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-292)

Source: [imath.h:225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-225) · [LMX adapter: number.lm2:292](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-292) · [imath.h:228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-228) · [LMX adapter: number.lm2:292](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-292) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-45) · [LMX adapter: number.lm2:292](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-292)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Modular arithmetic](https://en.wikipedia.org/wiki/Modular_arithmetic) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:228 (imath: mp_int_mod_value)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-228) · [LMX adapter: number.lm2:292](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-292)


<a id="method-capi_d66396d4601772dd"></a>
## `mp_int_mul`

Sets `c` to the product of `a` and `b`.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `b` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `c` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_int_mul ( mp_int a , mp_int b , mp_int c )
```

**Native result:** `mp_result`.

**Call shape [`mp_int_mul`](../number.lm2#L955):**

```lm2
number\bigint\imath\mp_int_mul(input_a input_b input_c)
```

**C implementation:** [imath.c:625](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-625)

Source: [imath.h:177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-177) · [LMX adapter: number.lm2:898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-898) · [imath.h:178](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-178) · [LMX adapter: number.lm2:898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-898) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-45) · [LMX adapter: number.lm2:898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-898)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:178 (imath: mp_int_mul)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-178) · [LMX adapter: number.lm2:898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-898)


<a id="method-capi_e60f0ab22992d195"></a>
## `mp_int_mul_pow2`

Sets `c` to the product of `a` and `2^p2`. Requires `p2 >= 0`.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `p2` | `mp_small` | Binary exponent of the power-of-two multiplier or divisor. † |
| `c` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_int_mul_pow2 ( mp_int a , mp_small p2 , mp_int c )
```

**Native result:** `mp_result`.

**Call shape [`mp_int_mul_pow2`](../number.lm2#L162):**

```lm2
number\bigint\imath\mp_int_mul_pow2(input_a input_p2 input_c)
```

**C implementation:** [imath.c:684](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-684)

Source: [imath.h:183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-183) · [LMX adapter: number.lm2:150](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-150) · [imath.h:184](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-184) · [LMX adapter: number.lm2:150](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-150) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-45) · [LMX adapter: number.lm2:150](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-150)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Exponentiation](https://en.wikipedia.org/wiki/Exponentiation) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:184 (imath: mp_int_mul_pow2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-184) · [LMX adapter: number.lm2:150](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-150)


<a id="method-capi_8d09e862e98daecd"></a>
## `mp_int_mul_value`

Sets `c` to the product of `a` and `value`.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `value` | `mp_small` | Native integer multiplier. † |
| `c` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_int_mul_value ( mp_int a , mp_small value , mp_int c )
```

**Native result:** `mp_result`.

**Call shape [`mp_int_mul_value`](../number.lm2#L188):**

```lm2
number\bigint\imath\mp_int_mul_value(input_a input_value input_c)
```

**C implementation:** [imath.c:675](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-675)

Source: [imath.h:180](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-180) · [LMX adapter: number.lm2:166](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-166) · [imath.h:181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-181) · [LMX adapter: number.lm2:166](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-166) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-45) · [LMX adapter: number.lm2:166](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-166)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:181 (imath: mp_int_mul_value)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-181) · [LMX adapter: number.lm2:166](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-166)


<a id="method-capi_b52ac918d1653fb7"></a>
## `mp_int_multiply_threshold`

Sets the number of digits below which multiplication will use the standard quadratic "schoolbook" multiplication algorithm rather than Karatsuba-Ofman. Requires `ndigits >= sizeof(mp_word)`.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ndigits` | `mp_size` | Internal-digit threshold between schoolbook and Karatsuba multiplication. † |

```c
void mp_int_multiply_threshold ( mp_size ndigits )
```

**Native result:** `void`.

**Call shape [`mp_int_multiply_threshold`](../number.lm2#L1541):**

```lm2
number\bigint\imath\mp_int_multiply_threshold(input_ndigits)
```

**C implementation:** [imath.c:166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-166)

Source: [imath.h:96](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-96) · [LMX adapter: number.lm2:1527](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1527) · [imath.h:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-99) · [LMX adapter: number.lm2:1527](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1527)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:99 (imath: mp_int_multiply_threshold)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-99) · [LMX adapter: number.lm2:1527](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1527)


<a id="method-capi_ba2bc2199161c812"></a>
## `mp_int_neg`

Sets `c` to the additive inverse (negation) of `a`.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `c` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_int_neg ( mp_int a , mp_int c )
```

**Native result:** `mp_result`.

**Call shape [`mp_int_neg`](../number.lm2#L1065):**

```lm2
number\bigint\imath\mp_int_neg(input_a input_c)
```

**C implementation:** [imath.c:486](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-486)

Source: [imath.h:162](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-162) · [LMX adapter: number.lm2:1036](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1036) · [imath.h:163](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-163) · [LMX adapter: number.lm2:1036](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1036) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-45) · [LMX adapter: number.lm2:1036](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1036)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:163 (imath: mp_int_neg)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-163) · [LMX adapter: number.lm2:1036](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1036)


<a id="method-capi_d847595ac8c9ac00"></a>
## `mp_int_read_binary`

Reads a 2's complement binary value from `buf` into `z`, where `len` is the length of the buffer. The contents of `buf` may be overwritten during processing, although they will be restored when the function returns.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `z` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `buf` | `@uchar` | Source bytes of the signed two's-complement or unsigned integer representation. † |
| `len` | `int` | Number of source representation bytes. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_int_read_binary ( mp_int z , unsigned char * buf , int len )
```

**Native result:** `mp_result`.

**Call shape [`mp_int_read_binary`](../number.lm2#L385):**

```lm2
number\bigint\imath\mp_int_read_binary(input_z input_buf input_len)
```

**C implementation:** [imath.c:1555](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-1555)

Source: [imath.h:386](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-386) · [LMX adapter: number.lm2:373](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-373) · [imath.h:389](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-389) · [LMX adapter: number.lm2:373](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-373) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-45) · [LMX adapter: number.lm2:373](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-373)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:389 (imath: mp_int_read_binary)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-389) · [LMX adapter: number.lm2:373](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-373)


<a id="method-capi_d6d75c8af1de6e1a"></a>
## `mp_int_read_cstring`

Reads a string of ASCII digits in the specified `radix` from the zero terminated `str` provided into `z`. For values of `radix > 10`, the letters `A`..`Z` or `a`..`z` are accepted. Letters are interpreted without respect to case.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `z` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `radix` | `mp_size` | Numeral-system base used for numeric conversion. † |
| `str` | `const: @char` | Character data processed by this text operation. † |
| `end` | `@@char` | Destination for a pointer to the first unconsumed character after parsing. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_int_read_cstring ( mp_int z , mp_size radix , const char * str , char * * end )
```

**Native result:** `mp_result`.

**Call shape [`mp_int_read_cstring`](../number.lm2#L78):**

```lm2
number\bigint\imath\mp_int_read_cstring(input_z input_radix input_str input_end)
```

<details>
<summary>Details from the library documentation</summary>

Leading whitespace is ignored, and a leading `+` or `-` is interpreted as a
sign flag. Processing stops when a NUL or any other character out of range
for a digit in the given radix is encountered.

If the whole string was consumed, `MP_OK` is returned; otherwise
`MP_TRUNC`. is returned. If `end` is not NULL, `*end` is set to point to
the first unconsumed byte of the input string (the NUL byte if the whole
string was consumed). This emulates the behavior of the standard C
`strtol()` function.

Requires `MP_MIN_RADIX <= radix <= MP_MAX_RADIX`.

</details>

**C implementation:** [imath.c:1471](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-1471)

Source: [imath.h:350](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-350) · [LMX adapter: number.lm2:63](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-63) · [imath.h:366](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-366) · [LMX adapter: number.lm2:63](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-63) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-45) · [LMX adapter: number.lm2:63](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-63)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:366 (imath: mp_int_read_cstring)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-366) · [LMX adapter: number.lm2:63](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-63)


<a id="method-capi_84623b25606c0555"></a>
## `mp_int_read_string`

Reads a string of ASCII digits in the specified `radix` from the zero terminated `str` provided into `z`. For values of `radix > 10`, the letters `A`..`Z` or `a`..`z` are accepted. Letters are interpreted without respect to case.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `z` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `radix` | `mp_size` | Numeral-system base used for numeric conversion. † |
| `str` | `const: @char` | Character data processed by this text operation. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_int_read_string ( mp_int z , mp_size radix , const char * str )
```

**Native result:** `mp_result`.

**Call shape [`mp_int_read_string`](../number.lm2#L58):**

```lm2
number\bigint\imath\mp_int_read_string(input_z input_radix input_str)
```

<details>
<summary>Details from the library documentation</summary>

Leading whitespace is ignored, and a leading `+` or `-` is interpreted as a
sign flag. Processing stops when a NUL or any other character out of range
for a digit in the given radix is encountered.

If the whole string was consumed, `MP_OK` is returned; otherwise
`MP_TRUNC`. is returned.

Requires `MP_MIN_RADIX <= radix <= MP_MAX_RADIX`.

Read zero-terminated string into z

</details>

**C implementation:** [imath.c:1467](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-1467)

Source: [imath.c:1466](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-1466) · [imath.h:335](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-335) · [LMX adapter: number.lm2:45](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-45) · [imath.h:348](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-348) · [LMX adapter: number.lm2:45](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-45) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-45) · [LMX adapter: number.lm2:45](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-45)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:348 (imath: mp_int_read_string)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-348) · [LMX adapter: number.lm2:45](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-45)


<a id="method-capi_0ed53a411b8f7a17"></a>
## `mp_int_read_unsigned`

Reads an unsigned binary value from `buf` into `z`, where `len` is the length of the buffer. The contents of `buf` are not modified during processing.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `z` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `buf` | `@uchar` | Source bytes of the signed two's-complement or unsigned integer representation. † |
| `len` | `int` | Number of source representation bytes. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_int_read_unsigned ( mp_int z , unsigned char * buf , int len )
```

**Native result:** `mp_result`.

**Call shape [`mp_int_read_unsigned`](../number.lm2#L395):**

```lm2
number\bigint\imath\mp_int_read_unsigned(input_z input_buf input_len)
```

**C implementation:** [imath.c:1606](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-1606)

Source: [imath.h:405](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-405) · [LMX adapter: number.lm2:373](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-373) · [imath.h:408](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-408) · [LMX adapter: number.lm2:373](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-373) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-45) · [LMX adapter: number.lm2:373](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-373)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:408 (imath: mp_int_read_unsigned)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-408) · [LMX adapter: number.lm2:373](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-373)


<a id="method-capi_9bfc475f99818b9b"></a>
## `mp_int_redux_const`

Sets `c` to the reduction constant for Barrett reduction by modulus `m`. Requires that `c` and `m` point to distinct locations.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `c` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_int_redux_const ( mp_int m , mp_int c )
```

**Native result:** `mp_result`.

**Call shape [`mp_int_redux_const`](../number.lm2#L1142):**

```lm2
number\bigint\imath\mp_int_redux_const(input_m input_c)
```

**C implementation:** [imath.c:1076](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-1076)

Source: [imath.h:274](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-274) · [LMX adapter: number.lm2:1131](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1131) · [imath.h:276](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-276) · [LMX adapter: number.lm2:1131](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1131) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-45) · [LMX adapter: number.lm2:1131](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1131)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:276 (imath: mp_int_redux_const)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-276) · [LMX adapter: number.lm2:1131](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1131)


<a id="method-capi_d4756115fe9df6f5"></a>
## `mp_int_root`

Sets `c` to the greatest integer not less than the `b`th root of `a`, using Newton's root-finding algorithm. It returns `MP_UNDEF` if `a < 0` and `b` is even.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `b` | `mp_small` | Positive degree of the integer root. † |
| `c` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_int_root ( mp_int a , mp_small b , mp_int c )
```

**Native result:** `mp_result`.

**Call shape [`mp_int_root`](../number.lm2#L225):**

```lm2
number\bigint\imath\mp_int_root(input_a input_b input_c)
```

<details>
<summary>Details from the library documentation</summary>

Implementation of Newton's root finding method, based loosely on a patch
contributed by Hal Finkel <half@halssoftware.com>
modified by M. J. Fromberger.

</details>

**C implementation:** [imath.c:1310](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-1310)

Source: [imath.c:1306](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-1306) · [imath.h:304](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-304) · [LMX adapter: number.lm2:202](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-202) · [imath.h:307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-307) · [LMX adapter: number.lm2:202](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-202) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-45) · [LMX adapter: number.lm2:202](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-202)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:307 (imath: mp_int_root)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-307) · [LMX adapter: number.lm2:202](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-202)


<a id="method-capi_f9108b91d68b06c1"></a>
## `mp_int_set_uvalue`

Sets `z` to the value of the specified unsigned `value`.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `z` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `uvalue` | `mp_usmall` | Native integer value assigned to the multiprecision destination. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_int_set_uvalue ( mp_int z , mp_usmall uvalue )
```

**Native result:** `mp_result`.

**Call shape [`mp_int_set_uvalue`](../number.lm2#L338):**

```lm2
number\bigint\imath\mp_int_set_uvalue(input_z input_uvalue)
```

**C implementation:** [imath.c:411](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-411)

Source: [imath.h:139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-139) · [LMX adapter: number.lm2:321](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-321) · [imath.h:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-140) · [LMX adapter: number.lm2:321](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-321) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-45) · [LMX adapter: number.lm2:321](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-321)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:140 (imath: mp_int_set_uvalue)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-140) · [LMX adapter: number.lm2:321](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-321)


<a id="method-capi_2717fa8493ff6241"></a>
## `mp_int_set_value`

Sets `z` to the value of the specified signed `value`.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `z` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `value` | `mp_small` | Native integer value assigned to the multiprecision destination. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_int_set_value ( mp_int z , mp_small value )
```

**Native result:** `mp_result`.

**Call shape [`mp_int_set_value`](../number.lm2#L132):**

```lm2
number\bigint\imath\mp_int_set_value(input_z input_value)
```

**C implementation:** [imath.c:403](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-403)

Source: [imath.h:136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-136) · [LMX adapter: number.lm2:115](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-115) · [imath.h:137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-137) · [LMX adapter: number.lm2:115](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-115) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-45) · [LMX adapter: number.lm2:115](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-115)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:137 (imath: mp_int_set_value)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-137) · [LMX adapter: number.lm2:115](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-115)


<a id="method-capi_b82de3fe9268837b"></a>
## `mp_int_sqr`

Sets `c` to the square of `a`.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `c` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_int_sqr ( mp_int a , mp_int c )
```

**Native result:** `mp_result`.

**Call shape [`mp_int_sqr`](../number.lm2#L1074):**

```lm2
number\bigint\imath\mp_int_sqr(input_a input_c)
```

**C implementation:** [imath.c:697](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-697)

Source: [imath.h:186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-186) · [LMX adapter: number.lm2:1036](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1036) · [imath.h:187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-187) · [LMX adapter: number.lm2:1036](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1036) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-45) · [LMX adapter: number.lm2:1036](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1036)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:187 (imath: mp_int_sqr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-187) · [LMX adapter: number.lm2:1036](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1036)


<a id="method-capi_329d8178587c8d73"></a>
## `mp_int_sqrt`

Sets `c` to the greatest integer not less than the square root of `a`. This is a special case of `mp_int_root()`.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `c` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |

**LMX result type:** `mp_result`.

```c
static inline mp_result mp_int_sqrt ( mp_int a , mp_int c )
```

**Native result:** `mp_result`.

**Call shape [`mp_int_sqrt`](../number.lm2#L1084):**

```lm2
number\bigint\imath\mp_int_sqrt(input_a input_c)
```

<a id="worked-capi_329d8178587c8d73"></a>
**LMX example · `mp_int_sqrt`**

Collect the inputs of `mp_int_sqrt` in one method description.

```lm2
ReadMpIntSqrt:
    number\bigint\imath\mp_int: a
    number\bigint\imath\mp_int: c
    return: number\bigint\imath\mp_result
    run:
        return: number\bigint\imath\mp_int_sqrt(a c)
```

Calling `run` yields a `mp_result` value that another method of the same input type can receive.

**Implementation in header:** [imath.h:312](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-312) · [LMX adapter: number.lm2:1036](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1036)

Source: [imath.h:309](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-309) · [LMX adapter: number.lm2:1036](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1036) · [imath.h:312](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-312) · [LMX adapter: number.lm2:1036](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1036) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-45) · [LMX adapter: number.lm2:1036](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1036)

**Further reading:** [DevDocs: sqrt (related C operation)](https://devdocs.io/c/numeric/math/sqrt) · [Wikipedia: Nth root](https://en.wikipedia.org/wiki/Nth_root) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:312 (imath: mp_int_sqrt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-312) · [LMX adapter: number.lm2:1036](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1036)


<a id="method-capi_b80bee1c7d2efbfd"></a>
## `mp_int_string_len`

Reports the minimum number of characters required to represent `z` as a zero-terminated string in the given `radix`. Requires `MP_MIN_RADIX <= radix <= MP_MAX_RADIX`.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `z` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `radix` | `mp_size` | Numeral-system base used for numeric conversion. † |

**LMX result type:** `mp_size`.

```c
mp_size mp_int_string_len ( mp_int z , mp_size radix )
```

**Native result:** `mp_size`.

**Call shape [`mp_int_string_len`](../number.lm2#L40):**

```lm2
number\bigint\imath\mp_int_string_len(input_z input_radix)
```

**C implementation:** [imath.c:1454](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-1454)

Source: [imath.h:330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-330) · [LMX adapter: number.lm2:30](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-30) · [imath.h:333](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-333) · [LMX adapter: number.lm2:30](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-30) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-45) · [LMX adapter: number.lm2:30](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-30)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:333 (imath: mp_int_string_len)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-333) · [LMX adapter: number.lm2:30](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-30)


<a id="method-capi_e6f519e77770ae96"></a>
## `mp_int_sub`

Sets `c` to the difference of `a` less `b`.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `b` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `c` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_int_sub ( mp_int a , mp_int b , mp_int c )
```

**Native result:** `mp_result`.

**Call shape [`mp_int_sub`](../number.lm2#L966):**

```lm2
number\bigint\imath\mp_int_sub(input_a input_b input_c)
```

**C implementation:** [imath.c:563](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-563)

Source: [imath.h:171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-171) · [LMX adapter: number.lm2:898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-898) · [imath.h:172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-172) · [LMX adapter: number.lm2:898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-898) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-45) · [LMX adapter: number.lm2:898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-898)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:172 (imath: mp_int_sub)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-172) · [LMX adapter: number.lm2:898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-898)


<a id="method-capi_d3be7e16a782a2e5"></a>
## `mp_int_sub_value`

Sets `c` to the difference of `a` less `value`.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `value` | `mp_small` | Native integer subtrahend. † |
| `c` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_int_sub_value ( mp_int a , mp_small value , mp_int c )
```

**Native result:** `mp_result`.

**Call shape [`mp_int_sub_value`](../number.lm2#L198):**

```lm2
number\bigint\imath\mp_int_sub_value(input_a input_value input_c)
```

**C implementation:** [imath.c:616](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-616)

Source: [imath.h:174](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-174) · [LMX adapter: number.lm2:166](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-166) · [imath.h:175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-175) · [LMX adapter: number.lm2:166](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-166) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-45) · [LMX adapter: number.lm2:166](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-166)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:175 (imath: mp_int_sub_value)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-175) · [LMX adapter: number.lm2:166](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-166)


<a id="method-capi_eb88df08dc4c6244"></a>
## `mp_int_swap`

Swaps the values and storage between `a` and `c`.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `c` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |

```c
void mp_int_swap ( mp_int a , mp_int c )
```

**Native result:** `void`.

**Call shape [`mp_int_swap`](../number.lm2#L1097):**

```lm2
number\bigint\imath\mp_int_swap(input_a input_c)
```

**C implementation:** [imath.c:456](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-456)

Source: [imath.h:153](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-153) · [LMX adapter: number.lm2:1088](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1088) · [imath.h:154](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-154) · [LMX adapter: number.lm2:1088](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1088) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-45) · [LMX adapter: number.lm2:1088](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1088)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:154 (imath: mp_int_swap)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-154) · [LMX adapter: number.lm2:1088](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1088)


<a id="method-capi_286a280fb38ca646"></a>
## `mp_int_to_binary`

Converts `z` to 2's complement binary, writing at most `limit` bytes into the given `buf`. Returns `MP_TRUNC` if the buffer limit was too small to contain the whole value. If this occurs, the contents of buf will be effectively garbage, as the function uses the buffer as scratch space.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `z` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `buf` | `@uchar` | Destination buffer for the binary integer representation. † |
| `limit` | `int` | Maximum destination-buffer size in bytes/characters. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_int_to_binary ( mp_int z , unsigned char * buf , int limit )
```

**Native result:** `mp_result`.

**Call shape [`mp_int_to_binary`](../number.lm2#L412):**

```lm2
number\bigint\imath\mp_int_to_binary(input_z input_buf input_limit)
```

<details>
<summary>Details from the library documentation</summary>

The binary representation of `z` is in base-256 with digits ordered from
most significant to least significant (network byte ordering).  The
high-order bit of the first byte is set for negative values, clear for
non-negative values.

As a result, non-negative values will be padded with a leading zero byte if
the high-order byte of the base-256 magnitude is set.  This extra byte is
accounted for by the `mp_int_binary_len()` function.

</details>

**C implementation:** [imath.c:1542](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-1542)

Source: [imath.h:371](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-371) · [LMX adapter: number.lm2:399](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-399) · [imath.h:384](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-384) · [LMX adapter: number.lm2:399](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-399) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-45) · [LMX adapter: number.lm2:399](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-399)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:384 (imath: mp_int_to_binary)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-384) · [LMX adapter: number.lm2:399](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-399)


<a id="method-capi_473f2adc8e8f2f24"></a>
## `mp_int_to_int`

Returns `MP_OK` if `z` is representable as `mp_small`, else `MP_RANGE`. If `out` is not NULL, `*out` is set to the value of `z` when `MP_OK`.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `z` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `out` | `@mp_small` | Destination for the converted native integer. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_int_to_int ( mp_int z , mp_small * out )
```

**Native result:** `mp_result`.

**Call shape [`mp_int_to_int`](../number.lm2#L353):**

```lm2
number\bigint\imath\mp_int_to_int(input_z input_out)
```

**C implementation:** [imath.c:1357](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-1357)

Source: [imath.h:314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-314) · [LMX adapter: number.lm2:343](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-343) · [imath.h:316](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-316) · [LMX adapter: number.lm2:343](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-343) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-45) · [LMX adapter: number.lm2:343](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-343)

**Further reading:** [DevDocs: Numeric conversions (related C reference)](https://devdocs.io/c/language/conversion) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:316 (imath: mp_int_to_int)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-316) · [LMX adapter: number.lm2:343](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-343)


<a id="method-capi_68fcae8ec425509c"></a>
## `mp_int_to_string`

Converts `z` to a zero-terminated string of characters in the specified `radix`, writing at most `limit` characters to `str` including the terminating NUL value. A leading `-` is used to indicate a negative value.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `z` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `radix` | `mp_size` | Numeral-system base used for numeric conversion. † |
| `str` | `@char` | Character data processed by this text operation. † |
| `limit` | `int` | Maximum destination-buffer size in bytes/characters. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_int_to_string ( mp_int z , mp_size radix , char * str , int limit )
```

**Native result:** `mp_result`.

**Call shape [`mp_int_to_string`](../number.lm2#L97):**

```lm2
number\bigint\imath\mp_int_to_string(input_z input_radix input_str input_limit)
```

<details>
<summary>Details from the library documentation</summary>

Returns `MP_TRUNC` if `limit` was to small to write all of `z`.
Requires `MP_MIN_RADIX <= radix <= MP_MAX_RADIX`.

</details>

**C implementation:** [imath.c:1405](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-1405)

Source: [imath.h:322](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-322) · [LMX adapter: number.lm2:83](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-83) · [imath.h:328](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-328) · [LMX adapter: number.lm2:83](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-83) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-45) · [LMX adapter: number.lm2:83](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-83)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:328 (imath: mp_int_to_string)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-328) · [LMX adapter: number.lm2:83](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-83)


<a id="method-capi_369b5a6d6e82f4f4"></a>
## `mp_int_to_uint`

Returns `MP_OK` if `z` is representable as `mp_usmall`, or `MP_RANGE`. If `out` is not NULL, `*out` is set to the value of `z` when `MP_OK`.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `z` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `out` | `@mp_usmall` | Destination for the converted native integer. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_int_to_uint ( mp_int z , mp_usmall * out )
```

**Native result:** `mp_result`.

**Call shape [`mp_int_to_uint`](../number.lm2#L368):**

```lm2
number\bigint\imath\mp_int_to_uint(input_z input_out)
```

**C implementation:** [imath.c:1381](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-1381)

Source: [imath.h:318](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-318) · [LMX adapter: number.lm2:358](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-358) · [imath.h:320](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-320) · [LMX adapter: number.lm2:358](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-358) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-45) · [LMX adapter: number.lm2:358](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-358)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:320 (imath: mp_int_to_uint)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-320) · [LMX adapter: number.lm2:358](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-358)


<a id="method-capi_46528c690621ca17"></a>
## `mp_int_to_unsigned`

Converts the magnitude of `z` to unsigned binary, writing at most `limit` bytes into the given `buf`. The sign of `z` is ignored, but `z` is not modified. Returns `MP_TRUNC` if the buffer limit was too small to contain the whole value. If this occurs, the contents of `buf` will be effectively garbage, as the function uses the buffer as scratch space during conversion.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `z` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `buf` | `@uchar` | Destination buffer for the binary integer representation. † |
| `limit` | `int` | Maximum destination-buffer size in bytes/characters. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_int_to_unsigned ( mp_int z , unsigned char * buf , int limit )
```

**Native result:** `mp_result`.

**Call shape [`mp_int_to_unsigned`](../number.lm2#L424):**

```lm2
number\bigint\imath\mp_int_to_unsigned(input_z input_buf input_limit)
```

<details>
<summary>Details from the library documentation</summary>

The binary representation of `z` is in base-256 with digits ordered from
most significant to least significant (network byte ordering).

</details>

**C implementation:** [imath.c:1598](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-1598)

Source: [imath.h:394](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-394) · [LMX adapter: number.lm2:399](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-399) · [imath.h:403](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-403) · [LMX adapter: number.lm2:399](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-399) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-45) · [LMX adapter: number.lm2:399](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-399)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:403 (imath: mp_int_to_unsigned)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-403) · [LMX adapter: number.lm2:399](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-399)


<a id="method-capi_c824387efddb610e"></a>
## `mp_int_unsigned_len`

Returns the number of bytes required to represent `z` as an unsigned binary value in base 256.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `z` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |

**LMX result type:** `mp_size`.

```c
mp_size mp_int_unsigned_len ( mp_int z )
```

**Native result:** `mp_size`.

**Call shape [`mp_int_unsigned_len`](../number.lm2#L1211):**

```lm2
number\bigint\imath\mp_int_unsigned_len(input_z)
```

**C implementation:** [imath.c:1624](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-1624)

Source: [imath.h:410](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-410) · [LMX adapter: number.lm2:1190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1190) · [imath.h:412](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-412) · [LMX adapter: number.lm2:1190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1190) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-45) · [LMX adapter: number.lm2:1190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1190)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:412 (imath: mp_int_unsigned_len)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-412) · [LMX adapter: number.lm2:1190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1190)


<a id="method-capi_b795f89fa70a50ac"></a>
## `mp_int_zero`

Sets `z` to zero. The allocated storage of `z` is not changed.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `z` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |

```c
void mp_int_zero ( mp_int z )
```

**Native result:** `void`.

**Call shape [`mp_int_zero`](../number.lm2#L1254):**

```lm2
number\bigint\imath\mp_int_zero(input_z)
```

**C implementation:** [imath.c:468](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-468)

Source: [imath.h:156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-156) · [LMX adapter: number.lm2:1233](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1233) · [imath.h:157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-157) · [LMX adapter: number.lm2:1233](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1233) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-45) · [LMX adapter: number.lm2:1233](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1233)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:157 (imath: mp_int_zero)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-157) · [LMX adapter: number.lm2:1233](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1233)


<a id="method-capi_f07f86521bc86108"></a>
## `mp_rat_abs`

Sets `c` to the absolute value of `a`.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |
| `c` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_rat_abs ( mp_rat a , mp_rat c )
```

**Native result:** `mp_result`.

**Call shape [`mp_rat_abs`](../number.lm2#L1351):**

```lm2
number\bigint\imath\mp_rat_abs(input_a input_c)
```

**C implementation:** [imrat.c:197](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-197)

Source: [imrat.h:128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-128) · [LMX adapter: number.lm2:1343](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1343) · [imrat.h:129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-129) · [LMX adapter: number.lm2:1343](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1343) · [imrat.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-39) · [LMX adapter: number.lm2:1343](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1343)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imrat.h:129 (imath: mp_rat_abs)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-129) · [LMX adapter: number.lm2:1343](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1343)


<a id="method-capi_c4eb05351ba24690"></a>
## `mp_rat_add`

Sets `c` to the sum of `a` and `b`.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |
| `b` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |
| `c` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_rat_add ( mp_rat a , mp_rat b , mp_rat c )
```

**Native result:** `mp_result`.

**Call shape [`mp_rat_add`](../number.lm2#L1315):**

```lm2
number\bigint\imath\mp_rat_add(input_a input_b input_c)
```

**C implementation:** [imrat.c:239](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-239)

Source: [imrat.h:138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-138) · [LMX adapter: number.lm2:1305](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1305) · [imrat.h:139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-139) · [LMX adapter: number.lm2:1305](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1305) · [imrat.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-39) · [LMX adapter: number.lm2:1305](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1305)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imrat.h:139 (imath: mp_rat_add)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-139) · [LMX adapter: number.lm2:1305](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1305)

<a id="scenario-more_science_exact_fraction_sum"></a>
**Adding exact fractions**

Add the rational numbers 1/6 and 1/3. Imath stores their numerators and denominators as arbitrary-precision integers and reduces the fraction.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/extensions/numeric_extra_imath.lm2"

ExactFractionSum:
    return: int
    run:
        number\bigint\imath\mp_rat: a := number\bigint\mp_rat_alloc()
        number\bigint\imath\mp_rat: b := number\bigint\mp_rat_alloc()
        number\bigint\imath\mp_rat: sum := number\bigint\mp_rat_alloc()
        Standard\assert(a != 0 && b != 0 && sum != 0)
        [32]char: text
        Standard\assert(number\bigint\mp_rat_set_value(a 1 6) = ImathNative\okay())
        Standard\assert(number\bigint\mp_rat_set_value(b 1 3) = ImathNative\okay())
        Standard\assert(number\bigint\mp_rat_add(a b sum) = ImathNative\okay())
        Standard\assert(number\bigint\mp_rat_to_string(sum 10 @text[0] 32) = ImathNative\okay())
        Standard\assert(Standard\strcmp(@text[0] "1/2") = 0)
        number\bigint\mp_rat_free(sum)
        number\bigint\mp_rat_free(b)
        number\bigint\mp_rat_free(a)
        Standard\puts("1/6 + 1/3 = 1/2")
        return: 0
```

The result’s string representation is 1/2. Release all three rational values after checking it.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_exact_fraction_sum.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_exact_fraction_sum.lm3&lang=en&ref=main#line-1)


<a id="method-capi_b23fb5c0f7f1da01"></a>
## `mp_rat_add_int`

Sets `c` to the sum of `a` and integer `b`.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |
| `b` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `c` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_rat_add_int ( mp_rat a , mp_int b , mp_rat c )
```

**Native result:** `mp_result`.

**Call shape [`mp_rat_add_int`](../number.lm2#L480):**

```lm2
number\bigint\imath\mp_rat_add_int(input_a input_b input_c)
```

**C implementation:** [imrat.c:291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-291)

Source: [imrat.h:151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-151) · [LMX adapter: number.lm2:469](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-469) · [imrat.h:152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-152) · [LMX adapter: number.lm2:469](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-469) · [imrat.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-39) · [LMX adapter: number.lm2:469](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-469) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-45) · [LMX adapter: number.lm2:469](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-469)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imrat.h:152 (imath: mp_rat_add_int)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-152) · [LMX adapter: number.lm2:469](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-469)


<a id="method-capi_6f86228b28f84d07"></a>
## `mp_rat_alloc`

Allocates a fresh zero-valued `mpq_t` on the heap, returning NULL in case of error. The only possible error is out-of-memory.

### Arguments

No arguments.

**LMX result type:** `mp_rat`.

```c
mp_rat mp_rat_alloc ( void )
```

**Native result:** `mp_rat`.

**Call shape [`mp_rat_alloc`](../number.lm2#L1582):**

```lm2
number\bigint\imath\mp_rat_alloc()
```

**C implementation:** [imrat.c:61](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-61)

Source: [imrat.h:61](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-61) · [LMX adapter: number.lm2:1575](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1575) · [imrat.h:63](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-63) · [LMX adapter: number.lm2:1575](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1575)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imrat.h:63 (imath: mp_rat_alloc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-63) · [LMX adapter: number.lm2:1575](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1575)


<a id="method-capi_30bff19178cfebf1"></a>
## `mp_rat_clear`

Releases the storage used by `r`.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |

```c
void mp_rat_clear ( mp_rat r )
```

**Native result:** `void`.

**Call shape [`mp_rat_clear`](../number.lm2#L1457):**

```lm2
number\bigint\imath\mp_rat_clear(input_r)
```

**C implementation:** [imrat.c:154](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-154)

Source: [imrat.h:98](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-98) · [LMX adapter: number.lm2:1452](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1452) · [imrat.h:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-99) · [LMX adapter: number.lm2:1452](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1452) · [imrat.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-39) · [LMX adapter: number.lm2:1452](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1452)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imrat.h:99 (imath: mp_rat_clear)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-99) · [LMX adapter: number.lm2:1452](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1452)


<a id="method-capi_6f1c6f444a15142b"></a>
## `mp_rat_compare`

Returns the comparator of `a` and `b`.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |
| `b` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |

**LMX result type:** `int`.

```c
int mp_rat_compare ( mp_rat a , mp_rat b )
```

**Native result:** `int`.

**Call shape [`mp_rat_compare`](../number.lm2#L1293):**

```lm2
number\bigint\imath\mp_rat_compare(input_a input_b)
```

**C implementation:** [imrat.c:400](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-400)

Source: [imrat.h:177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-177) · [LMX adapter: number.lm2:1285](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1285) · [imrat.h:178](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-178) · [LMX adapter: number.lm2:1285](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1285) · [imrat.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-39) · [LMX adapter: number.lm2:1285](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1285)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imrat.h:178 (imath: mp_rat_compare)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-178) · [LMX adapter: number.lm2:1285](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1285)


<a id="method-capi_24fed9fa4d24941e"></a>
## `mp_rat_compare_unsigned`

Returns the comparator of the magnitudes of `a` and `b`, disregarding their signs. Neither `a` nor `b` is modified by the comparison.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |
| `b` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |

**LMX result type:** `int`.

```c
int mp_rat_compare_unsigned ( mp_rat a , mp_rat b )
```

**Native result:** `int`.

**Call shape [`mp_rat_compare_unsigned`](../number.lm2#L1301):**

```lm2
number\bigint\imath\mp_rat_compare_unsigned(input_a input_b)
```

**C implementation:** [imrat.c:422](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-422)

Source: [imrat.h:180](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-180) · [LMX adapter: number.lm2:1285](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1285) · [imrat.h:182](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-182) · [LMX adapter: number.lm2:1285](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1285) · [imrat.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-39) · [LMX adapter: number.lm2:1285](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1285)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imrat.h:182 (imath: mp_rat_compare_unsigned)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-182) · [LMX adapter: number.lm2:1285](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1285)


<a id="method-capi_a1086fd046ebdd7c"></a>
## `mp_rat_compare_value`

Returns the comparator of `r` and the signed ratio `n / d`. It returns `MP_UNDEF` if `d` is zero.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |
| `n` | `mp_small` | Native integer numerator of the rational value. † |
| `d` | `mp_small` | Native integer denominator of the rational value. † |

**LMX result type:** `int`.

```c
int mp_rat_compare_value ( mp_rat r , mp_small n , mp_small d )
```

**Native result:** `int`.

**Call shape [`mp_rat_compare_value`](../number.lm2#L720):**

```lm2
number\bigint\imath\mp_rat_compare_value(input_r input_n input_d)
```

**C implementation:** [imrat.c:454](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-454)

Source: [imrat.h:187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-187) · [LMX adapter: number.lm2:710](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-710) · [imrat.h:189](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-189) · [LMX adapter: number.lm2:710](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-710) · [imrat.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-39) · [LMX adapter: number.lm2:710](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-710)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imrat.h:189 (imath: mp_rat_compare_value)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-189) · [LMX adapter: number.lm2:710](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-710)


<a id="method-capi_2cd1b46b20b44186"></a>
## `mp_rat_compare_zero`

Returns the comparator of `r` and zero.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |

**LMX result type:** `int`.

```c
int mp_rat_compare_zero ( mp_rat r )
```

**Native result:** `int`.

**Call shape [`mp_rat_compare_zero`](../number.lm2#L1396):**

```lm2
number\bigint\imath\mp_rat_compare_zero(input_r)
```

**C implementation:** [imrat.c:452](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-452)

Source: [imrat.h:184](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-184) · [LMX adapter: number.lm2:1390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1390) · [imrat.h:185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-185) · [LMX adapter: number.lm2:1390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1390) · [imrat.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-39) · [LMX adapter: number.lm2:1390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1390)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imrat.h:185 (imath: mp_rat_compare_zero)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-185) · [LMX adapter: number.lm2:1390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1390)


<a id="method-capi_7a4fc3b0b31d2e1c"></a>
## `mp_rat_copy`

Sets `c` to a copy of the value of `a`. No new memory is allocated unless a term of `a` has more significant digits than the corresponding term of `c` has allocated.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |
| `c` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_rat_copy ( mp_rat a , mp_rat c )
```

**Native result:** `mp_result`.

**Call shape [`mp_rat_copy`](../number.lm2#L1359):**

```lm2
number\bigint\imath\mp_rat_copy(input_a input_c)
```

**C implementation:** [imrat.c:181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-181)

Source: [imrat.h:120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-120) · [LMX adapter: number.lm2:1343](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1343) · [imrat.h:123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-123) · [LMX adapter: number.lm2:1343](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1343) · [imrat.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-39) · [LMX adapter: number.lm2:1343](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1343)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imrat.h:123 (imath: mp_rat_copy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-123) · [LMX adapter: number.lm2:1343](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1343)


<a id="method-capi_936f8596980e70a6"></a>
## `mp_rat_decimal_len`

Reports the length in bytes of the buffer needed to convert `r` using the `mp_rat_to_decimal()` function with the specified `radix` and `prec`. The buffer size estimate may slightly exceed the actual required capacity.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |
| `radix` | `mp_size` | Numeral-system base used for numeric conversion. † |
| `prec` | `mp_size` | Requested arithmetic precision for the operation. † |

**LMX result type:** `mp_size`.

```c
mp_size mp_rat_decimal_len ( mp_rat r , mp_size radix , mp_size prec )
```

**Native result:** `mp_size`.

**Call shape [`mp_rat_decimal_len`](../number.lm2#L633):**

```lm2
number\bigint\imath\mp_rat_decimal_len(input_r input_radix input_prec)
```

**C implementation:** [imrat.c:642](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-642)

Source: [imrat.h:240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-240) · [LMX adapter: number.lm2:622](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-622) · [imrat.h:243](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-243) · [LMX adapter: number.lm2:622](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-622) · [imrat.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-39) · [LMX adapter: number.lm2:622](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-622)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imrat.h:243 (imath: mp_rat_decimal_len)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-243) · [LMX adapter: number.lm2:622](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-622)


<a id="method-capi_895d13f9d2c85fec"></a>
## `mp_rat_decompose`

Sets `ipart` to the integer part of `r` and `fpart` to the difference of `r - ipart`. If `r < 0` then the signs of `ipart` and `fpart` will also be negative, unless they are zero.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |
| `ipart` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `fpart` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_rat_decompose ( mp_rat r , mp_int ipart , mp_rat fpart )
```

**Native result:** `mp_result`.

**Call shape [`mp_rat_decompose`](../number.lm2#L523):**

```lm2
number\bigint\imath\mp_rat_decompose(input_r input_ipart input_fpart)
```

<details>
<summary>Details from the library documentation</summary>

At least one of `ipart` and `fpart` must be non-NULL.
If `ipart` is NULL the integer part is discarded.
If `fpart` is NULL, the fractional part is discarded.

</details>

**C implementation:** [imrat.c:359](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-359)

Source: [imrat.h:168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-168) · [LMX adapter: number.lm2:511](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-511) · [imrat.h:175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-175) · [LMX adapter: number.lm2:511](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-511) · [imrat.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-39) · [LMX adapter: number.lm2:511](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-511) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-45) · [LMX adapter: number.lm2:511](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-511)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imrat.h:175 (imath: mp_rat_decompose)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-175) · [LMX adapter: number.lm2:511](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-511)


<a id="method-capi_b8554b551bafdefc"></a>
## `mp_rat_denom`

Sets `z` to a copy of the denominator of `r`.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |
| `z` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_rat_denom ( mp_rat r , mp_int z )
```

**Native result:** `mp_result`.

**Call shape [`mp_rat_denom`](../number.lm2#L438):**

```lm2
number\bigint\imath\mp_rat_denom(input_r input_z)
```

**C implementation:** [imrat.c:173](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-173)

Source: [imrat.h:111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-111) · [LMX adapter: number.lm2:429](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-429) · [imrat.h:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-112) · [LMX adapter: number.lm2:429](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-429) · [imrat.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-39) · [LMX adapter: number.lm2:429](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-429) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-45) · [LMX adapter: number.lm2:429](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-429)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imrat.h:112 (imath: mp_rat_denom)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-112) · [LMX adapter: number.lm2:429](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-429)


<a id="method-capi_da4c46ca09d72adc"></a>
## `mp_rat_denom_ref`

Returns a pointer to the denominator of `r`.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |

**LMX result type:** `mp_int`.

```c
mp_int mp_rat_denom_ref ( mp_rat r )
```

**Native result:** `mp_int`.

**Call shape [`mp_rat_denom_ref`](../number.lm2#L1406):**

```lm2
number\bigint\imath\mp_rat_denom_ref(input_r)
```

**C implementation:** [imrat.c:177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-177)

Source: [imrat.h:114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-114) · [LMX adapter: number.lm2:1400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1400) · [imrat.h:115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-115) · [LMX adapter: number.lm2:1400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1400) · [imrat.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-39) · [LMX adapter: number.lm2:1400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1400)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imrat.h:115 (imath: mp_rat_denom_ref)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-115) · [LMX adapter: number.lm2:1400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1400)


<a id="method-capi_2b90c0fcb939a8b5"></a>
## `mp_rat_div`

Sets `c` to the ratio `a / b` if that ratio is defined. It returns `MP_UNDEF` if `b` is zero.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |
| `b` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |
| `c` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_rat_div ( mp_rat a , mp_rat b , mp_rat c )
```

**Native result:** `mp_result`.

**Call shape [`mp_rat_div`](../number.lm2#L1323):**

```lm2
number\bigint\imath\mp_rat_div(input_a input_b input_c)
```

**C implementation:** [imrat.c:263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-263)

Source: [imrat.h:147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-147) · [LMX adapter: number.lm2:1305](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1305) · [imrat.h:149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-149) · [LMX adapter: number.lm2:1305](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1305) · [imrat.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-39) · [LMX adapter: number.lm2:1305](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1305)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imrat.h:149 (imath: mp_rat_div)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-149) · [LMX adapter: number.lm2:1305](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1305)


<a id="method-capi_7756f6525637e8ac"></a>
## `mp_rat_div_int`

Sets `c` to the ratio `a / b` if that ratio is defined. It returns `MP_UNDEF` if `b` is zero.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |
| `b` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `c` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_rat_div_int ( mp_rat a , mp_int b , mp_rat c )
```

**Native result:** `mp_result`.

**Call shape [`mp_rat_div_int`](../number.lm2#L489):**

```lm2
number\bigint\imath\mp_rat_div_int(input_a input_b input_c)
```

**C implementation:** [imrat.c:324](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-324)

Source: [imrat.h:160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-160) · [LMX adapter: number.lm2:469](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-469) · [imrat.h:162](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-162) · [LMX adapter: number.lm2:469](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-469) · [imrat.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-39) · [LMX adapter: number.lm2:469](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-469) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-45) · [LMX adapter: number.lm2:469](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-469)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imrat.h:162 (imath: mp_rat_div_int)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-162) · [LMX adapter: number.lm2:469](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-469)


<a id="method-capi_6f728d6bf0d2ed23"></a>
## `mp_rat_expt`

Sets `c` to the value of `a` raised to the `b` power. It returns `MP_RANGE` if `b < 0`.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |
| `b` | `mp_small` | Integer exponent applied to the integer or rational base. † |
| `c` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_rat_expt ( mp_rat a , mp_small b , mp_rat c )
```

**Native result:** `mp_result`.

**Call shape [`mp_rat_expt`](../number.lm2#L690):**

```lm2
number\bigint\imath\mp_rat_expt(input_a input_b input_c)
```

**C implementation:** [imrat.c:340](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-340)

Source: [imrat.h:164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-164) · [LMX adapter: number.lm2:680](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-680) · [imrat.h:166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-166) · [LMX adapter: number.lm2:680](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-680) · [imrat.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-39) · [LMX adapter: number.lm2:680](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-680)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imrat.h:166 (imath: mp_rat_expt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-166) · [LMX adapter: number.lm2:680](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-680)


<a id="method-capi_3b6f7a46509d55ae"></a>
## `mp_rat_free`

Releases the storage used by `r` and also `r` itself. This should only be used for `r` allocated by `mp_rat_alloc()`.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |

```c
void mp_rat_free ( mp_rat r )
```

**Native result:** `void`.

**Call shape [`mp_rat_free`](../number.lm2#L1464):**

```lm2
number\bigint\imath\mp_rat_free(input_r)
```

**C implementation:** [imrat.c:159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-159)

Source: [imrat.h:101](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-101) · [LMX adapter: number.lm2:1452](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1452) · [imrat.h:103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-103) · [LMX adapter: number.lm2:1452](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1452) · [imrat.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-39) · [LMX adapter: number.lm2:1452](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1452)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imrat.h:103 (imath: mp_rat_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-103) · [LMX adapter: number.lm2:1452](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1452)


<a id="method-capi_207f48dc405c5b5b"></a>
## `mp_rat_init`

Initializes `r` with 1-digit precision and sets it to zero. This function cannot fail unless `r` is NULL.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_rat_init ( mp_rat r )
```

**Native result:** `mp_result`.

**Call shape [`mp_rat_init`](../number.lm2#L1422):**

```lm2
number\bigint\imath\mp_rat_init(input_r)
```

**C implementation:** [imrat.c:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-49)

Source: [imrat.h:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-57) · [LMX adapter: number.lm2:1416](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1416) · [imrat.h:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-59) · [LMX adapter: number.lm2:1416](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1416) · [imrat.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-39) · [LMX adapter: number.lm2:1416](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1416)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imrat.h:59 (imath: mp_rat_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-59) · [LMX adapter: number.lm2:1416](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1416)


<a id="method-capi_b8a62edcae53a666"></a>
## `mp_rat_init_copy`

Initializes `r` to be a copy of an already-initialized value in `old`. The new copy does not share storage with the original.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |
| `old` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_rat_init_copy ( mp_rat r , mp_rat old )
```

**Native result:** `mp_result`.

**Call shape [`mp_rat_init_copy`](../number.lm2#L1386):**

```lm2
number\bigint\imath\mp_rat_init_copy(input_r input_old)
```

**C implementation:** [imrat.c:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-90)

Source: [imrat.h:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-78) · [LMX adapter: number.lm2:1377](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1377) · [imrat.h:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-80) · [LMX adapter: number.lm2:1377](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1377) · [imrat.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-39) · [LMX adapter: number.lm2:1377](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1377)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imrat.h:80 (imath: mp_rat_init_copy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-80) · [LMX adapter: number.lm2:1377](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1377)


<a id="method-capi_99022c396b0b89b3"></a>
## `mp_rat_init_size`

Initializes `r` with at least `n_prec` digits of storage for the numerator and `d_prec` digits of storage for the denominator, and value zero.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |
| `n_prec` | `mp_size` | Initial internal-digit capacity for the numerator or denominator, respectively. † |
| `d_prec` | `mp_size` | Initial internal-digit capacity for the numerator or denominator, respectively. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_rat_init_size ( mp_rat r , mp_size n_prec , mp_size d_prec )
```

**Native result:** `mp_result`.

**Call shape [`mp_rat_init_size`](../number.lm2#L618):**

```lm2
number\bigint\imath\mp_rat_init_size(input_r input_n_prec input_d_prec)
```

<a id="worked-capi_99022c396b0b89b3"></a>
**LMX example · `mp_rat_init_size`**

Collect the inputs of `mp_rat_init_size` in one method description.

```lm2
ReadMpRatInitSize:
    number\bigint\imath\mp_rat: r
    number\bigint\imath\mp_size: n_prec
    number\bigint\imath\mp_size: d_prec
    return: number\bigint\imath\mp_result
    run:
        return: number\bigint\imath\mp_rat_init_size(r n_prec d_prec)
```

Calling `run` yields a `mp_result` value that another method of the same input type can receive.

<details>
<summary>Details from the library documentation</summary>

If either precision is zero, the default precision is used, rounded up to
the nearest word size.

</details>

**C implementation:** [imrat.c:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-76)

Source: [imrat.h:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-71) · [LMX adapter: number.lm2:607](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-607) · [imrat.h:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-76) · [LMX adapter: number.lm2:607](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-607) · [imrat.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-39) · [LMX adapter: number.lm2:607](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-607)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imrat.h:76 (imath: mp_rat_init_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-76) · [LMX adapter: number.lm2:607](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-607)


<a id="method-capi_18774102c75c9d7c"></a>
## `mp_rat_is_integer`

Reports whether `r` is an integer, having canonical denominator 1.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |

**LMX result type:** `native_bool`.

```c
bool mp_rat_is_integer ( mp_rat r )
```

**Native result:** `bool`.

**Call shape [`mp_rat_is_integer`](../number.lm2#L1448):**

```lm2
number\bigint\imath\mp_rat_is_integer(input_r)
```

**C implementation:** [imrat.c:473](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-473)

Source: [imrat.h:191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-191) · [LMX adapter: number.lm2:1442](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1442) · [imrat.h:192](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-192) · [LMX adapter: number.lm2:1442](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1442) · [imrat.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-39) · [LMX adapter: number.lm2:1442](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1442)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imrat.h:192 (imath: mp_rat_is_integer)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-192) · [LMX adapter: number.lm2:1442](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1442)


<a id="method-capi_a803704972e074a1"></a>
## `mp_rat_mul`

Sets `c` to the product of `a` and `b`.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |
| `b` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |
| `c` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_rat_mul ( mp_rat a , mp_rat b , mp_rat c )
```

**Native result:** `mp_result`.

**Call shape [`mp_rat_mul`](../number.lm2#L1331):**

```lm2
number\bigint\imath\mp_rat_mul(input_a input_b input_c)
```

**C implementation:** [imrat.c:247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-247)

Source: [imrat.h:144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-144) · [LMX adapter: number.lm2:1305](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1305) · [imrat.h:145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-145) · [LMX adapter: number.lm2:1305](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1305) · [imrat.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-39) · [LMX adapter: number.lm2:1305](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1305)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imrat.h:145 (imath: mp_rat_mul)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-145) · [LMX adapter: number.lm2:1305](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1305)


<a id="method-capi_9105874e25186fd0"></a>
## `mp_rat_mul_int`

Sets `c` to the product of `a` and integer `b`.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |
| `b` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `c` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_rat_mul_int ( mp_rat a , mp_int b , mp_rat c )
```

**Native result:** `mp_result`.

**Call shape [`mp_rat_mul_int`](../number.lm2#L498):**

```lm2
number\bigint\imath\mp_rat_mul_int(input_a input_b input_c)
```

**C implementation:** [imrat.c:311](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-311)

Source: [imrat.h:157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-157) · [LMX adapter: number.lm2:469](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-469) · [imrat.h:158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-158) · [LMX adapter: number.lm2:469](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-469) · [imrat.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-39) · [LMX adapter: number.lm2:469](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-469) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-45) · [LMX adapter: number.lm2:469](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-469)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imrat.h:158 (imath: mp_rat_mul_int)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-158) · [LMX adapter: number.lm2:469](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-469)


<a id="method-capi_00a85e93572b2406"></a>
## `mp_rat_neg`

Sets `c` to the absolute value of `a`.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |
| `c` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_rat_neg ( mp_rat a , mp_rat c )
```

**Native result:** `mp_result`.

**Call shape [`mp_rat_neg`](../number.lm2#L1366):**

```lm2
number\bigint\imath\mp_rat_neg(input_a input_c)
```

**C implementation:** [imrat.c:208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-208)

Source: [imrat.h:131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-131) · [LMX adapter: number.lm2:1343](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1343) · [imrat.h:132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-132) · [LMX adapter: number.lm2:1343](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1343) · [imrat.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-39) · [LMX adapter: number.lm2:1343](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1343)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imrat.h:132 (imath: mp_rat_neg)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-132) · [LMX adapter: number.lm2:1343](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1343)


<a id="method-capi_e08e388871cc6a1d"></a>
## `mp_rat_numer`

Sets `z` to a copy of the numerator of `r`.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |
| `z` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_rat_numer ( mp_rat r , mp_int z )
```

**Native result:** `mp_result`.

**Call shape [`mp_rat_numer`](../number.lm2#L446):**

```lm2
number\bigint\imath\mp_rat_numer(input_r input_z)
```

**C implementation:** [imrat.c:167](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-167)

Source: [imrat.h:105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-105) · [LMX adapter: number.lm2:429](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-429) · [imrat.h:106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-106) · [LMX adapter: number.lm2:429](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-429) · [imrat.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-39) · [LMX adapter: number.lm2:429](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-429) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-45) · [LMX adapter: number.lm2:429](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-429)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imrat.h:106 (imath: mp_rat_numer)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-106) · [LMX adapter: number.lm2:429](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-429)


<a id="method-capi_34578fcb3935d52c"></a>
## `mp_rat_numer_ref`

Returns a pointer to the numerator of `r`.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |

**LMX result type:** `mp_int`.

```c
mp_int mp_rat_numer_ref ( mp_rat r )
```

**Native result:** `mp_int`.

**Call shape [`mp_rat_numer_ref`](../number.lm2#L1412):**

```lm2
number\bigint\imath\mp_rat_numer_ref(input_r)
```

<a id="worked-capi_34578fcb3935d52c"></a>
**LMX example · `mp_rat_numer_ref`**

Collect the inputs of `mp_rat_numer_ref` in one method description.

```lm2
ReadMpRatNumerRef:
    number\bigint\imath\mp_rat: r
    return: number\bigint\imath\mp_int
    run:
        return: number\bigint\imath\mp_rat_numer_ref(r)
```

Calling `run` yields a `mp_int` value that another method of the same input type can receive.

**C implementation:** [imrat.c:171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-171)

Source: [imrat.h:108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-108) · [LMX adapter: number.lm2:1400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1400) · [imrat.h:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-109) · [LMX adapter: number.lm2:1400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1400) · [imrat.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-39) · [LMX adapter: number.lm2:1400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1400)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imrat.h:109 (imath: mp_rat_numer_ref)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-109) · [LMX adapter: number.lm2:1400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1400)


<a id="method-capi_6324c619a1c48b7e"></a>
## `mp_rat_read_cdecimal`

Sets `r` to the value represented by a zero-terminated string `str` in the format `"z.ffff"` including a sign flag. It returns `MP_UNDEF` if the effective denominator is zero. If `end` is not NULL then `*end` is set to point to the first unconsumed character in the string, after parsing.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |
| `radix` | `mp_size` | Numeral-system base used for numeric conversion. † |
| `str` | `const: @char` | Character data processed by this text operation. † |
| `end` | `@@char` | Destination for a pointer to the first unconsumed character after parsing. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_rat_read_cdecimal ( mp_rat r , mp_size radix , const char * str , char * * end )
```

**Native result:** `mp_result`.

**Call shape [`mp_rat_read_cdecimal`](../number.lm2#L581):**

```lm2
number\bigint\imath\mp_rat_read_cdecimal(input_r input_radix input_str input_end)
```

**C implementation:** [imrat.c:721](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-721)

Source: [imrat.h:277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-277) · [LMX adapter: number.lm2:567](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-567) · [imrat.h:282](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-282) · [LMX adapter: number.lm2:567](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-567) · [imrat.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-39) · [LMX adapter: number.lm2:567](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-567)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imrat.h:282 (imath: mp_rat_read_cdecimal)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-282) · [LMX adapter: number.lm2:567](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-567)


<a id="method-capi_f1a0b5ecc56967b4"></a>
## `mp_rat_read_cstring`

Sets `r` to the value represented by a zero-terminated string `str` in the format `"n/d"` including a sign flag. It returns `MP_UNDEF` if the encoded denominator has value zero. If `end` is not NULL then `*end` is set to point to the first unconsumed character in the string, after parsing.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |
| `radix` | `mp_size` | Numeral-system base used for numeric conversion. † |
| `str` | `const: @char` | Character data processed by this text operation. † |
| `end` | `@@char` | Destination for a pointer to the first unconsumed character after parsing. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_rat_read_cstring ( mp_rat r , mp_size radix , const char * str , char * * end )
```

**Native result:** `mp_result`.

**Call shape [`mp_rat_read_cstring`](../number.lm2#L592):**

```lm2
number\bigint\imath\mp_rat_read_cstring(input_r input_radix input_str input_end)
```

**C implementation:** [imrat.c:659](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-659)

Source: [imrat.h:250](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-250) · [LMX adapter: number.lm2:567](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-567) · [imrat.h:255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-255) · [LMX adapter: number.lm2:567](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-567) · [imrat.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-39) · [LMX adapter: number.lm2:567](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-567)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imrat.h:255 (imath: mp_rat_read_cstring)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-255) · [LMX adapter: number.lm2:567](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-567)


<a id="method-capi_b693b785233c4072"></a>
## `mp_rat_read_decimal`

Sets `r` to the value represented by a zero-terminated string `str` in the format `"z.ffff"` including a sign flag. It returns `MP_UNDEF` if the effective denominator is zero.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |
| `radix` | `mp_size` | Numeral-system base used for numeric conversion. † |
| `str` | `const: @char` | Character data processed by this text operation. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_rat_read_decimal ( mp_rat r , mp_size radix , const char * str )
```

**Native result:** `mp_result`.

**Call shape [`mp_rat_read_decimal`](../number.lm2#L553):**

```lm2
number\bigint\imath\mp_rat_read_decimal(input_r input_radix input_str)
```

**C implementation:** [imrat.c:717](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-717)

Source: [imrat.h:272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-272) · [LMX adapter: number.lm2:542](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-542) · [imrat.h:275](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-275) · [LMX adapter: number.lm2:542](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-542) · [imrat.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-39) · [LMX adapter: number.lm2:542](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-542)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imrat.h:275 (imath: mp_rat_read_decimal)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-275) · [LMX adapter: number.lm2:542](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-542)


<a id="method-capi_5e217f5e6e1ed70a"></a>
## `mp_rat_read_string`

Sets `r` to the value represented by a zero-terminated string `str` in the format `"n/d"` including a sign flag. It returns `MP_UNDEF` if the encoded denominator has value zero.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |
| `radix` | `mp_size` | Numeral-system base used for numeric conversion. † |
| `str` | `const: @char` | Character data processed by this text operation. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_rat_read_string ( mp_rat r , mp_size radix , const char * str )
```

**Native result:** `mp_result`.

**Call shape [`mp_rat_read_string`](../number.lm2#L562):**

```lm2
number\bigint\imath\mp_rat_read_string(input_r input_radix input_str)
```

**C implementation:** [imrat.c:655](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-655)

Source: [imrat.h:245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-245) · [LMX adapter: number.lm2:542](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-542) · [imrat.h:248](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-248) · [LMX adapter: number.lm2:542](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-542) · [imrat.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-39) · [LMX adapter: number.lm2:542](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-542)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imrat.h:248 (imath: mp_rat_read_string)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-248) · [LMX adapter: number.lm2:542](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-542)


<a id="method-capi_c21089cb931a2c21"></a>
## `mp_rat_read_ustring`

Sets `r` to the value represented by a zero-terminated string `str` having one of the following formats, each with an optional leading sign flag:

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |
| `radix` | `mp_size` | Numeral-system base used for numeric conversion. † |
| `str` | `const: @char` | Character data processed by this text operation. † |
| `end` | `@@char` | Destination for a pointer to the first unconsumed character after parsing. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_rat_read_ustring ( mp_rat r , mp_size radix , const char * str , char * * end )
```

**Native result:** `mp_result`.

**Call shape [`mp_rat_read_ustring`](../number.lm2#L602):**

```lm2
number\bigint\imath\mp_rat_read_ustring(input_r input_radix input_str input_end)
```

<details>
<summary>Details from the library documentation</summary>

n         : integer format, e.g. "123"
n/d       : ratio format, e.g., "-12/5"
z.ffff    : decimal format, e.g., "1.627"

It returns `MP_UNDEF` if the effective denominator is zero. If `end` is not
NULL then `*end` is set to point to the first unconsumed character in the
string, after parsing.

Read a string and figure out what format it's in.  The radix may be supplied
as zero to use "default" behaviour.

This function will accept either a/b notation or decimal notation.

</details>

**C implementation:** [imrat.c:702](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-702)

Source: [imrat.c:697](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-697) · [imrat.h:258](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-258) · [LMX adapter: number.lm2:567](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-567) · [imrat.h:269](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-269) · [LMX adapter: number.lm2:567](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-567) · [imrat.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-39) · [LMX adapter: number.lm2:567](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-567)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imrat.h:269 (imath: mp_rat_read_ustring)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-269) · [LMX adapter: number.lm2:567](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-567)


<a id="method-capi_093edffecb5608ac"></a>
## `mp_rat_recip`

Sets `c` to the reciprocal of `a` if the reciprocal is defined. It returns `MP_UNDEF` if `a` is zero.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |
| `c` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_rat_recip ( mp_rat a , mp_rat c )
```

**Native result:** `mp_result`.

**Call shape [`mp_rat_recip`](../number.lm2#L1373):**

```lm2
number\bigint\imath\mp_rat_recip(input_a input_c)
```

**C implementation:** [imrat.c:219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-219)

Source: [imrat.h:134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-134) · [LMX adapter: number.lm2:1343](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1343) · [imrat.h:136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-136) · [LMX adapter: number.lm2:1343](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1343) · [imrat.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-39) · [LMX adapter: number.lm2:1343](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1343)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imrat.h:136 (imath: mp_rat_recip)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-136) · [LMX adapter: number.lm2:1343](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1343)


<a id="method-capi_6729cd18774009a5"></a>
## `mp_rat_reduce`

Reduces `r` in-place to lowest terms and canonical form.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_rat_reduce ( mp_rat r )
```

**Native result:** `mp_result`.

**Call shape [`mp_rat_reduce`](../number.lm2#L1428):**

```lm2
number\bigint\imath\mp_rat_reduce(input_r)
```

<a id="worked-capi_6729cd18774009a5"></a>
**LMX example · `mp_rat_reduce`**

Collect the inputs of `mp_rat_reduce` in one method description.

```lm2
ReadMpRatReduce:
    number\bigint\imath\mp_rat: r
    return: number\bigint\imath\mp_result
    run:
        return: number\bigint\imath\mp_rat_reduce(r)
```

Calling `run` yields a `mp_result` value that another method of the same input type can receive.

<details>
<summary>Details from the library documentation</summary>

Zero is represented as 0/1, one as 1/1, and signs are adjusted so that the
sign of the value is carried by the numerator.

</details>

**C implementation:** [imrat.c:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-74)

Source: [imrat.h:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-65) · [LMX adapter: number.lm2:1416](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1416) · [imrat.h:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-69) · [LMX adapter: number.lm2:1416](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1416) · [imrat.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-39) · [LMX adapter: number.lm2:1416](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1416)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imrat.h:69 (imath: mp_rat_reduce)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-69) · [LMX adapter: number.lm2:1416](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1416)


<a id="method-capi_1c8f971181dceefa"></a>
## `mp_rat_set`

Sets the value of `r` to the ratio of signed `numer` to signed `denom`. It returns `MP_UNDEF` if `denom` is zero.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |
| `numer` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `denom` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_rat_set ( mp_rat r , mp_int numer , mp_int denom )
```

**Native result:** `mp_result`.

**Call shape [`mp_rat_set`](../number.lm2#L464):**

```lm2
number\bigint\imath\mp_rat_set(input_r input_numer input_denom)
```

<details>
<summary>Details from the library documentation</summary>

At least one of `numer` and `denom` must be non-NULL.
If `numer` is NULL, the value of `r` is set to 1 / `denom`.
If `denom` is NULL, the value of `r` is set to `numer` / 1.

</details>

**C implementation:** [imrat.c:102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-102)

Source: [imrat.h:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-82) · [LMX adapter: number.lm2:451](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-451) · [imrat.h:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-88) · [LMX adapter: number.lm2:451](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-451) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-45) · [LMX adapter: number.lm2:451](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-451) · [imrat.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-39) · [LMX adapter: number.lm2:451](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-451)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imrat.h:88 (imath: mp_rat_set)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-88) · [LMX adapter: number.lm2:451](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-451)


<a id="method-capi_3b166587f8914a12"></a>
## `mp_rat_set_uvalue`

Sets the value of `r` to the ratio of unsigned `numer` to unsigned `denom`. It returns `MP_UNDEF` if `denom` is zero.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |
| `numer` | `mp_usmall` | Native integer numerator of the rational value. † |
| `denom` | `mp_usmall` | Native integer denominator of the rational value. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_rat_set_uvalue ( mp_rat r , mp_usmall numer , mp_usmall denom )
```

**Native result:** `mp_result`.

**Call shape [`mp_rat_set_uvalue`](../number.lm2#L736):**

```lm2
number\bigint\imath\mp_rat_set_uvalue(input_r input_numer input_denom)
```

**C implementation:** [imrat.c:139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-139)

Source: [imrat.h:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-94) · [LMX adapter: number.lm2:725](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-725) · [imrat.h:96](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-96) · [LMX adapter: number.lm2:725](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-725) · [imrat.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-39) · [LMX adapter: number.lm2:725](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-725)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imrat.h:96 (imath: mp_rat_set_uvalue)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-96) · [LMX adapter: number.lm2:725](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-725)


<a id="method-capi_bb4bf10c19d0be68"></a>
## `mp_rat_set_value`

Sets the value of `r` to the ratio of signed `numer` to signed `denom`. It returns `MP_UNDEF` if `denom` is zero.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |
| `numer` | `mp_small` | Native integer numerator of the rational value. † |
| `denom` | `mp_small` | Native integer denominator of the rational value. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_rat_set_value ( mp_rat r , mp_small numer , mp_small denom )
```

**Native result:** `mp_result`.

**Call shape [`mp_rat_set_value`](../number.lm2#L706):**

```lm2
number\bigint\imath\mp_rat_set_value(input_r input_numer input_denom)
```

**C implementation:** [imrat.c:124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-124)

Source: [imrat.h:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-90) · [LMX adapter: number.lm2:695](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-695) · [imrat.h:92](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-92) · [LMX adapter: number.lm2:695](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-695) · [imrat.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-39) · [LMX adapter: number.lm2:695](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-695)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imrat.h:92 (imath: mp_rat_set_value)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-92) · [LMX adapter: number.lm2:695](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-695)


<a id="method-capi_a4bd8d6caacebd86"></a>
## `mp_rat_sign`

Reports the sign of `r`.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |

**LMX result type:** `mp_sign`.

```c
mp_sign mp_rat_sign ( mp_rat r )
```

**Native result:** `mp_sign`.

**Call shape [`mp_rat_sign`](../number.lm2#L1438):**

```lm2
number\bigint\imath\mp_rat_sign(input_r)
```

**C implementation:** [imrat.c:179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-179)

Source: [imrat.h:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-117) · [LMX adapter: number.lm2:1432](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1432) · [imrat.h:118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-118) · [LMX adapter: number.lm2:1432](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1432) · [imrat.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-39) · [LMX adapter: number.lm2:1432](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1432)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imrat.h:118 (imath: mp_rat_sign)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-118) · [LMX adapter: number.lm2:1432](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1432)


<a id="method-capi_399cc43d1c10239e"></a>
## `mp_rat_string_len`

Reports the minimum number of characters required to represent `r` as a zero-terminated string in the given `radix`. Requires `MP_MIN_RADIX <= radix <= MP_MAX_RADIX`.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |
| `radix` | `mp_size` | Numeral-system base used for numeric conversion. † |

**LMX result type:** `mp_size`.

```c
mp_size mp_rat_string_len ( mp_rat r , mp_size radix )
```

**Native result:** `mp_size`.

**Call shape [`mp_rat_string_len`](../number.lm2#L537):**

```lm2
number\bigint\imath\mp_rat_string_len(input_r input_radix)
```

**C implementation:** [imrat.c:626](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-626)

Source: [imrat.h:235](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-235) · [LMX adapter: number.lm2:528](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-528) · [imrat.h:238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-238) · [LMX adapter: number.lm2:528](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-528) · [imrat.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-39) · [LMX adapter: number.lm2:528](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-528)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imrat.h:238 (imath: mp_rat_string_len)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-238) · [LMX adapter: number.lm2:528](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-528)


<a id="method-capi_9c2acb0d119e956d"></a>
## `mp_rat_sub`

Sets `c` to the difference of `a` less `b`.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |
| `b` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |
| `c` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_rat_sub ( mp_rat a , mp_rat b , mp_rat c )
```

**Native result:** `mp_result`.

**Call shape [`mp_rat_sub`](../number.lm2#L1339):**

```lm2
number\bigint\imath\mp_rat_sub(input_a input_b input_c)
```

**C implementation:** [imrat.c:243](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-243)

Source: [imrat.h:141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-141) · [LMX adapter: number.lm2:1305](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1305) · [imrat.h:142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-142) · [LMX adapter: number.lm2:1305](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1305) · [imrat.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-39) · [LMX adapter: number.lm2:1305](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1305)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imrat.h:142 (imath: mp_rat_sub)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-142) · [LMX adapter: number.lm2:1305](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1305)


<a id="method-capi_46f5bce4b1b8dd63"></a>
## `mp_rat_sub_int`

Sets `c` to the difference of `a` less integer `b`.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |
| `b` | `mp_int` | Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign. † |
| `c` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_rat_sub_int ( mp_rat a , mp_int b , mp_rat c )
```

**Native result:** `mp_result`.

**Call shape [`mp_rat_sub_int`](../number.lm2#L507):**

```lm2
number\bigint\imath\mp_rat_sub_int(input_a input_b input_c)
```

**C implementation:** [imrat.c:301](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-301)

Source: [imrat.h:154](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-154) · [LMX adapter: number.lm2:469](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-469) · [imrat.h:155](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-155) · [LMX adapter: number.lm2:469](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-469) · [imrat.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-39) · [LMX adapter: number.lm2:469](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-469) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-45) · [LMX adapter: number.lm2:469](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-469)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imrat.h:155 (imath: mp_rat_sub_int)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-155) · [LMX adapter: number.lm2:469](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-469)


<a id="method-capi_d9b61b5273142beb"></a>
## `mp_rat_to_decimal`

Converts the value of `r` to a string in decimal-point notation with the specified radix, writing no more than `limit` bytes of data to the given output buffer. It generates `prec` digits of precision, and requires `MP_MIN_RADIX <= radix <= MP_MAX_RADIX`.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |
| `radix` | `mp_size` | Numeral-system base used for numeric conversion. † |
| `prec` | `mp_size` | Requested arithmetic precision for the operation. † |
| `round` | `mp_round_mode` | Rounding policy for limiting the fractional output precision. † |
| `str` | `@char` | Character data processed by this text operation. † |
| `limit` | `int` | Maximum destination-buffer size in bytes/characters. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_rat_to_decimal ( mp_rat r , mp_size radix , mp_size prec , mp_round_mode round , char * str , int limit )
```

**Native result:** `mp_result`.

**Call shape [`mp_rat_to_decimal`](../number.lm2#L656):**

```lm2
number\bigint\imath\mp_rat_to_decimal(input_r input_radix input_prec input_round input_str input_limit)
```

<details>
<summary>Details from the library documentation</summary>

Ratios usually must be rounded when they are being converted for output as
a decimal value.  There are four rounding modes currently supported:

MP_ROUND_DOWN
Truncates the value toward zero.
Example:  12.009 to 2dp becomes 12.00

MP_ROUND_UP
Rounds the value away from zero:
Example:  12.001 to 2dp becomes 12.01, but
12.000 to 2dp remains 12.00

MP_ROUND_HALF_DOWN
Rounds the value to nearest digit, half goes toward zero.
Example:  12.005 to 2dp becomes 12.00, but
12.006 to 2dp becomes 12.01

MP_ROUND_HALF_UP
Rounds the value to nearest digit, half rounds upward.
Example:  12.005 to 2dp becomes 12.01, but
12.004 to 2dp becomes 12.00

</details>

**C implementation:** [imrat.c:514](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-514)

Source: [imrat.h:205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-205) · [LMX adapter: number.lm2:638](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-638) · [imrat.h:232](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-232) · [LMX adapter: number.lm2:638](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-638) · [imrat.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-39) · [LMX adapter: number.lm2:638](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-638)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imrat.h:232 (imath: mp_rat_to_decimal)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-232) · [LMX adapter: number.lm2:638](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-638)


<a id="method-capi_70ad8bb14b39f78a"></a>
## `mp_rat_to_ints`

Reports whether the numerator and denominator of `r` can be represented as small signed integers, and if so stores the corresponding values to `num` and `den`. It returns `MP_RANGE` if either cannot be so represented.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |
| `num` | `@mp_small` | Destination for the converted native numerator or denominator, respectively. † |
| `den` | `@mp_small` | Destination for the converted native numerator or denominator, respectively. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_rat_to_ints ( mp_rat r , mp_small * num , mp_small * den )
```

**Native result:** `mp_result`.

**Call shape [`mp_rat_to_ints`](../number.lm2#L752):**

```lm2
number\bigint\imath\mp_rat_to_ints(input_r input_num input_den)
```

**C implementation:** [imrat.c:477](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-477)

Source: [imrat.h:194](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-194) · [LMX adapter: number.lm2:741](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-741) · [imrat.h:197](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-197) · [LMX adapter: number.lm2:741](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-741) · [imrat.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-39) · [LMX adapter: number.lm2:741](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-741)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imrat.h:197 (imath: mp_rat_to_ints)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-197) · [LMX adapter: number.lm2:741](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-741)


<a id="method-capi_b1d2133d4906fdef"></a>
## `mp_rat_to_string`

Converts `r` to a zero-terminated string of the format `"n/d"` with `n` and `d` in the specified radix and writing no more than `limit` bytes to the given output buffer `str`. The output of the numerator includes a sign flag if `r` is negative. Requires `MP_MIN_RADIX <= radix <= MP_MAX_RADIX`.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |
| `radix` | `mp_size` | Numeral-system base used for numeric conversion. † |
| `str` | `@char` | Character data processed by this text operation. † |
| `limit` | `int` | Maximum destination-buffer size in bytes/characters. † |

**LMX result type:** `mp_result`.

```c
mp_result mp_rat_to_string ( mp_rat r , mp_size radix , char * str , int limit )
```

**Native result:** `mp_result`.

**Call shape [`mp_rat_to_string`](../number.lm2#L675):**

```lm2
number\bigint\imath\mp_rat_to_string(input_r input_radix input_str input_limit)
```

**C implementation:** [imrat.c:488](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-488)

Source: [imrat.h:199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-199) · [LMX adapter: number.lm2:661](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-661) · [imrat.h:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-203) · [LMX adapter: number.lm2:661](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-661) · [imrat.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-39) · [LMX adapter: number.lm2:661](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-661)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imrat.h:203 (imath: mp_rat_to_string)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-203) · [LMX adapter: number.lm2:661](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-661)


<a id="method-capi_6b770423b24a6e73"></a>
## `mp_rat_zero`

Sets `r` to zero. The allocated storage of `r` is not changed.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `mp_rat` | Rational number represented by arbitrary-precision integer numerator and denominator. † |

```c
void mp_rat_zero ( mp_rat r )
```

**Native result:** `void`.

**Call shape [`mp_rat_zero`](../number.lm2#L1470):**

```lm2
number\bigint\imath\mp_rat_zero(input_r)
```

<a id="worked-capi_6b770423b24a6e73"></a>
**LMX example · `mp_rat_zero`**

Count calls to `mp_rat_zero` while processing the next item.

```lm2
if: hasItem
    number\bigint\imath\mp_rat_zero(r)
    calls += 1
```

Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

**C implementation:** [imrat.c:192](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-192)

Source: [imrat.h:125](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-125) · [LMX adapter: number.lm2:1452](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1452) · [imrat.h:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-126) · [LMX adapter: number.lm2:1452](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1452) · [imrat.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-39) · [LMX adapter: number.lm2:1452](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1452)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imrat.h:126 (imath: mp_rat_zero)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-126) · [LMX adapter: number.lm2:1452](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1452)
