# numeric_extra:softfloat — method reference

Pinned source version: `3e (2018-01-20)`. License: BSD-3-Clause.

<a id="example"></a>
## LMX example · `f32_eq`

Two `float32_t` values hold zero as `0x00000000` and `0x80000000`. Compare their numeric values under IEEE 754.

```lm2
SignedZeros:
    number\float\softfloat\float32_t: positive
    number\float\softfloat\float32_t: negative
    return: native_bool
    run:
        return: number\float\softfloat\f32_eq(positive negative)
```

The result is true. Their sign bits differ but both values are zero.

[`f32_eq`](#method-capi_fd52152f1afd7d6e)

## Practical examples

- [Exact addition and IEEE 754 rounding flags](#scenario-more_science_ieee_addition_flags)

## Function examples

[`extF80_add`](#worked-capi_2c57de8a60a96b38) · [`extF80_isSignalingNaN`](#worked-capi_e7f3d13c0dab62a7) · [`extF80_to_f16`](#worked-capi_ee6225fb6690d562) · [`f128_add`](#worked-capi_e70e656bfc1fd2cc)

[`f128_isSignalingNaN`](#worked-capi_28cd63699e3b2710) · [`f128_to_f16`](#worked-capi_1cba2a4a0bb6c817) · [`f16_add`](#worked-capi_5480714c999883ca) · [`f16_isSignalingNaN`](#worked-capi_eeb4e8e65c25d83e)

[`f16_sqrt`](#worked-capi_6c9d879d129b7849) · [`f32_add`](#worked-capi_1c243ee297004c7e) · [`f32_isSignalingNaN`](#worked-capi_85f75ff6579b686d) · [`f32_to_f16`](#worked-capi_28aad585384401b0)

[`f64_add`](#worked-capi_6be15be8fda95332) · [`f64_isSignalingNaN`](#worked-capi_4e35b65da2f7a2ec) · [`f64_to_f16`](#worked-capi_daba76c8b437021a) · [`i32_to_f16`](#worked-capi_22bda176c9691dbc)

[`softfloat_raiseFlags`](#worked-capi_6c03e5dc42ae5b4e)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_94277bf8aba65950"></a>
## `extF80M_add`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @extFloat80_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `const: @extFloat80_t` | Second numeric operand of the arithmetic or comparison operation. † |
| `arg3` | `@extFloat80_t` | Storage for the resulting floating-point value. † |

```c
void extF80M_add ( const extFloat80_t * , const extFloat80_t * , extFloat80_t * )
```

**Native result:** `void`.

**Call shape [`extF80M_add`](../number.lm2#L14700):**

```lm2
number\float\softfloat\extF80M_add(input_arg1 input_arg2 input_arg3)
```

**C implementation — source variants:** [extF80M_add.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_add.c&lang=en#line-45) · [extF80M_add.c:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_add.c&lang=en#line-86)

Source: [softfloat.h:294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-294) · [LMX adapter: number.lm2:14692](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14692) · [extF80M_add.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_add.c&lang=en#line-45)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_db92bdb30b64849a"></a>
## `extF80M_div`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @extFloat80_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `const: @extFloat80_t` | Second numeric operand of the arithmetic or comparison operation. † |
| `arg3` | `@extFloat80_t` | Storage for the resulting floating-point value. † |

```c
void extF80M_div ( const extFloat80_t * , const extFloat80_t * , extFloat80_t * )
```

**Native result:** `void`.

**Call shape [`extF80M_div`](../number.lm2#L14707):**

```lm2
number\float\softfloat\extF80M_div(input_arg1 input_arg2 input_arg3)
```

**C implementation — source variants:** [extF80M_div.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_div.c&lang=en#line-47) · [extF80M_div.c:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_div.c&lang=en#line-58)

Source: [softfloat.h:297](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-297) · [LMX adapter: number.lm2:14692](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14692) · [extF80M_div.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_div.c&lang=en#line-47)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_9c10f0333a91d9a1"></a>
## `extF80M_eq`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @extFloat80_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `const: @extFloat80_t` | Second numeric operand of the arithmetic or comparison operation. † |

**LMX result type:** `native_bool`.

```c
bool extF80M_eq ( const extFloat80_t * , const extFloat80_t * )
```

**Native result:** `bool`.

**Call shape [`extF80M_eq`](../number.lm2#L15065):**

```lm2
number\float\softfloat\extF80M_eq(input_arg1 input_arg2)
```

**C implementation — source variants:** [extF80M_eq.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_eq.c&lang=en#line-46) · [extF80M_eq.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_eq.c&lang=en#line-55)

Source: [softfloat.h:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-300) · [LMX adapter: number.lm2:15058](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15058) · [extF80M_eq.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_eq.c&lang=en#line-46)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_e22a675c48404dea"></a>
## `extF80M_eq_signaling`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @extFloat80_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `const: @extFloat80_t` | Second numeric operand of the arithmetic or comparison operation. † |

**LMX result type:** `native_bool`.

```c
bool extF80M_eq_signaling ( const extFloat80_t * , const extFloat80_t * )
```

**Native result:** `bool`.

**Call shape [`extF80M_eq_signaling`](../number.lm2#L15071):**

```lm2
number\float\softfloat\extF80M_eq_signaling(input_arg1 input_arg2)
```

**C implementation — source variants:** [extF80M_eq_signaling.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_eq_signaling.c&lang=en#line-45) · [extF80M_eq_signaling.c:54](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_eq_signaling.c&lang=en#line-54)

Source: [softfloat.h:303](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-303) · [LMX adapter: number.lm2:15058](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15058) · [extF80M_eq_signaling.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_eq_signaling.c&lang=en#line-45)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_53f0887eb8142be3"></a>
## `extF80M_isSignalingNaN`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @extFloat80_t` | First numeric operand or source value of the conversion. † |

**LMX result type:** `native_bool`.

```c
bool extF80M_isSignalingNaN ( const extFloat80_t * )
```

**Native result:** `bool`.

**Call shape [`extF80M_isSignalingNaN`](../number.lm2#L15131):**

```lm2
number\float\softfloat\extF80M_isSignalingNaN(input_arg1)
```

**C implementation:** [extF80M_isSignalingNaN.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2F8086-SSE%2FextF80M_isSignalingNaN.c&lang=en#line-44)

Source: [softfloat.h:306](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-306) · [LMX adapter: number.lm2:15126](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15126) · [extF80M_isSignalingNaN.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2F8086-SSE%2FextF80M_isSignalingNaN.c&lang=en#line-44)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_4cb8d3c3b0a5f3cd"></a>
## `extF80M_le`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @extFloat80_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `const: @extFloat80_t` | Second numeric operand of the arithmetic or comparison operation. † |

**LMX result type:** `native_bool`.

```c
bool extF80M_le ( const extFloat80_t * , const extFloat80_t * )
```

**Native result:** `bool`.

**Call shape [`extF80M_le`](../number.lm2#L15077):**

```lm2
number\float\softfloat\extF80M_le(input_arg1 input_arg2)
```

**C implementation — source variants:** [extF80M_le.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_le.c&lang=en#line-45) · [extF80M_le.c:54](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_le.c&lang=en#line-54)

Source: [softfloat.h:301](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-301) · [LMX adapter: number.lm2:15058](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15058) · [extF80M_le.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_le.c&lang=en#line-45)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_ca16ee433bf305b2"></a>
## `extF80M_le_quiet`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @extFloat80_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `const: @extFloat80_t` | Second numeric operand of the arithmetic or comparison operation. † |

**LMX result type:** `native_bool`.

```c
bool extF80M_le_quiet ( const extFloat80_t * , const extFloat80_t * )
```

**Native result:** `bool`.

**Call shape [`extF80M_le_quiet`](../number.lm2#L15083):**

```lm2
number\float\softfloat\extF80M_le_quiet(input_arg1 input_arg2)
```

**C implementation — source variants:** [extF80M_le_quiet.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_le_quiet.c&lang=en#line-46) · [extF80M_le_quiet.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_le_quiet.c&lang=en#line-55)

Source: [softfloat.h:304](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-304) · [LMX adapter: number.lm2:15058](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15058) · [extF80M_le_quiet.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_le_quiet.c&lang=en#line-46)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_a69c627293310b0b"></a>
## `extF80M_lt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @extFloat80_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `const: @extFloat80_t` | Second numeric operand of the arithmetic or comparison operation. † |

**LMX result type:** `native_bool`.

```c
bool extF80M_lt ( const extFloat80_t * , const extFloat80_t * )
```

**Native result:** `bool`.

**Call shape [`extF80M_lt`](../number.lm2#L15089):**

```lm2
number\float\softfloat\extF80M_lt(input_arg1 input_arg2)
```

**C implementation — source variants:** [extF80M_lt.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_lt.c&lang=en#line-45) · [extF80M_lt.c:54](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_lt.c&lang=en#line-54)

Source: [softfloat.h:302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-302) · [LMX adapter: number.lm2:15058](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15058) · [extF80M_lt.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_lt.c&lang=en#line-45)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_1e24a37a703d0176"></a>
## `extF80M_lt_quiet`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @extFloat80_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `const: @extFloat80_t` | Second numeric operand of the arithmetic or comparison operation. † |

**LMX result type:** `native_bool`.

```c
bool extF80M_lt_quiet ( const extFloat80_t * , const extFloat80_t * )
```

**Native result:** `bool`.

**Call shape [`extF80M_lt_quiet`](../number.lm2#L15095):**

```lm2
number\float\softfloat\extF80M_lt_quiet(input_arg1 input_arg2)
```

**C implementation — source variants:** [extF80M_lt_quiet.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_lt_quiet.c&lang=en#line-46) · [extF80M_lt_quiet.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_lt_quiet.c&lang=en#line-55)

Source: [softfloat.h:305](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-305) · [LMX adapter: number.lm2:15058](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15058) · [extF80M_lt_quiet.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_lt_quiet.c&lang=en#line-46)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_56152a505740c0f5"></a>
## `extF80M_mul`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @extFloat80_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `const: @extFloat80_t` | Second numeric operand of the arithmetic or comparison operation. † |
| `arg3` | `@extFloat80_t` | Storage for the resulting floating-point value. † |

```c
void extF80M_mul ( const extFloat80_t * , const extFloat80_t * , extFloat80_t * )
```

**Native result:** `void`.

**Call shape [`extF80M_mul`](../number.lm2#L14714):**

```lm2
number\float\softfloat\extF80M_mul(input_arg1 input_arg2 input_arg3)
```

**C implementation — source variants:** [extF80M_mul.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_mul.c&lang=en#line-47) · [extF80M_mul.c:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_mul.c&lang=en#line-58)

Source: [softfloat.h:296](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-296) · [LMX adapter: number.lm2:14692](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14692) · [extF80M_mul.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_mul.c&lang=en#line-47)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_60d73e88105d0653"></a>
## `extF80M_rem`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @extFloat80_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `const: @extFloat80_t` | Second numeric operand of the arithmetic or comparison operation. † |
| `arg3` | `@extFloat80_t` | Storage for the resulting floating-point value. † |

```c
void extF80M_rem ( const extFloat80_t * , const extFloat80_t * , extFloat80_t * )
```

**Native result:** `void`.

**Call shape [`extF80M_rem`](../number.lm2#L14721):**

```lm2
number\float\softfloat\extF80M_rem(input_arg1 input_arg2 input_arg3)
```

**C implementation — source variants:** [extF80M_rem.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_rem.c&lang=en#line-47) · [extF80M_rem.c:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_rem.c&lang=en#line-58)

Source: [softfloat.h:298](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-298) · [LMX adapter: number.lm2:14692](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14692) · [extF80M_rem.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_rem.c&lang=en#line-47)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_1002d6d4221d7474"></a>
## `extF80M_roundToInt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @extFloat80_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `uint_fast8_t` | Rounding mode applied to the conversion or rounding operation. † |
| `arg3` | `native_bool` | Whether an inexact result sets the floating-point inexact exception flag. † |
| `arg4` | `@extFloat80_t` | Storage for the resulting floating-point value. † |

```c
void extF80M_roundToInt ( const extFloat80_t * , uint_fast8_t , bool , extFloat80_t * )
```

**Native result:** `void`.

**Call shape [`extF80M_roundToInt`](../number.lm2#L14818):**

```lm2
number\float\softfloat\extF80M_roundToInt(input_arg1 input_arg2 input_arg3 input_arg4)
```

**C implementation — source variants:** [extF80M_roundToInt.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_roundToInt.c&lang=en#line-47) · [extF80M_roundToInt.c:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_roundToInt.c&lang=en#line-62)

Source: [softfloat.h:292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-292) · [LMX adapter: number.lm2:14808](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14808) · [extF80M_roundToInt.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_roundToInt.c&lang=en#line-47) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=en#line-88)

**Further reading:** [DevDocs: Numeric conversions (related C reference)](https://devdocs.io/c/language/conversion) · [Wikipedia: Rounding](https://en.wikipedia.org/wiki/Rounding) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_6e187ecc809b35af"></a>
## `extF80M_sqrt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @extFloat80_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `@extFloat80_t` | Storage for the resulting floating-point value. † |

```c
void extF80M_sqrt ( const extFloat80_t * , extFloat80_t * )
```

**Native result:** `void`.

**Call shape [`extF80M_sqrt`](../number.lm2#L14739):**

```lm2
number\float\softfloat\extF80M_sqrt(input_arg1 input_arg2)
```

**C implementation — source variants:** [extF80M_sqrt.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_sqrt.c&lang=en#line-46) · [extF80M_sqrt.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_sqrt.c&lang=en#line-55)

Source: [softfloat.h:299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-299) · [LMX adapter: number.lm2:14733](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14733) · [extF80M_sqrt.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_sqrt.c&lang=en#line-46)

**Further reading:** [DevDocs: sqrt (related C operation)](https://devdocs.io/c/numeric/math/sqrt) · [Wikipedia: Nth root](https://en.wikipedia.org/wiki/Nth_root) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_f4e8658ddc100e61"></a>
## `extF80M_sub`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @extFloat80_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `const: @extFloat80_t` | Second numeric operand of the arithmetic or comparison operation. † |
| `arg3` | `@extFloat80_t` | Storage for the resulting floating-point value. † |

```c
void extF80M_sub ( const extFloat80_t * , const extFloat80_t * , extFloat80_t * )
```

**Native result:** `void`.

**Call shape [`extF80M_sub`](../number.lm2#L14728):**

```lm2
number\float\softfloat\extF80M_sub(input_arg1 input_arg2 input_arg3)
```

**C implementation — source variants:** [extF80M_sub.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_sub.c&lang=en#line-45) · [extF80M_sub.c:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_sub.c&lang=en#line-86)

Source: [softfloat.h:295](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-295) · [LMX adapter: number.lm2:14692](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14692) · [extF80M_sub.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_sub.c&lang=en#line-45)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_0f856cf795768cc3"></a>
## `extF80M_to_f128M`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @extFloat80_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `@float128_t` | Storage for the resulting floating-point value. † |

```c
void extF80M_to_f128M ( const extFloat80_t * , float128_t * )
```

**Native result:** `void`.

**Call shape [`extF80M_to_f128M`](../number.lm2#L14750):**

```lm2
number\float\softfloat\extF80M_to_f128M(input_arg1 input_arg2)
```

**C implementation — source variants:** [extF80M_to_f128M.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_f128M.c&lang=en#line-46) · [extF80M_to_f128M.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_f128M.c&lang=en#line-55)

Source: [softfloat.h:290](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-290) · [LMX adapter: number.lm2:14744](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14744) · [extF80M_to_f128M.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_f128M.c&lang=en#line-46)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_fddd1b965fde99e8"></a>
## `extF80M_to_f16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @extFloat80_t` | First numeric operand or source value of the conversion. † |

**LMX result type:** `float16_t`.

```c
float16_t extF80M_to_f16 ( const extFloat80_t * )
```

**Native result:** `float16_t`.

**Call shape [`extF80M_to_f16`](../number.lm2#L15104):**

```lm2
number\float\softfloat\extF80M_to_f16(input_arg1)
```

**C implementation — source variants:** [extF80M_to_f16.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_f16.c&lang=en#line-46) · [extF80M_to_f16.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_f16.c&lang=en#line-55)

Source: [softfloat.h:287](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-287) · [LMX adapter: number.lm2:15099](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15099) · [extF80M_to_f16.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_f16.c&lang=en#line-46)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_f73e8cd9ef67150f"></a>
## `extF80M_to_f32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @extFloat80_t` | First numeric operand or source value of the conversion. † |

**LMX result type:** `float32_t`.

```c
float32_t extF80M_to_f32 ( const extFloat80_t * )
```

**Native result:** `float32_t`.

**Call shape [`extF80M_to_f32`](../number.lm2#L15113):**

```lm2
number\float\softfloat\extF80M_to_f32(input_arg1)
```

**C implementation — source variants:** [extF80M_to_f32.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_f32.c&lang=en#line-46) · [extF80M_to_f32.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_f32.c&lang=en#line-55)

Source: [softfloat.h:288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-288) · [LMX adapter: number.lm2:15108](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15108) · [extF80M_to_f32.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_f32.c&lang=en#line-46)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_f3a52bcc6461a1d6"></a>
## `extF80M_to_f64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @extFloat80_t` | First numeric operand or source value of the conversion. † |

**LMX result type:** `float64_t`.

```c
float64_t extF80M_to_f64 ( const extFloat80_t * )
```

**Native result:** `float64_t`.

**Call shape [`extF80M_to_f64`](../number.lm2#L15122):**

```lm2
number\float\softfloat\extF80M_to_f64(input_arg1)
```

**C implementation — source variants:** [extF80M_to_f64.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_f64.c&lang=en#line-46) · [extF80M_to_f64.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_f64.c&lang=en#line-55)

Source: [softfloat.h:289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-289) · [LMX adapter: number.lm2:15117](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15117) · [extF80M_to_f64.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_f64.c&lang=en#line-46)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_1f2b0b61dd1bb3d5"></a>
## `extF80M_to_i32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @extFloat80_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `uint_fast8_t` | Rounding mode applied to the conversion or rounding operation. † |
| `arg3` | `native_bool` | Whether an inexact result sets the floating-point inexact exception flag. † |

**LMX result type:** `int_fast32_t`.

```c
int_fast32_t extF80M_to_i32 ( const extFloat80_t * , uint_fast8_t , bool )
```

**Native result:** `int_fast32_t`.

**Call shape [`extF80M_to_i32`](../number.lm2#L14764):**

```lm2
number\float\softfloat\extF80M_to_i32(input_arg1 input_arg2 input_arg3)
```

**C implementation — source variants:** [extF80M_to_i32.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_i32.c&lang=en#line-47) · [extF80M_to_i32.c:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_i32.c&lang=en#line-58)

Source: [softfloat.h:281](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-281) · [LMX adapter: number.lm2:14755](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14755) · [extF80M_to_i32.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_i32.c&lang=en#line-47) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=en#line-88)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_479160f805fe7565"></a>
## `extF80M_to_i32_r_minMag`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @extFloat80_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `native_bool` | Whether an inexact result sets the floating-point inexact exception flag. † |

**LMX result type:** `int_fast32_t`.

```c
int_fast32_t extF80M_to_i32_r_minMag ( const extFloat80_t * , bool )
```

**Native result:** `int_fast32_t`.

**Call shape [`extF80M_to_i32_r_minMag`](../number.lm2#L14654):**

```lm2
number\float\softfloat\extF80M_to_i32_r_minMag(input_arg1 input_arg2)
```

**C implementation — source variants:** [extF80M_to_i32_r_minMag.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_i32_r_minMag.c&lang=en#line-46) · [extF80M_to_i32_r_minMag.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_i32_r_minMag.c&lang=en#line-55)

Source: [softfloat.h:285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-285) · [LMX adapter: number.lm2:14647](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14647) · [extF80M_to_i32_r_minMag.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_i32_r_minMag.c&lang=en#line-46) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=en#line-88)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_3494e5a8f4002ac5"></a>
## `extF80M_to_i64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @extFloat80_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `uint_fast8_t` | Rounding mode applied to the conversion or rounding operation. † |
| `arg3` | `native_bool` | Whether an inexact result sets the floating-point inexact exception flag. † |

**LMX result type:** `int_fast64_t`.

```c
int_fast64_t extF80M_to_i64 ( const extFloat80_t * , uint_fast8_t , bool )
```

**Native result:** `int_fast64_t`.

**Call shape [`extF80M_to_i64`](../number.lm2#L14777):**

```lm2
number\float\softfloat\extF80M_to_i64(input_arg1 input_arg2 input_arg3)
```

**C implementation — source variants:** [extF80M_to_i64.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_i64.c&lang=en#line-47) · [extF80M_to_i64.c:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_i64.c&lang=en#line-58)

Source: [softfloat.h:282](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-282) · [LMX adapter: number.lm2:14768](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14768) · [extF80M_to_i64.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_i64.c&lang=en#line-47) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=en#line-88)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_9fbbe1d1c470c333"></a>
## `extF80M_to_i64_r_minMag`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @extFloat80_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `native_bool` | Whether an inexact result sets the floating-point inexact exception flag. † |

**LMX result type:** `int_fast64_t`.

```c
int_fast64_t extF80M_to_i64_r_minMag ( const extFloat80_t * , bool )
```

**Native result:** `int_fast64_t`.

**Call shape [`extF80M_to_i64_r_minMag`](../number.lm2#L14665):**

```lm2
number\float\softfloat\extF80M_to_i64_r_minMag(input_arg1 input_arg2)
```

**C implementation — source variants:** [extF80M_to_i64_r_minMag.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_i64_r_minMag.c&lang=en#line-46) · [extF80M_to_i64_r_minMag.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_i64_r_minMag.c&lang=en#line-55)

Source: [softfloat.h:286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-286) · [LMX adapter: number.lm2:14658](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14658) · [extF80M_to_i64_r_minMag.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_i64_r_minMag.c&lang=en#line-46) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=en#line-88)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_dc14c34e1eedc9d0"></a>
## `extF80M_to_ui32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @extFloat80_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `uint_fast8_t` | Rounding mode applied to the conversion or rounding operation. † |
| `arg3` | `native_bool` | Whether an inexact result sets the floating-point inexact exception flag. † |

**LMX result type:** `uint_fast32_t`.

```c
uint_fast32_t extF80M_to_ui32 ( const extFloat80_t * , uint_fast8_t , bool )
```

**Native result:** `uint_fast32_t`.

**Call shape [`extF80M_to_ui32`](../number.lm2#L14790):**

```lm2
number\float\softfloat\extF80M_to_ui32(input_arg1 input_arg2 input_arg3)
```

**C implementation — source variants:** [extF80M_to_ui32.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_ui32.c&lang=en#line-47) · [extF80M_to_ui32.c:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_ui32.c&lang=en#line-58)

Source: [softfloat.h:279](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-279) · [LMX adapter: number.lm2:14781](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14781) · [extF80M_to_ui32.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_ui32.c&lang=en#line-47) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=en#line-88)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_f3bdf9cfce9935cb"></a>
## `extF80M_to_ui32_r_minMag`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @extFloat80_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `native_bool` | Whether an inexact result sets the floating-point inexact exception flag. † |

**LMX result type:** `uint_fast32_t`.

```c
uint_fast32_t extF80M_to_ui32_r_minMag ( const extFloat80_t * , bool )
```

**Native result:** `uint_fast32_t`.

**Call shape [`extF80M_to_ui32_r_minMag`](../number.lm2#L14676):**

```lm2
number\float\softfloat\extF80M_to_ui32_r_minMag(input_arg1 input_arg2)
```

**C implementation — source variants:** [extF80M_to_ui32_r_minMag.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_ui32_r_minMag.c&lang=en#line-46) · [extF80M_to_ui32_r_minMag.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_ui32_r_minMag.c&lang=en#line-55)

Source: [softfloat.h:283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-283) · [LMX adapter: number.lm2:14669](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14669) · [extF80M_to_ui32_r_minMag.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_ui32_r_minMag.c&lang=en#line-46) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=en#line-88)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_f610bb96bf8609d0"></a>
## `extF80M_to_ui64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @extFloat80_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `uint_fast8_t` | Rounding mode applied to the conversion or rounding operation. † |
| `arg3` | `native_bool` | Whether an inexact result sets the floating-point inexact exception flag. † |

**LMX result type:** `uint_fast64_t`.

```c
uint_fast64_t extF80M_to_ui64 ( const extFloat80_t * , uint_fast8_t , bool )
```

**Native result:** `uint_fast64_t`.

**Call shape [`extF80M_to_ui64`](../number.lm2#L14803):**

```lm2
number\float\softfloat\extF80M_to_ui64(input_arg1 input_arg2 input_arg3)
```

**C implementation — source variants:** [extF80M_to_ui64.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_ui64.c&lang=en#line-47) · [extF80M_to_ui64.c:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_ui64.c&lang=en#line-58)

Source: [softfloat.h:280](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-280) · [LMX adapter: number.lm2:14794](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14794) · [extF80M_to_ui64.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_ui64.c&lang=en#line-47) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=en#line-88)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_951a27482d72f6be"></a>
## `extF80M_to_ui64_r_minMag`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @extFloat80_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `native_bool` | Whether an inexact result sets the floating-point inexact exception flag. † |

**LMX result type:** `uint_fast64_t`.

```c
uint_fast64_t extF80M_to_ui64_r_minMag ( const extFloat80_t * , bool )
```

**Native result:** `uint_fast64_t`.

**Call shape [`extF80M_to_ui64_r_minMag`](../number.lm2#L14687):**

```lm2
number\float\softfloat\extF80M_to_ui64_r_minMag(input_arg1 input_arg2)
```

**C implementation — source variants:** [extF80M_to_ui64_r_minMag.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_ui64_r_minMag.c&lang=en#line-46) · [extF80M_to_ui64_r_minMag.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_ui64_r_minMag.c&lang=en#line-55)

Source: [softfloat.h:284](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-284) · [LMX adapter: number.lm2:14680](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14680) · [extF80M_to_ui64_r_minMag.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_ui64_r_minMag.c&lang=en#line-46) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=en#line-88)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_2c57de8a60a96b38"></a>
## `extF80_add`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `extFloat80_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `extFloat80_t` | Second numeric operand of the arithmetic or comparison operation. † |

**LMX result type:** `extFloat80_t`.

```c
extFloat80_t extF80_add ( extFloat80_t , extFloat80_t )
```

**Native result:** `extFloat80_t`.

**Call shape [`extF80_add`](../number.lm2#L13159):**

```lm2
number\float\softfloat\extF80_add(input_arg1 input_arg2)
```

<a id="worked-capi_2c57de8a60a96b38"></a>
**LMX example · `extF80_add`**

Collect the inputs of `extF80_add` in one method description.

```lm2
ReadExtF80Add:
    number\float\softfloat\extFloat80_t: inputExtFloat80T1
    number\float\softfloat\extFloat80_t: inputExtFloat80T2
    return: number\float\softfloat\extFloat80_t
    run:
        return: number\float\softfloat\extF80_add(inputExtFloat80T1 inputExtFloat80T2)
```

Calling `run` yields a `extFloat80_t` value that another method of the same input type can receive.

**C implementation:** [extF80_add.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_add.c&lang=en#line-43)

Source: [softfloat.h:265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-265) · [LMX adapter: number.lm2:13152](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13152) · [extF80_add.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_add.c&lang=en#line-43)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_02c7fee9df80acbe"></a>
## `extF80_div`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `extFloat80_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `extFloat80_t` | Second numeric operand of the arithmetic or comparison operation. † |

**LMX result type:** `extFloat80_t`.

```c
extFloat80_t extF80_div ( extFloat80_t , extFloat80_t )
```

**Native result:** `extFloat80_t`.

**Call shape [`extF80_div`](../number.lm2#L13165):**

```lm2
number\float\softfloat\extF80_div(input_arg1 input_arg2)
```

**C implementation:** [extF80_div.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_div.c&lang=en#line-44)

Source: [softfloat.h:268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-268) · [LMX adapter: number.lm2:13152](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13152) · [extF80_div.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_div.c&lang=en#line-44)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_4927f978f652b68d"></a>
## `extF80_eq`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `extFloat80_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `extFloat80_t` | Second numeric operand of the arithmetic or comparison operation. † |

**LMX result type:** `native_bool`.

```c
bool extF80_eq ( extFloat80_t , extFloat80_t )
```

**Native result:** `bool`.

**Call shape [`extF80_eq`](../number.lm2#L13194):**

```lm2
number\float\softfloat\extF80_eq(input_arg1 input_arg2)
```

**C implementation:** [extF80_eq.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_eq.c&lang=en#line-44)

Source: [softfloat.h:271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-271) · [LMX adapter: number.lm2:13187](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13187) · [extF80_eq.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_eq.c&lang=en#line-44)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_f2c93a4c8c3dc3b9"></a>
## `extF80_eq_signaling`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `extFloat80_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `extFloat80_t` | Second numeric operand of the arithmetic or comparison operation. † |

**LMX result type:** `native_bool`.

```c
bool extF80_eq_signaling ( extFloat80_t , extFloat80_t )
```

**Native result:** `bool`.

**Call shape [`extF80_eq_signaling`](../number.lm2#L13200):**

```lm2
number\float\softfloat\extF80_eq_signaling(input_arg1 input_arg2)
```

**C implementation:** [extF80_eq_signaling.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_eq_signaling.c&lang=en#line-43)

Source: [softfloat.h:274](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-274) · [LMX adapter: number.lm2:13187](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13187) · [extF80_eq_signaling.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_eq_signaling.c&lang=en#line-43)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_e7f3d13c0dab62a7"></a>
## `extF80_isSignalingNaN`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `extFloat80_t` | First numeric operand or source value of the conversion. † |

**LMX result type:** `native_bool`.

```c
bool extF80_isSignalingNaN ( extFloat80_t )
```

**Native result:** `bool`.

**Call shape [`extF80_isSignalingNaN`](../number.lm2#L13269):**

```lm2
number\float\softfloat\extF80_isSignalingNaN(input_arg1)
```

<a id="worked-capi_e7f3d13c0dab62a7"></a>
**LMX example · `extF80_isSignalingNaN`**

Record the answer from `extF80_isSignalingNaN` and count true results.

```lm2
int: matches := 0
native_bool: flag := number\float\softfloat\extF80_isSignalingNaN(inputExtFloat80T1)
if: flag
    matches += 1
```

After this call the count is 1 for true and 0 for false.

**C implementation:** [extF80_isSignalingNaN.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_isSignalingNaN.c&lang=en#line-43)

Source: [softfloat.h:277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-277) · [LMX adapter: number.lm2:13264](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13264) · [extF80_isSignalingNaN.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_isSignalingNaN.c&lang=en#line-43)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_2fb942029a90981d"></a>
## `extF80_le`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `extFloat80_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `extFloat80_t` | Second numeric operand of the arithmetic or comparison operation. † |

**LMX result type:** `native_bool`.

```c
bool extF80_le ( extFloat80_t , extFloat80_t )
```

**Native result:** `bool`.

**Call shape [`extF80_le`](../number.lm2#L13206):**

```lm2
number\float\softfloat\extF80_le(input_arg1 input_arg2)
```

**C implementation:** [extF80_le.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_le.c&lang=en#line-44)

Source: [softfloat.h:272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-272) · [LMX adapter: number.lm2:13187](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13187) · [extF80_le.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_le.c&lang=en#line-44)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_1bf2f94eeb71d1c3"></a>
## `extF80_le_quiet`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `extFloat80_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `extFloat80_t` | Second numeric operand of the arithmetic or comparison operation. † |

**LMX result type:** `native_bool`.

```c
bool extF80_le_quiet ( extFloat80_t , extFloat80_t )
```

**Native result:** `bool`.

**Call shape [`extF80_le_quiet`](../number.lm2#L13212):**

```lm2
number\float\softfloat\extF80_le_quiet(input_arg1 input_arg2)
```

**C implementation:** [extF80_le_quiet.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_le_quiet.c&lang=en#line-44)

Source: [softfloat.h:275](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-275) · [LMX adapter: number.lm2:13187](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13187) · [extF80_le_quiet.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_le_quiet.c&lang=en#line-44)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_d67e2002221dfbe5"></a>
## `extF80_lt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `extFloat80_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `extFloat80_t` | Second numeric operand of the arithmetic or comparison operation. † |

**LMX result type:** `native_bool`.

```c
bool extF80_lt ( extFloat80_t , extFloat80_t )
```

**Native result:** `bool`.

**Call shape [`extF80_lt`](../number.lm2#L13218):**

```lm2
number\float\softfloat\extF80_lt(input_arg1 input_arg2)
```

**C implementation:** [extF80_lt.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_lt.c&lang=en#line-44)

Source: [softfloat.h:273](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-273) · [LMX adapter: number.lm2:13187](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13187) · [extF80_lt.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_lt.c&lang=en#line-44)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_938ef553ab52c13d"></a>
## `extF80_lt_quiet`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `extFloat80_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `extFloat80_t` | Second numeric operand of the arithmetic or comparison operation. † |

**LMX result type:** `native_bool`.

```c
bool extF80_lt_quiet ( extFloat80_t , extFloat80_t )
```

**Native result:** `bool`.

**Call shape [`extF80_lt_quiet`](../number.lm2#L13224):**

```lm2
number\float\softfloat\extF80_lt_quiet(input_arg1 input_arg2)
```

**C implementation:** [extF80_lt_quiet.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_lt_quiet.c&lang=en#line-44)

Source: [softfloat.h:276](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-276) · [LMX adapter: number.lm2:13187](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13187) · [extF80_lt_quiet.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_lt_quiet.c&lang=en#line-44)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_bbdda61bdb64d6aa"></a>
## `extF80_mul`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `extFloat80_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `extFloat80_t` | Second numeric operand of the arithmetic or comparison operation. † |

**LMX result type:** `extFloat80_t`.

```c
extFloat80_t extF80_mul ( extFloat80_t , extFloat80_t )
```

**Native result:** `extFloat80_t`.

**Call shape [`extF80_mul`](../number.lm2#L13171):**

```lm2
number\float\softfloat\extF80_mul(input_arg1 input_arg2)
```

**C implementation:** [extF80_mul.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_mul.c&lang=en#line-44)

Source: [softfloat.h:267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-267) · [LMX adapter: number.lm2:13152](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13152) · [extF80_mul.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_mul.c&lang=en#line-44)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_32b5b9b54c923e1c"></a>
## `extF80_rem`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `extFloat80_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `extFloat80_t` | Second numeric operand of the arithmetic or comparison operation. † |

**LMX result type:** `extFloat80_t`.

```c
extFloat80_t extF80_rem ( extFloat80_t , extFloat80_t )
```

**Native result:** `extFloat80_t`.

**Call shape [`extF80_rem`](../number.lm2#L13177):**

```lm2
number\float\softfloat\extF80_rem(input_arg1 input_arg2)
```

**C implementation:** [extF80_rem.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_rem.c&lang=en#line-44)

Source: [softfloat.h:269](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-269) · [LMX adapter: number.lm2:13152](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13152) · [extF80_rem.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_rem.c&lang=en#line-44)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_9b12329295901522"></a>
## `extF80_roundToInt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `extFloat80_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `uint_fast8_t` | Rounding mode applied to the conversion or rounding operation. † |
| `arg3` | `native_bool` | Whether an inexact result sets the floating-point inexact exception flag. † |

**LMX result type:** `extFloat80_t`.

```c
extFloat80_t extF80_roundToInt ( extFloat80_t , uint_fast8_t , bool )
```

**Native result:** `extFloat80_t`.

**Call shape [`extF80_roundToInt`](../number.lm2#L14036):**

```lm2
number\float\softfloat\extF80_roundToInt(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [extF80_roundToInt.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_roundToInt.c&lang=en#line-45)

Source: [softfloat.h:264](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-264) · [LMX adapter: number.lm2:14027](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14027) · [extF80_roundToInt.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_roundToInt.c&lang=en#line-45) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=en#line-88)

**Further reading:** [DevDocs: Numeric conversions (related C reference)](https://devdocs.io/c/language/conversion) · [Wikipedia: Rounding](https://en.wikipedia.org/wiki/Rounding) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_60b84e9cfac9b587"></a>
## `extF80_sqrt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `extFloat80_t` | First numeric operand or source value of the conversion. † |

**LMX result type:** `extFloat80_t`.

```c
extFloat80_t extF80_sqrt ( extFloat80_t )
```

**Native result:** `extFloat80_t`.

**Call shape [`extF80_sqrt`](../number.lm2#L13148):**

```lm2
number\float\softfloat\extF80_sqrt(input_arg1)
```

**C implementation:** [extF80_sqrt.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_sqrt.c&lang=en#line-44)

Source: [softfloat.h:270](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-270) · [LMX adapter: number.lm2:13143](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13143) · [extF80_sqrt.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_sqrt.c&lang=en#line-44)

**Further reading:** [DevDocs: sqrt (related C operation)](https://devdocs.io/c/numeric/math/sqrt) · [Wikipedia: Nth root](https://en.wikipedia.org/wiki/Nth_root) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_e45a72ced8c7af0f"></a>
## `extF80_sub`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `extFloat80_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `extFloat80_t` | Second numeric operand of the arithmetic or comparison operation. † |

**LMX result type:** `extFloat80_t`.

```c
extFloat80_t extF80_sub ( extFloat80_t , extFloat80_t )
```

**Native result:** `extFloat80_t`.

**Call shape [`extF80_sub`](../number.lm2#L13183):**

```lm2
number\float\softfloat\extF80_sub(input_arg1 input_arg2)
```

**C implementation:** [extF80_sub.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_sub.c&lang=en#line-43)

Source: [softfloat.h:266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-266) · [LMX adapter: number.lm2:13152](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13152) · [extF80_sub.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_sub.c&lang=en#line-43)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_7e3c8db0562c27d1"></a>
## `extF80_to_f128`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `extFloat80_t` | First numeric operand or source value of the conversion. † |

**LMX result type:** `float128_t`.

```c
float128_t extF80_to_f128 ( extFloat80_t )
```

**Native result:** `float128_t`.

**Call shape [`extF80_to_f128`](../number.lm2#L13233):**

```lm2
number\float\softfloat\extF80_to_f128(input_arg1)
```

**C implementation:** [extF80_to_f128.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_f128.c&lang=en#line-44)

Source: [softfloat.h:263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-263) · [LMX adapter: number.lm2:13228](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13228) · [extF80_to_f128.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_f128.c&lang=en#line-44)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_ee6225fb6690d562"></a>
## `extF80_to_f16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `extFloat80_t` | First numeric operand or source value of the conversion. † |

**LMX result type:** `float16_t`.

```c
float16_t extF80_to_f16 ( extFloat80_t )
```

**Native result:** `float16_t`.

**Call shape [`extF80_to_f16`](../number.lm2#L13242):**

```lm2
number\float\softfloat\extF80_to_f16(input_arg1)
```

<a id="worked-capi_ee6225fb6690d562"></a>
**LMX example · `extF80_to_f16`**

Collect the inputs of `extF80_to_f16` in one method description.

```lm2
ReadExtF80ToF16:
    number\float\softfloat\extFloat80_t: inputExtFloat80T1
    return: number\float\softfloat\float16_t
    run:
        return: number\float\softfloat\extF80_to_f16(inputExtFloat80T1)
```

Calling `run` yields a `float16_t` value that another method of the same input type can receive.

**C implementation:** [extF80_to_f16.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_f16.c&lang=en#line-44)

Source: [softfloat.h:260](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-260) · [LMX adapter: number.lm2:13237](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13237) · [extF80_to_f16.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_f16.c&lang=en#line-44)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_74c51d8a56a4db89"></a>
## `extF80_to_f32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `extFloat80_t` | First numeric operand or source value of the conversion. † |

**LMX result type:** `float32_t`.

```c
float32_t extF80_to_f32 ( extFloat80_t )
```

**Native result:** `float32_t`.

**Call shape [`extF80_to_f32`](../number.lm2#L13251):**

```lm2
number\float\softfloat\extF80_to_f32(input_arg1)
```

**C implementation:** [extF80_to_f32.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_f32.c&lang=en#line-44)

Source: [softfloat.h:261](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-261) · [LMX adapter: number.lm2:13246](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13246) · [extF80_to_f32.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_f32.c&lang=en#line-44)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_b34b4a89521e94b1"></a>
## `extF80_to_f64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `extFloat80_t` | First numeric operand or source value of the conversion. † |

**LMX result type:** `float64_t`.

```c
float64_t extF80_to_f64 ( extFloat80_t )
```

**Native result:** `float64_t`.

**Call shape [`extF80_to_f64`](../number.lm2#L13260):**

```lm2
number\float\softfloat\extF80_to_f64(input_arg1)
```

**C implementation:** [extF80_to_f64.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_f64.c&lang=en#line-44)

Source: [softfloat.h:262](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-262) · [LMX adapter: number.lm2:13255](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13255) · [extF80_to_f64.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_f64.c&lang=en#line-44)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_7e49cbd5044ea73e"></a>
## `extF80_to_i32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `extFloat80_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `uint_fast8_t` | Rounding mode applied to the conversion or rounding operation. † |
| `arg3` | `native_bool` | Whether an inexact result sets the floating-point inexact exception flag. † |

**LMX result type:** `int_fast32_t`.

```c
int_fast32_t extF80_to_i32 ( extFloat80_t , uint_fast8_t , bool )
```

**Native result:** `int_fast32_t`.

**Call shape [`extF80_to_i32`](../number.lm2#L14049):**

```lm2
number\float\softfloat\extF80_to_i32(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [extF80_to_i32.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_i32.c&lang=en#line-45)

Source: [softfloat.h:254](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-254) · [LMX adapter: number.lm2:14040](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14040) · [extF80_to_i32.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_i32.c&lang=en#line-45) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=en#line-88)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_9f9363ccebc9918d"></a>
## `extF80_to_i32_r_minMag`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `extFloat80_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `native_bool` | Whether an inexact result sets the floating-point inexact exception flag. † |

**LMX result type:** `int_fast32_t`.

```c
int_fast32_t extF80_to_i32_r_minMag ( extFloat80_t , bool )
```

**Native result:** `int_fast32_t`.

**Call shape [`extF80_to_i32_r_minMag`](../number.lm2#L13989):**

```lm2
number\float\softfloat\extF80_to_i32_r_minMag(input_arg1 input_arg2)
```

**C implementation:** [extF80_to_i32_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_i32_r_minMag.c&lang=en#line-44)

Source: [softfloat.h:258](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-258) · [LMX adapter: number.lm2:13982](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13982) · [extF80_to_i32_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_i32_r_minMag.c&lang=en#line-44) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=en#line-88)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_4af99881e5570623"></a>
## `extF80_to_i64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `extFloat80_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `uint_fast8_t` | Rounding mode applied to the conversion or rounding operation. † |
| `arg3` | `native_bool` | Whether an inexact result sets the floating-point inexact exception flag. † |

**LMX result type:** `int_fast64_t`.

```c
int_fast64_t extF80_to_i64 ( extFloat80_t , uint_fast8_t , bool )
```

**Native result:** `int_fast64_t`.

**Call shape [`extF80_to_i64`](../number.lm2#L14062):**

```lm2
number\float\softfloat\extF80_to_i64(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [extF80_to_i64.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_i64.c&lang=en#line-45)

Source: [softfloat.h:255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-255) · [LMX adapter: number.lm2:14053](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14053) · [extF80_to_i64.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_i64.c&lang=en#line-45) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=en#line-88)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_55a2c4313a72ae71"></a>
## `extF80_to_i64_r_minMag`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `extFloat80_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `native_bool` | Whether an inexact result sets the floating-point inexact exception flag. † |

**LMX result type:** `int_fast64_t`.

```c
int_fast64_t extF80_to_i64_r_minMag ( extFloat80_t , bool )
```

**Native result:** `int_fast64_t`.

**Call shape [`extF80_to_i64_r_minMag`](../number.lm2#L14000):**

```lm2
number\float\softfloat\extF80_to_i64_r_minMag(input_arg1 input_arg2)
```

**C implementation:** [extF80_to_i64_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_i64_r_minMag.c&lang=en#line-44)

Source: [softfloat.h:259](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-259) · [LMX adapter: number.lm2:13993](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13993) · [extF80_to_i64_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_i64_r_minMag.c&lang=en#line-44) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=en#line-88)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_7be9f46360556049"></a>
## `extF80_to_ui32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `extFloat80_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `uint_fast8_t` | Rounding mode applied to the conversion or rounding operation. † |
| `arg3` | `native_bool` | Whether an inexact result sets the floating-point inexact exception flag. † |

**LMX result type:** `uint_fast32_t`.

```c
uint_fast32_t extF80_to_ui32 ( extFloat80_t , uint_fast8_t , bool )
```

**Native result:** `uint_fast32_t`.

**Call shape [`extF80_to_ui32`](../number.lm2#L14075):**

```lm2
number\float\softfloat\extF80_to_ui32(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [extF80_to_ui32.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_ui32.c&lang=en#line-45)

Source: [softfloat.h:252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-252) · [LMX adapter: number.lm2:14066](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14066) · [extF80_to_ui32.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_ui32.c&lang=en#line-45) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=en#line-88)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_9dcfba27417bd69a"></a>
## `extF80_to_ui32_r_minMag`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `extFloat80_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `native_bool` | Whether an inexact result sets the floating-point inexact exception flag. † |

**LMX result type:** `uint_fast32_t`.

```c
uint_fast32_t extF80_to_ui32_r_minMag ( extFloat80_t , bool )
```

**Native result:** `uint_fast32_t`.

**Call shape [`extF80_to_ui32_r_minMag`](../number.lm2#L14011):**

```lm2
number\float\softfloat\extF80_to_ui32_r_minMag(input_arg1 input_arg2)
```

**C implementation:** [extF80_to_ui32_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_ui32_r_minMag.c&lang=en#line-44)

Source: [softfloat.h:256](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-256) · [LMX adapter: number.lm2:14004](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14004) · [extF80_to_ui32_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_ui32_r_minMag.c&lang=en#line-44) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=en#line-88)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_5c42ca9c97b4b34e"></a>
## `extF80_to_ui64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `extFloat80_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `uint_fast8_t` | Rounding mode applied to the conversion or rounding operation. † |
| `arg3` | `native_bool` | Whether an inexact result sets the floating-point inexact exception flag. † |

**LMX result type:** `uint_fast64_t`.

```c
uint_fast64_t extF80_to_ui64 ( extFloat80_t , uint_fast8_t , bool )
```

**Native result:** `uint_fast64_t`.

**Call shape [`extF80_to_ui64`](../number.lm2#L14088):**

```lm2
number\float\softfloat\extF80_to_ui64(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [extF80_to_ui64.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_ui64.c&lang=en#line-45)

Source: [softfloat.h:253](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-253) · [LMX adapter: number.lm2:14079](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14079) · [extF80_to_ui64.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_ui64.c&lang=en#line-45) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=en#line-88)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_444b15c67f4f881e"></a>
## `extF80_to_ui64_r_minMag`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `extFloat80_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `native_bool` | Whether an inexact result sets the floating-point inexact exception flag. † |

**LMX result type:** `uint_fast64_t`.

```c
uint_fast64_t extF80_to_ui64_r_minMag ( extFloat80_t , bool )
```

**Native result:** `uint_fast64_t`.

**Call shape [`extF80_to_ui64_r_minMag`](../number.lm2#L14022):**

```lm2
number\float\softfloat\extF80_to_ui64_r_minMag(input_arg1 input_arg2)
```

**C implementation:** [extF80_to_ui64_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_ui64_r_minMag.c&lang=en#line-44)

Source: [softfloat.h:257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-257) · [LMX adapter: number.lm2:14015](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14015) · [extF80_to_ui64_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_ui64_r_minMag.c&lang=en#line-44) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=en#line-88)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_4a5d22ceae5fac7e"></a>
## `f128M_add`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @float128_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `const: @float128_t` | Second numeric operand of the arithmetic or comparison operation. † |
| `arg3` | `@float128_t` | Storage for the resulting floating-point value. † |

```c
void f128M_add ( const float128_t * , const float128_t * , float128_t * )
```

**Native result:** `void`.

**Call shape [`f128M_add`](../number.lm2#L14891):**

```lm2
number\float\softfloat\f128M_add(input_arg1 input_arg2 input_arg3)
```

**C implementation — source variants:** [f128M_add.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_add.c&lang=en#line-46) · [f128M_add.c:84](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_add.c&lang=en#line-84)

Source: [softfloat.h:353](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-353) · [LMX adapter: number.lm2:14883](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14883) · [f128M_add.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_add.c&lang=en#line-46)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_27187426189e1c3d"></a>
## `f128M_div`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @float128_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `const: @float128_t` | Second numeric operand of the arithmetic or comparison operation. † |
| `arg3` | `@float128_t` | Storage for the resulting floating-point value. † |

```c
void f128M_div ( const float128_t * , const float128_t * , float128_t * )
```

**Native result:** `void`.

**Call shape [`f128M_div`](../number.lm2#L14898):**

```lm2
number\float\softfloat\f128M_div(input_arg1 input_arg2 input_arg3)
```

**C implementation — source variants:** [f128M_div.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_div.c&lang=en#line-47) · [f128M_div.c:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_div.c&lang=en#line-57)

Source: [softfloat.h:360](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-360) · [LMX adapter: number.lm2:14883](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14883) · [f128M_div.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_div.c&lang=en#line-47)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_367e49654803618c"></a>
## `f128M_eq`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @float128_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `const: @float128_t` | Second numeric operand of the arithmetic or comparison operation. † |

**LMX result type:** `native_bool`.

```c
bool f128M_eq ( const float128_t * , const float128_t * )
```

**Native result:** `bool`.

**Call shape [`f128M_eq`](../number.lm2#L15143):**

```lm2
number\float\softfloat\f128M_eq(input_arg1 input_arg2)
```

**C implementation — source variants:** [f128M_eq.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_eq.c&lang=en#line-46) · [f128M_eq.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_eq.c&lang=en#line-55)

Source: [softfloat.h:363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-363) · [LMX adapter: number.lm2:15136](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15136) · [f128M_eq.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_eq.c&lang=en#line-46)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_9ffe5a187fec92f8"></a>
## `f128M_eq_signaling`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @float128_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `const: @float128_t` | Second numeric operand of the arithmetic or comparison operation. † |

**LMX result type:** `native_bool`.

```c
bool f128M_eq_signaling ( const float128_t * , const float128_t * )
```

**Native result:** `bool`.

**Call shape [`f128M_eq_signaling`](../number.lm2#L15149):**

```lm2
number\float\softfloat\f128M_eq_signaling(input_arg1 input_arg2)
```

**C implementation — source variants:** [f128M_eq_signaling.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_eq_signaling.c&lang=en#line-46) · [f128M_eq_signaling.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_eq_signaling.c&lang=en#line-55)

Source: [softfloat.h:366](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-366) · [LMX adapter: number.lm2:15136](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15136) · [f128M_eq_signaling.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_eq_signaling.c&lang=en#line-46)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_5e30659d2e11738f"></a>
## `f128M_isSignalingNaN`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @float128_t` | First numeric operand or source value of the conversion. † |

**LMX result type:** `native_bool`.

```c
bool f128M_isSignalingNaN ( const float128_t * )
```

**Native result:** `bool`.

**Call shape [`f128M_isSignalingNaN`](../number.lm2#L15209):**

```lm2
number\float\softfloat\f128M_isSignalingNaN(input_arg1)
```

**C implementation:** [f128M_isSignalingNaN.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2F8086-SSE%2Ff128M_isSignalingNaN.c&lang=en#line-45)

Source: [softfloat.h:369](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-369) · [LMX adapter: number.lm2:15204](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15204) · [f128M_isSignalingNaN.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2F8086-SSE%2Ff128M_isSignalingNaN.c&lang=en#line-45)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_16e05efc015b3bbf"></a>
## `f128M_le`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @float128_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `const: @float128_t` | Second numeric operand of the arithmetic or comparison operation. † |

**LMX result type:** `native_bool`.

```c
bool f128M_le ( const float128_t * , const float128_t * )
```

**Native result:** `bool`.

**Call shape [`f128M_le`](../number.lm2#L15155):**

```lm2
number\float\softfloat\f128M_le(input_arg1 input_arg2)
```

**C implementation — source variants:** [f128M_le.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_le.c&lang=en#line-45) · [f128M_le.c:54](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_le.c&lang=en#line-54)

Source: [softfloat.h:364](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-364) · [LMX adapter: number.lm2:15136](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15136) · [f128M_le.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_le.c&lang=en#line-45)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_78b28f0b8494876f"></a>
## `f128M_le_quiet`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @float128_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `const: @float128_t` | Second numeric operand of the arithmetic or comparison operation. † |

**LMX result type:** `native_bool`.

```c
bool f128M_le_quiet ( const float128_t * , const float128_t * )
```

**Native result:** `bool`.

**Call shape [`f128M_le_quiet`](../number.lm2#L15161):**

```lm2
number\float\softfloat\f128M_le_quiet(input_arg1 input_arg2)
```

**C implementation — source variants:** [f128M_le_quiet.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_le_quiet.c&lang=en#line-46) · [f128M_le_quiet.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_le_quiet.c&lang=en#line-55)

Source: [softfloat.h:367](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-367) · [LMX adapter: number.lm2:15136](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15136) · [f128M_le_quiet.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_le_quiet.c&lang=en#line-46)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_75a53630764a7267"></a>
## `f128M_lt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @float128_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `const: @float128_t` | Second numeric operand of the arithmetic or comparison operation. † |

**LMX result type:** `native_bool`.

```c
bool f128M_lt ( const float128_t * , const float128_t * )
```

**Native result:** `bool`.

**Call shape [`f128M_lt`](../number.lm2#L15167):**

```lm2
number\float\softfloat\f128M_lt(input_arg1 input_arg2)
```

**C implementation — source variants:** [f128M_lt.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_lt.c&lang=en#line-45) · [f128M_lt.c:54](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_lt.c&lang=en#line-54)

Source: [softfloat.h:365](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-365) · [LMX adapter: number.lm2:15136](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15136) · [f128M_lt.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_lt.c&lang=en#line-45)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_1165404494c28f93"></a>
## `f128M_lt_quiet`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @float128_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `const: @float128_t` | Second numeric operand of the arithmetic or comparison operation. † |

**LMX result type:** `native_bool`.

```c
bool f128M_lt_quiet ( const float128_t * , const float128_t * )
```

**Native result:** `bool`.

**Call shape [`f128M_lt_quiet`](../number.lm2#L15173):**

```lm2
number\float\softfloat\f128M_lt_quiet(input_arg1 input_arg2)
```

**C implementation — source variants:** [f128M_lt_quiet.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_lt_quiet.c&lang=en#line-46) · [f128M_lt_quiet.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_lt_quiet.c&lang=en#line-55)

Source: [softfloat.h:368](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-368) · [LMX adapter: number.lm2:15136](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15136) · [f128M_lt_quiet.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_lt_quiet.c&lang=en#line-46)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_388180e5480360b7"></a>
## `f128M_mul`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @float128_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `const: @float128_t` | Second numeric operand of the arithmetic or comparison operation. † |
| `arg3` | `@float128_t` | Storage for the resulting floating-point value. † |

```c
void f128M_mul ( const float128_t * , const float128_t * , float128_t * )
```

**Native result:** `void`.

**Call shape [`f128M_mul`](../number.lm2#L14905):**

```lm2
number\float\softfloat\f128M_mul(input_arg1 input_arg2 input_arg3)
```

**C implementation — source variants:** [f128M_mul.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_mul.c&lang=en#line-47) · [f128M_mul.c:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_mul.c&lang=en#line-57)

Source: [softfloat.h:355](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-355) · [LMX adapter: number.lm2:14883](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14883) · [f128M_mul.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_mul.c&lang=en#line-47)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_64d66187fe2ef2b8"></a>
## `f128M_mulAdd`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @float128_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `const: @float128_t` | Second numeric operand of the arithmetic or comparison operation. † |
| `arg3` | `const: @float128_t` | Addend of the fused multiply-add operation. † |
| `arg4` | `@float128_t` | Storage for the resulting floating-point value. † |

```c
void f128M_mulAdd ( const float128_t * , const float128_t * , const float128_t * , float128_t * )
```

**Native result:** `void`.

**Call shape [`f128M_mulAdd`](../number.lm2#L14878):**

```lm2
number\float\softfloat\f128M_mulAdd(input_arg1 input_arg2 input_arg3 input_arg4)
```

**C implementation — source variants:** [f128M_mulAdd.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_mulAdd.c&lang=en#line-45) · [f128M_mulAdd.c:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_mulAdd.c&lang=en#line-73)

Source: [softfloat.h:357](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-357) · [LMX adapter: number.lm2:14868](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14868) · [f128M_mulAdd.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_mulAdd.c&lang=en#line-45)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_cd5109b49ce58b90"></a>
## `f128M_rem`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @float128_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `const: @float128_t` | Second numeric operand of the arithmetic or comparison operation. † |
| `arg3` | `@float128_t` | Storage for the resulting floating-point value. † |

```c
void f128M_rem ( const float128_t * , const float128_t * , float128_t * )
```

**Native result:** `void`.

**Call shape [`f128M_rem`](../number.lm2#L14912):**

```lm2
number\float\softfloat\f128M_rem(input_arg1 input_arg2 input_arg3)
```

**C implementation — source variants:** [f128M_rem.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_rem.c&lang=en#line-47) · [f128M_rem.c:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_rem.c&lang=en#line-57)

Source: [softfloat.h:361](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-361) · [LMX adapter: number.lm2:14883](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14883) · [f128M_rem.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_rem.c&lang=en#line-47)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_cf3c9892d0592494"></a>
## `f128M_roundToInt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @float128_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `uint_fast8_t` | Rounding mode applied to the conversion or rounding operation. † |
| `arg3` | `native_bool` | Whether an inexact result sets the floating-point inexact exception flag. † |
| `arg4` | `@float128_t` | Storage for the resulting floating-point value. † |

```c
void f128M_roundToInt ( const float128_t * , uint_fast8_t , bool , float128_t * )
```

**Native result:** `void`.

**Call shape [`f128M_roundToInt`](../number.lm2#L15009):**

```lm2
number\float\softfloat\f128M_roundToInt(input_arg1 input_arg2 input_arg3 input_arg4)
```

**C implementation — source variants:** [f128M_roundToInt.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_roundToInt.c&lang=en#line-47) · [f128M_roundToInt.c:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_roundToInt.c&lang=en#line-62)

Source: [softfloat.h:352](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-352) · [LMX adapter: number.lm2:14999](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14999) · [f128M_roundToInt.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_roundToInt.c&lang=en#line-47) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=en#line-88)

**Further reading:** [DevDocs: Numeric conversions (related C reference)](https://devdocs.io/c/language/conversion) · [Wikipedia: Rounding](https://en.wikipedia.org/wiki/Rounding) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_c9458016fc81db43"></a>
## `f128M_sqrt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @float128_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `@float128_t` | Storage for the resulting floating-point value. † |

```c
void f128M_sqrt ( const float128_t * , float128_t * )
```

**Native result:** `void`.

**Call shape [`f128M_sqrt`](../number.lm2#L14941):**

```lm2
number\float\softfloat\f128M_sqrt(input_arg1 input_arg2)
```

**C implementation — source variants:** [f128M_sqrt.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_sqrt.c&lang=en#line-46) · [f128M_sqrt.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_sqrt.c&lang=en#line-55)

Source: [softfloat.h:362](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-362) · [LMX adapter: number.lm2:14935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14935) · [f128M_sqrt.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_sqrt.c&lang=en#line-46)

**Further reading:** [DevDocs: sqrt (related C operation)](https://devdocs.io/c/numeric/math/sqrt) · [Wikipedia: Nth root](https://en.wikipedia.org/wiki/Nth_root) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_2e028c130dffa245"></a>
## `f128M_sub`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @float128_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `const: @float128_t` | Second numeric operand of the arithmetic or comparison operation. † |
| `arg3` | `@float128_t` | Storage for the resulting floating-point value. † |

```c
void f128M_sub ( const float128_t * , const float128_t * , float128_t * )
```

**Native result:** `void`.

**Call shape [`f128M_sub`](../number.lm2#L14919):**

```lm2
number\float\softfloat\f128M_sub(input_arg1 input_arg2 input_arg3)
```

**C implementation — source variants:** [f128M_sub.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_sub.c&lang=en#line-46) · [f128M_sub.c:84](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_sub.c&lang=en#line-84)

Source: [softfloat.h:354](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-354) · [LMX adapter: number.lm2:14883](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14883) · [f128M_sub.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_sub.c&lang=en#line-46)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_e4dce6287b99599c"></a>
## `f128M_to_extF80M`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @float128_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `@extFloat80_t` | Storage for the resulting floating-point value. † |

```c
void f128M_to_extF80M ( const float128_t * , extFloat80_t * )
```

**Native result:** `void`.

**Call shape [`f128M_to_extF80M`](../number.lm2#L14930):**

```lm2
number\float\softfloat\f128M_to_extF80M(input_arg1 input_arg2)
```

**C implementation — source variants:** [f128M_to_extF80M.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_extF80M.c&lang=en#line-46) · [f128M_to_extF80M.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_extF80M.c&lang=en#line-55)

Source: [softfloat.h:351](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-351) · [LMX adapter: number.lm2:14924](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14924) · [f128M_to_extF80M.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_extF80M.c&lang=en#line-46)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_fe112ec86e2f1854"></a>
## `f128M_to_f16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @float128_t` | First numeric operand or source value of the conversion. † |

**LMX result type:** `float16_t`.

```c
float16_t f128M_to_f16 ( const float128_t * )
```

**Native result:** `float16_t`.

**Call shape [`f128M_to_f16`](../number.lm2#L15182):**

```lm2
number\float\softfloat\f128M_to_f16(input_arg1)
```

**C implementation — source variants:** [f128M_to_f16.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_f16.c&lang=en#line-46) · [f128M_to_f16.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_f16.c&lang=en#line-55)

Source: [softfloat.h:348](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-348) · [LMX adapter: number.lm2:15177](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15177) · [f128M_to_f16.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_f16.c&lang=en#line-46)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_63eb14305637199b"></a>
## `f128M_to_f32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @float128_t` | First numeric operand or source value of the conversion. † |

**LMX result type:** `float32_t`.

```c
float32_t f128M_to_f32 ( const float128_t * )
```

**Native result:** `float32_t`.

**Call shape [`f128M_to_f32`](../number.lm2#L15191):**

```lm2
number\float\softfloat\f128M_to_f32(input_arg1)
```

**C implementation — source variants:** [f128M_to_f32.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_f32.c&lang=en#line-46) · [f128M_to_f32.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_f32.c&lang=en#line-55)

Source: [softfloat.h:349](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-349) · [LMX adapter: number.lm2:15186](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15186) · [f128M_to_f32.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_f32.c&lang=en#line-46)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_615a7a184f1fcd3c"></a>
## `f128M_to_f64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @float128_t` | First numeric operand or source value of the conversion. † |

**LMX result type:** `float64_t`.

```c
float64_t f128M_to_f64 ( const float128_t * )
```

**Native result:** `float64_t`.

**Call shape [`f128M_to_f64`](../number.lm2#L15200):**

```lm2
number\float\softfloat\f128M_to_f64(input_arg1)
```

**C implementation — source variants:** [f128M_to_f64.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_f64.c&lang=en#line-46) · [f128M_to_f64.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_f64.c&lang=en#line-55)

Source: [softfloat.h:350](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-350) · [LMX adapter: number.lm2:15195](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15195) · [f128M_to_f64.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_f64.c&lang=en#line-46)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_b40a4221f0c1f748"></a>
## `f128M_to_i32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @float128_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `uint_fast8_t` | Rounding mode applied to the conversion or rounding operation. † |
| `arg3` | `native_bool` | Whether an inexact result sets the floating-point inexact exception flag. † |

**LMX result type:** `int_fast32_t`.

```c
int_fast32_t f128M_to_i32 ( const float128_t * , uint_fast8_t , bool )
```

**Native result:** `int_fast32_t`.

**Call shape [`f128M_to_i32`](../number.lm2#L14955):**

```lm2
number\float\softfloat\f128M_to_i32(input_arg1 input_arg2 input_arg3)
```

**C implementation — source variants:** [f128M_to_i32.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_i32.c&lang=en#line-47) · [f128M_to_i32.c:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_i32.c&lang=en#line-57)

Source: [softfloat.h:342](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-342) · [LMX adapter: number.lm2:14946](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14946) · [f128M_to_i32.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_i32.c&lang=en#line-47) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=en#line-88)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_56869a0fb2313354"></a>
## `f128M_to_i32_r_minMag`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @float128_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `native_bool` | Whether an inexact result sets the floating-point inexact exception flag. † |

**LMX result type:** `int_fast32_t`.

```c
int_fast32_t f128M_to_i32_r_minMag ( const float128_t * , bool )
```

**Native result:** `int_fast32_t`.

**Call shape [`f128M_to_i32_r_minMag`](../number.lm2#L14830):**

```lm2
number\float\softfloat\f128M_to_i32_r_minMag(input_arg1 input_arg2)
```

**C implementation — source variants:** [f128M_to_i32_r_minMag.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_i32_r_minMag.c&lang=en#line-46) · [f128M_to_i32_r_minMag.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_i32_r_minMag.c&lang=en#line-55)

Source: [softfloat.h:346](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-346) · [LMX adapter: number.lm2:14823](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14823) · [f128M_to_i32_r_minMag.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_i32_r_minMag.c&lang=en#line-46) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=en#line-88)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_ea172e43efc039f4"></a>
## `f128M_to_i64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @float128_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `uint_fast8_t` | Rounding mode applied to the conversion or rounding operation. † |
| `arg3` | `native_bool` | Whether an inexact result sets the floating-point inexact exception flag. † |

**LMX result type:** `int_fast64_t`.

```c
int_fast64_t f128M_to_i64 ( const float128_t * , uint_fast8_t , bool )
```

**Native result:** `int_fast64_t`.

**Call shape [`f128M_to_i64`](../number.lm2#L14968):**

```lm2
number\float\softfloat\f128M_to_i64(input_arg1 input_arg2 input_arg3)
```

**C implementation — source variants:** [f128M_to_i64.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_i64.c&lang=en#line-47) · [f128M_to_i64.c:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_i64.c&lang=en#line-57)

Source: [softfloat.h:343](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-343) · [LMX adapter: number.lm2:14959](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14959) · [f128M_to_i64.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_i64.c&lang=en#line-47) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=en#line-88)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_eeadbaa9f5e38b21"></a>
## `f128M_to_i64_r_minMag`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @float128_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `native_bool` | Whether an inexact result sets the floating-point inexact exception flag. † |

**LMX result type:** `int_fast64_t`.

```c
int_fast64_t f128M_to_i64_r_minMag ( const float128_t * , bool )
```

**Native result:** `int_fast64_t`.

**Call shape [`f128M_to_i64_r_minMag`](../number.lm2#L14841):**

```lm2
number\float\softfloat\f128M_to_i64_r_minMag(input_arg1 input_arg2)
```

**C implementation — source variants:** [f128M_to_i64_r_minMag.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_i64_r_minMag.c&lang=en#line-46) · [f128M_to_i64_r_minMag.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_i64_r_minMag.c&lang=en#line-55)

Source: [softfloat.h:347](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-347) · [LMX adapter: number.lm2:14834](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14834) · [f128M_to_i64_r_minMag.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_i64_r_minMag.c&lang=en#line-46) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=en#line-88)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_114faffd429aa6bd"></a>
## `f128M_to_ui32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @float128_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `uint_fast8_t` | Rounding mode applied to the conversion or rounding operation. † |
| `arg3` | `native_bool` | Whether an inexact result sets the floating-point inexact exception flag. † |

**LMX result type:** `uint_fast32_t`.

```c
uint_fast32_t f128M_to_ui32 ( const float128_t * , uint_fast8_t , bool )
```

**Native result:** `uint_fast32_t`.

**Call shape [`f128M_to_ui32`](../number.lm2#L14981):**

```lm2
number\float\softfloat\f128M_to_ui32(input_arg1 input_arg2 input_arg3)
```

**C implementation — source variants:** [f128M_to_ui32.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_ui32.c&lang=en#line-47) · [f128M_to_ui32.c:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_ui32.c&lang=en#line-57)

Source: [softfloat.h:340](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-340) · [LMX adapter: number.lm2:14972](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14972) · [f128M_to_ui32.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_ui32.c&lang=en#line-47) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=en#line-88)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_0de0a220ec2b84f8"></a>
## `f128M_to_ui32_r_minMag`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @float128_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `native_bool` | Whether an inexact result sets the floating-point inexact exception flag. † |

**LMX result type:** `uint_fast32_t`.

```c
uint_fast32_t f128M_to_ui32_r_minMag ( const float128_t * , bool )
```

**Native result:** `uint_fast32_t`.

**Call shape [`f128M_to_ui32_r_minMag`](../number.lm2#L14852):**

```lm2
number\float\softfloat\f128M_to_ui32_r_minMag(input_arg1 input_arg2)
```

**C implementation — source variants:** [f128M_to_ui32_r_minMag.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_ui32_r_minMag.c&lang=en#line-46) · [f128M_to_ui32_r_minMag.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_ui32_r_minMag.c&lang=en#line-55)

Source: [softfloat.h:344](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-344) · [LMX adapter: number.lm2:14845](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14845) · [f128M_to_ui32_r_minMag.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_ui32_r_minMag.c&lang=en#line-46) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=en#line-88)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_9db65facb3c89e48"></a>
## `f128M_to_ui64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @float128_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `uint_fast8_t` | Rounding mode applied to the conversion or rounding operation. † |
| `arg3` | `native_bool` | Whether an inexact result sets the floating-point inexact exception flag. † |

**LMX result type:** `uint_fast64_t`.

```c
uint_fast64_t f128M_to_ui64 ( const float128_t * , uint_fast8_t , bool )
```

**Native result:** `uint_fast64_t`.

**Call shape [`f128M_to_ui64`](../number.lm2#L14994):**

```lm2
number\float\softfloat\f128M_to_ui64(input_arg1 input_arg2 input_arg3)
```

**C implementation — source variants:** [f128M_to_ui64.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_ui64.c&lang=en#line-47) · [f128M_to_ui64.c:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_ui64.c&lang=en#line-57)

Source: [softfloat.h:341](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-341) · [LMX adapter: number.lm2:14985](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14985) · [f128M_to_ui64.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_ui64.c&lang=en#line-47) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=en#line-88)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_9fda389957813416"></a>
## `f128M_to_ui64_r_minMag`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @float128_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `native_bool` | Whether an inexact result sets the floating-point inexact exception flag. † |

**LMX result type:** `uint_fast64_t`.

```c
uint_fast64_t f128M_to_ui64_r_minMag ( const float128_t * , bool )
```

**Native result:** `uint_fast64_t`.

**Call shape [`f128M_to_ui64_r_minMag`](../number.lm2#L14863):**

```lm2
number\float\softfloat\f128M_to_ui64_r_minMag(input_arg1 input_arg2)
```

**C implementation — source variants:** [f128M_to_ui64_r_minMag.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_ui64_r_minMag.c&lang=en#line-46) · [f128M_to_ui64_r_minMag.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_ui64_r_minMag.c&lang=en#line-55)

Source: [softfloat.h:345](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-345) · [LMX adapter: number.lm2:14856](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14856) · [f128M_to_ui64_r_minMag.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_ui64_r_minMag.c&lang=en#line-46) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=en#line-88)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_e70e656bfc1fd2cc"></a>
## `f128_add`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `float128_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `float128_t` | Second numeric operand of the arithmetic or comparison operation. † |

**LMX result type:** `float128_t`.

```c
float128_t f128_add ( float128_t , float128_t )
```

**Native result:** `float128_t`.

**Call shape [`f128_add`](../number.lm2#L13300):**

```lm2
number\float\softfloat\f128_add(input_arg1 input_arg2)
```

<a id="worked-capi_e70e656bfc1fd2cc"></a>
**LMX example · `f128_add`**

Collect the inputs of `f128_add` in one method description.

```lm2
ReadF128Add:
    number\float\softfloat\float128_t: inputFloat128T1
    number\float\softfloat\float128_t: inputFloat128T2
    return: number\float\softfloat\float128_t
    run:
        return: number\float\softfloat\f128_add(inputFloat128T1 inputFloat128T2)
```

Calling `run` yields a `float128_t` value that another method of the same input type can receive.

**C implementation:** [f128_add.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_add.c&lang=en#line-43)

Source: [softfloat.h:325](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-325) · [LMX adapter: number.lm2:13293](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13293) · [f128_add.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_add.c&lang=en#line-43)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_1157ef3729ce03f4"></a>
## `f128_div`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `float128_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `float128_t` | Second numeric operand of the arithmetic or comparison operation. † |

**LMX result type:** `float128_t`.

```c
float128_t f128_div ( float128_t , float128_t )
```

**Native result:** `float128_t`.

**Call shape [`f128_div`](../number.lm2#L13306):**

```lm2
number\float\softfloat\f128_div(input_arg1 input_arg2)
```

**C implementation:** [f128_div.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_div.c&lang=en#line-44)

Source: [softfloat.h:329](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-329) · [LMX adapter: number.lm2:13293](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13293) · [f128_div.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_div.c&lang=en#line-44)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_21bab0c7a628db79"></a>
## `f128_eq`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `float128_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `float128_t` | Second numeric operand of the arithmetic or comparison operation. † |

**LMX result type:** `native_bool`.

```c
bool f128_eq ( float128_t , float128_t )
```

**Native result:** `bool`.

**Call shape [`f128_eq`](../number.lm2#L13348):**

```lm2
number\float\softfloat\f128_eq(input_arg1 input_arg2)
```

**C implementation:** [f128_eq.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_eq.c&lang=en#line-44)

Source: [softfloat.h:332](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-332) · [LMX adapter: number.lm2:13341](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13341) · [f128_eq.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_eq.c&lang=en#line-44)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_a4eae39389ab0bdc"></a>
## `f128_eq_signaling`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `float128_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `float128_t` | Second numeric operand of the arithmetic or comparison operation. † |

**LMX result type:** `native_bool`.

```c
bool f128_eq_signaling ( float128_t , float128_t )
```

**Native result:** `bool`.

**Call shape [`f128_eq_signaling`](../number.lm2#L13354):**

```lm2
number\float\softfloat\f128_eq_signaling(input_arg1 input_arg2)
```

**C implementation:** [f128_eq_signaling.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_eq_signaling.c&lang=en#line-43)

Source: [softfloat.h:335](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-335) · [LMX adapter: number.lm2:13341](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13341) · [f128_eq_signaling.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_eq_signaling.c&lang=en#line-43)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_28cd63699e3b2710"></a>
## `f128_isSignalingNaN`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `float128_t` | First numeric operand or source value of the conversion. † |

**LMX result type:** `native_bool`.

```c
bool f128_isSignalingNaN ( float128_t )
```

**Native result:** `bool`.

**Call shape [`f128_isSignalingNaN`](../number.lm2#L13423):**

```lm2
number\float\softfloat\f128_isSignalingNaN(input_arg1)
```

<a id="worked-capi_28cd63699e3b2710"></a>
**LMX example · `f128_isSignalingNaN`**

Record the answer from `f128_isSignalingNaN` and count true results.

```lm2
int: matches := 0
native_bool: flag := number\float\softfloat\f128_isSignalingNaN(inputFloat128T1)
if: flag
    matches += 1
```

After this call the count is 1 for true and 0 for false.

**C implementation:** [f128_isSignalingNaN.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_isSignalingNaN.c&lang=en#line-43)

Source: [softfloat.h:338](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-338) · [LMX adapter: number.lm2:13418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13418) · [f128_isSignalingNaN.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_isSignalingNaN.c&lang=en#line-43)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_e03647c6046b8b6b"></a>
## `f128_le`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `float128_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `float128_t` | Second numeric operand of the arithmetic or comparison operation. † |

**LMX result type:** `native_bool`.

```c
bool f128_le ( float128_t , float128_t )
```

**Native result:** `bool`.

**Call shape [`f128_le`](../number.lm2#L13360):**

```lm2
number\float\softfloat\f128_le(input_arg1 input_arg2)
```

**C implementation:** [f128_le.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_le.c&lang=en#line-43)

Source: [softfloat.h:333](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-333) · [LMX adapter: number.lm2:13341](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13341) · [f128_le.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_le.c&lang=en#line-43)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_c034cf49c61de0ba"></a>
## `f128_le_quiet`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `float128_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `float128_t` | Second numeric operand of the arithmetic or comparison operation. † |

**LMX result type:** `native_bool`.

```c
bool f128_le_quiet ( float128_t , float128_t )
```

**Native result:** `bool`.

**Call shape [`f128_le_quiet`](../number.lm2#L13366):**

```lm2
number\float\softfloat\f128_le_quiet(input_arg1 input_arg2)
```

**C implementation:** [f128_le_quiet.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_le_quiet.c&lang=en#line-44)

Source: [softfloat.h:336](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-336) · [LMX adapter: number.lm2:13341](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13341) · [f128_le_quiet.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_le_quiet.c&lang=en#line-44)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_f4a88891c2ff3da4"></a>
## `f128_lt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `float128_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `float128_t` | Second numeric operand of the arithmetic or comparison operation. † |

**LMX result type:** `native_bool`.

```c
bool f128_lt ( float128_t , float128_t )
```

**Native result:** `bool`.

**Call shape [`f128_lt`](../number.lm2#L13372):**

```lm2
number\float\softfloat\f128_lt(input_arg1 input_arg2)
```

**C implementation:** [f128_lt.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_lt.c&lang=en#line-43)

Source: [softfloat.h:334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-334) · [LMX adapter: number.lm2:13341](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13341) · [f128_lt.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_lt.c&lang=en#line-43)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_1f57d8d5e6c976a2"></a>
## `f128_lt_quiet`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `float128_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `float128_t` | Second numeric operand of the arithmetic or comparison operation. † |

**LMX result type:** `native_bool`.

```c
bool f128_lt_quiet ( float128_t , float128_t )
```

**Native result:** `bool`.

**Call shape [`f128_lt_quiet`](../number.lm2#L13378):**

```lm2
number\float\softfloat\f128_lt_quiet(input_arg1 input_arg2)
```

**C implementation:** [f128_lt_quiet.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_lt_quiet.c&lang=en#line-44)

Source: [softfloat.h:337](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-337) · [LMX adapter: number.lm2:13341](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13341) · [f128_lt_quiet.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_lt_quiet.c&lang=en#line-44)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_bf405d39bea7a8d2"></a>
## `f128_mul`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `float128_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `float128_t` | Second numeric operand of the arithmetic or comparison operation. † |

**LMX result type:** `float128_t`.

```c
float128_t f128_mul ( float128_t , float128_t )
```

**Native result:** `float128_t`.

**Call shape [`f128_mul`](../number.lm2#L13312):**

```lm2
number\float\softfloat\f128_mul(input_arg1 input_arg2)
```

**C implementation:** [f128_mul.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_mul.c&lang=en#line-44)

Source: [softfloat.h:327](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-327) · [LMX adapter: number.lm2:13293](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13293) · [f128_mul.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_mul.c&lang=en#line-44)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_73c59907436a802e"></a>
## `f128_mulAdd`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `float128_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `float128_t` | Second numeric operand of the arithmetic or comparison operation. † |
| `arg3` | `float128_t` | Addend of the fused multiply-add operation. † |

**LMX result type:** `float128_t`.

```c
float128_t f128_mulAdd ( float128_t , float128_t , float128_t )
```

**Native result:** `float128_t`.

**Call shape [`f128_mulAdd`](../number.lm2#L13337):**

```lm2
number\float\softfloat\f128_mulAdd(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [f128_mulAdd.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_mulAdd.c&lang=en#line-42)

Source: [softfloat.h:328](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-328) · [LMX adapter: number.lm2:13328](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13328) · [f128_mulAdd.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_mulAdd.c&lang=en#line-42)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_38b5224be755b261"></a>
## `f128_rem`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `float128_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `float128_t` | Second numeric operand of the arithmetic or comparison operation. † |

**LMX result type:** `float128_t`.

```c
float128_t f128_rem ( float128_t , float128_t )
```

**Native result:** `float128_t`.

**Call shape [`f128_rem`](../number.lm2#L13318):**

```lm2
number\float\softfloat\f128_rem(input_arg1 input_arg2)
```

**C implementation:** [f128_rem.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_rem.c&lang=en#line-44)

Source: [softfloat.h:330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-330) · [LMX adapter: number.lm2:13293](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13293) · [f128_rem.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_rem.c&lang=en#line-44)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_c4b78dec8c708a76"></a>
## `f128_roundToInt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `float128_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `uint_fast8_t` | Rounding mode applied to the conversion or rounding operation. † |
| `arg3` | `native_bool` | Whether an inexact result sets the floating-point inexact exception flag. † |

**LMX result type:** `float128_t`.

```c
float128_t f128_roundToInt ( float128_t , uint_fast8_t , bool )
```

**Native result:** `float128_t`.

**Call shape [`f128_roundToInt`](../number.lm2#L14147):**

```lm2
number\float\softfloat\f128_roundToInt(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [f128_roundToInt.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_roundToInt.c&lang=en#line-45)

Source: [softfloat.h:324](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-324) · [LMX adapter: number.lm2:14138](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14138) · [f128_roundToInt.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_roundToInt.c&lang=en#line-45) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=en#line-88)

**Further reading:** [DevDocs: Numeric conversions (related C reference)](https://devdocs.io/c/language/conversion) · [Wikipedia: Rounding](https://en.wikipedia.org/wiki/Rounding) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_5ff6f7af24468277"></a>
## `f128_sqrt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `float128_t` | First numeric operand or source value of the conversion. † |

**LMX result type:** `float128_t`.

```c
float128_t f128_sqrt ( float128_t )
```

**Native result:** `float128_t`.

**Call shape [`f128_sqrt`](../number.lm2#L13289):**

```lm2
number\float\softfloat\f128_sqrt(input_arg1)
```

**C implementation:** [f128_sqrt.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_sqrt.c&lang=en#line-44)

Source: [softfloat.h:331](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-331) · [LMX adapter: number.lm2:13284](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13284) · [f128_sqrt.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_sqrt.c&lang=en#line-44)

**Further reading:** [DevDocs: sqrt (related C operation)](https://devdocs.io/c/numeric/math/sqrt) · [Wikipedia: Nth root](https://en.wikipedia.org/wiki/Nth_root) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_49b20d79936d47eb"></a>
## `f128_sub`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `float128_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `float128_t` | Second numeric operand of the arithmetic or comparison operation. † |

**LMX result type:** `float128_t`.

```c
float128_t f128_sub ( float128_t , float128_t )
```

**Native result:** `float128_t`.

**Call shape [`f128_sub`](../number.lm2#L13324):**

```lm2
number\float\softfloat\f128_sub(input_arg1 input_arg2)
```

**C implementation:** [f128_sub.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_sub.c&lang=en#line-43)

Source: [softfloat.h:326](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-326) · [LMX adapter: number.lm2:13293](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13293) · [f128_sub.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_sub.c&lang=en#line-43)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_75099c018224a30c"></a>
## `f128_to_extF80`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `float128_t` | First numeric operand or source value of the conversion. † |

**LMX result type:** `extFloat80_t`.

```c
extFloat80_t f128_to_extF80 ( float128_t )
```

**Native result:** `extFloat80_t`.

**Call shape [`f128_to_extF80`](../number.lm2#L13387):**

```lm2
number\float\softfloat\f128_to_extF80(input_arg1)
```

**C implementation:** [f128_to_extF80.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_extF80.c&lang=en#line-44)

Source: [softfloat.h:323](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-323) · [LMX adapter: number.lm2:13382](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13382) · [f128_to_extF80.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_extF80.c&lang=en#line-44)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_1cba2a4a0bb6c817"></a>
## `f128_to_f16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `float128_t` | First numeric operand or source value of the conversion. † |

**LMX result type:** `float16_t`.

```c
float16_t f128_to_f16 ( float128_t )
```

**Native result:** `float16_t`.

**Call shape [`f128_to_f16`](../number.lm2#L13396):**

```lm2
number\float\softfloat\f128_to_f16(input_arg1)
```

<a id="worked-capi_1cba2a4a0bb6c817"></a>
**LMX example · `f128_to_f16`**

Collect the inputs of `f128_to_f16` in one method description.

```lm2
ReadF128ToF16:
    number\float\softfloat\float128_t: inputFloat128T1
    return: number\float\softfloat\float16_t
    run:
        return: number\float\softfloat\f128_to_f16(inputFloat128T1)
```

Calling `run` yields a `float16_t` value that another method of the same input type can receive.

**C implementation:** [f128_to_f16.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_f16.c&lang=en#line-44)

Source: [softfloat.h:320](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-320) · [LMX adapter: number.lm2:13391](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13391) · [f128_to_f16.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_f16.c&lang=en#line-44)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_538a348f4e11022f"></a>
## `f128_to_f32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `float128_t` | First numeric operand or source value of the conversion. † |

**LMX result type:** `float32_t`.

```c
float32_t f128_to_f32 ( float128_t )
```

**Native result:** `float32_t`.

**Call shape [`f128_to_f32`](../number.lm2#L13405):**

```lm2
number\float\softfloat\f128_to_f32(input_arg1)
```

**C implementation:** [f128_to_f32.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_f32.c&lang=en#line-44)

Source: [softfloat.h:321](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-321) · [LMX adapter: number.lm2:13400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13400) · [f128_to_f32.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_f32.c&lang=en#line-44)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_1bca971257a2f4c7"></a>
## `f128_to_f64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `float128_t` | First numeric operand or source value of the conversion. † |

**LMX result type:** `float64_t`.

```c
float64_t f128_to_f64 ( float128_t )
```

**Native result:** `float64_t`.

**Call shape [`f128_to_f64`](../number.lm2#L13414):**

```lm2
number\float\softfloat\f128_to_f64(input_arg1)
```

**C implementation:** [f128_to_f64.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_f64.c&lang=en#line-44)

Source: [softfloat.h:322](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-322) · [LMX adapter: number.lm2:13409](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13409) · [f128_to_f64.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_f64.c&lang=en#line-44)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_c26d786613038bba"></a>
## `f128_to_i32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `float128_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `uint_fast8_t` | Rounding mode applied to the conversion or rounding operation. † |
| `arg3` | `native_bool` | Whether an inexact result sets the floating-point inexact exception flag. † |

**LMX result type:** `int_fast32_t`.

```c
int_fast32_t f128_to_i32 ( float128_t , uint_fast8_t , bool )
```

**Native result:** `int_fast32_t`.

**Call shape [`f128_to_i32`](../number.lm2#L14160):**

```lm2
number\float\softfloat\f128_to_i32(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [f128_to_i32.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_i32.c&lang=en#line-44)

Source: [softfloat.h:314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-314) · [LMX adapter: number.lm2:14151](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14151) · [f128_to_i32.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_i32.c&lang=en#line-44) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=en#line-88)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_82c6dfae1e837a3b"></a>
## `f128_to_i32_r_minMag`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `float128_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `native_bool` | Whether an inexact result sets the floating-point inexact exception flag. † |

**LMX result type:** `int_fast32_t`.

```c
int_fast32_t f128_to_i32_r_minMag ( float128_t , bool )
```

**Native result:** `int_fast32_t`.

**Call shape [`f128_to_i32_r_minMag`](../number.lm2#L14100):**

```lm2
number\float\softfloat\f128_to_i32_r_minMag(input_arg1 input_arg2)
```

**C implementation:** [f128_to_i32_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_i32_r_minMag.c&lang=en#line-44)

Source: [softfloat.h:318](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-318) · [LMX adapter: number.lm2:14093](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14093) · [f128_to_i32_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_i32_r_minMag.c&lang=en#line-44) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=en#line-88)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_c51bbf6ac76cfb0d"></a>
## `f128_to_i64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `float128_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `uint_fast8_t` | Rounding mode applied to the conversion or rounding operation. † |
| `arg3` | `native_bool` | Whether an inexact result sets the floating-point inexact exception flag. † |

**LMX result type:** `int_fast64_t`.

```c
int_fast64_t f128_to_i64 ( float128_t , uint_fast8_t , bool )
```

**Native result:** `int_fast64_t`.

**Call shape [`f128_to_i64`](../number.lm2#L14173):**

```lm2
number\float\softfloat\f128_to_i64(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [f128_to_i64.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_i64.c&lang=en#line-44)

Source: [softfloat.h:315](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-315) · [LMX adapter: number.lm2:14164](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14164) · [f128_to_i64.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_i64.c&lang=en#line-44) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=en#line-88)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_03015f5808cacba7"></a>
## `f128_to_i64_r_minMag`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `float128_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `native_bool` | Whether an inexact result sets the floating-point inexact exception flag. † |

**LMX result type:** `int_fast64_t`.

```c
int_fast64_t f128_to_i64_r_minMag ( float128_t , bool )
```

**Native result:** `int_fast64_t`.

**Call shape [`f128_to_i64_r_minMag`](../number.lm2#L14111):**

```lm2
number\float\softfloat\f128_to_i64_r_minMag(input_arg1 input_arg2)
```

**C implementation:** [f128_to_i64_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_i64_r_minMag.c&lang=en#line-44)

Source: [softfloat.h:319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-319) · [LMX adapter: number.lm2:14104](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14104) · [f128_to_i64_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_i64_r_minMag.c&lang=en#line-44) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=en#line-88)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_be678feda884549a"></a>
## `f128_to_ui32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `float128_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `uint_fast8_t` | Rounding mode applied to the conversion or rounding operation. † |
| `arg3` | `native_bool` | Whether an inexact result sets the floating-point inexact exception flag. † |

**LMX result type:** `uint_fast32_t`.

```c
uint_fast32_t f128_to_ui32 ( float128_t , uint_fast8_t , bool )
```

**Native result:** `uint_fast32_t`.

**Call shape [`f128_to_ui32`](../number.lm2#L14186):**

```lm2
number\float\softfloat\f128_to_ui32(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [f128_to_ui32.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_ui32.c&lang=en#line-45)

Source: [softfloat.h:312](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-312) · [LMX adapter: number.lm2:14177](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14177) · [f128_to_ui32.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_ui32.c&lang=en#line-45) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=en#line-88)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_ff7fd6ecdfdfdff5"></a>
## `f128_to_ui32_r_minMag`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `float128_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `native_bool` | Whether an inexact result sets the floating-point inexact exception flag. † |

**LMX result type:** `uint_fast32_t`.

```c
uint_fast32_t f128_to_ui32_r_minMag ( float128_t , bool )
```

**Native result:** `uint_fast32_t`.

**Call shape [`f128_to_ui32_r_minMag`](../number.lm2#L14122):**

```lm2
number\float\softfloat\f128_to_ui32_r_minMag(input_arg1 input_arg2)
```

**C implementation:** [f128_to_ui32_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_ui32_r_minMag.c&lang=en#line-44)

Source: [softfloat.h:316](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-316) · [LMX adapter: number.lm2:14115](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14115) · [f128_to_ui32_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_ui32_r_minMag.c&lang=en#line-44) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=en#line-88)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_eeeabac9cea86602"></a>
## `f128_to_ui64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `float128_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `uint_fast8_t` | Rounding mode applied to the conversion or rounding operation. † |
| `arg3` | `native_bool` | Whether an inexact result sets the floating-point inexact exception flag. † |

**LMX result type:** `uint_fast64_t`.

```c
uint_fast64_t f128_to_ui64 ( float128_t , uint_fast8_t , bool )
```

**Native result:** `uint_fast64_t`.

**Call shape [`f128_to_ui64`](../number.lm2#L14199):**

```lm2
number\float\softfloat\f128_to_ui64(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [f128_to_ui64.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_ui64.c&lang=en#line-45)

Source: [softfloat.h:313](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-313) · [LMX adapter: number.lm2:14190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14190) · [f128_to_ui64.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_ui64.c&lang=en#line-45) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=en#line-88)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_166b74eb3ea18aa4"></a>
## `f128_to_ui64_r_minMag`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `float128_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `native_bool` | Whether an inexact result sets the floating-point inexact exception flag. † |

**LMX result type:** `uint_fast64_t`.

```c
uint_fast64_t f128_to_ui64_r_minMag ( float128_t , bool )
```

**Native result:** `uint_fast64_t`.

**Call shape [`f128_to_ui64_r_minMag`](../number.lm2#L14133):**

```lm2
number\float\softfloat\f128_to_ui64_r_minMag(input_arg1 input_arg2)
```

**C implementation:** [f128_to_ui64_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_ui64_r_minMag.c&lang=en#line-44)

Source: [softfloat.h:317](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-317) · [LMX adapter: number.lm2:14126](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14126) · [f128_to_ui64_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_ui64_r_minMag.c&lang=en#line-44) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=en#line-88)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_5480714c999883ca"></a>
## `f16_add`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `float16_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `float16_t` | Second numeric operand of the arithmetic or comparison operation. † |

**LMX result type:** `float16_t`.

```c
float16_t f16_add ( float16_t , float16_t )
```

**Native result:** `float16_t`.

**Call shape [`f16_add`](../number.lm2#L13454):**

```lm2
number\float\softfloat\f16_add(input_arg1 input_arg2)
```

<a id="worked-capi_5480714c999883ca"></a>
**LMX example · `f16_add`**

Collect the inputs of `f16_add` in one method description.

```lm2
ReadF16Add:
    number\float\softfloat\float16_t: inputFloat16T1
    number\float\softfloat\float16_t: inputFloat16T2
    return: number\float\softfloat\float16_t
    run:
        return: number\float\softfloat\f16_add(inputFloat16T1 inputFloat16T2)
```

Calling `run` yields a `float16_t` value that another method of the same input type can receive.

**C implementation:** [f16_add.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_add.c&lang=en#line-43)

Source: [softfloat.h:157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-157) · [LMX adapter: number.lm2:13447](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13447) · [f16_add.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_add.c&lang=en#line-43)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_5d3c905956ae4dcc"></a>
## `f16_div`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `float16_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `float16_t` | Second numeric operand of the arithmetic or comparison operation. † |

**LMX result type:** `float16_t`.

```c
float16_t f16_div ( float16_t , float16_t )
```

**Native result:** `float16_t`.

**Call shape [`f16_div`](../number.lm2#L13460):**

```lm2
number\float\softfloat\f16_div(input_arg1 input_arg2)
```

**C implementation:** [f16_div.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_div.c&lang=en#line-47)

Source: [softfloat.h:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-161) · [LMX adapter: number.lm2:13447](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13447) · [f16_div.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_div.c&lang=en#line-47)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_1e5ece3dd9a6085b"></a>
## `f16_eq`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `float16_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `float16_t` | Second numeric operand of the arithmetic or comparison operation. † |

**LMX result type:** `native_bool`.

```c
bool f16_eq ( float16_t , float16_t )
```

**Native result:** `bool`.

**Call shape [`f16_eq`](../number.lm2#L13502):**

```lm2
number\float\softfloat\f16_eq(input_arg1 input_arg2)
```

**C implementation:** [f16_eq.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_eq.c&lang=en#line-44)

Source: [softfloat.h:164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-164) · [LMX adapter: number.lm2:13495](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13495) · [f16_eq.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_eq.c&lang=en#line-44)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_2cedf6ac2fef4200"></a>
## `f16_eq_signaling`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `float16_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `float16_t` | Second numeric operand of the arithmetic or comparison operation. † |

**LMX result type:** `native_bool`.

```c
bool f16_eq_signaling ( float16_t , float16_t )
```

**Native result:** `bool`.

**Call shape [`f16_eq_signaling`](../number.lm2#L13508):**

```lm2
number\float\softfloat\f16_eq_signaling(input_arg1 input_arg2)
```

**C implementation:** [f16_eq_signaling.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_eq_signaling.c&lang=en#line-43)

Source: [softfloat.h:167](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-167) · [LMX adapter: number.lm2:13495](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13495) · [f16_eq_signaling.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_eq_signaling.c&lang=en#line-43)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_eeb4e8e65c25d83e"></a>
## `f16_isSignalingNaN`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `float16_t` | First numeric operand or source value of the conversion. † |

**LMX result type:** `native_bool`.

```c
bool f16_isSignalingNaN ( float16_t )
```

**Native result:** `bool`.

**Call shape [`f16_isSignalingNaN`](../number.lm2#L13577):**

```lm2
number\float\softfloat\f16_isSignalingNaN(input_arg1)
```

<a id="worked-capi_eeb4e8e65c25d83e"></a>
**LMX example · `f16_isSignalingNaN`**

Record the answer from `f16_isSignalingNaN` and count true results.

```lm2
int: matches := 0
native_bool: flag := number\float\softfloat\f16_isSignalingNaN(inputFloat16T1)
if: flag
    matches += 1
```

After this call the count is 1 for true and 0 for false.

**C implementation:** [f16_isSignalingNaN.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_isSignalingNaN.c&lang=en#line-43)

Source: [softfloat.h:170](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-170) · [LMX adapter: number.lm2:13572](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13572) · [f16_isSignalingNaN.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_isSignalingNaN.c&lang=en#line-43)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_53f4e66b4d14c5ec"></a>
## `f16_le`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `float16_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `float16_t` | Second numeric operand of the arithmetic or comparison operation. † |

**LMX result type:** `native_bool`.

```c
bool f16_le ( float16_t , float16_t )
```

**Native result:** `bool`.

**Call shape [`f16_le`](../number.lm2#L13514):**

```lm2
number\float\softfloat\f16_le(input_arg1 input_arg2)
```

**C implementation:** [f16_le.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_le.c&lang=en#line-43)

Source: [softfloat.h:165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-165) · [LMX adapter: number.lm2:13495](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13495) · [f16_le.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_le.c&lang=en#line-43)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_c38367ae37aafbb7"></a>
## `f16_le_quiet`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `float16_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `float16_t` | Second numeric operand of the arithmetic or comparison operation. † |

**LMX result type:** `native_bool`.

```c
bool f16_le_quiet ( float16_t , float16_t )
```

**Native result:** `bool`.

**Call shape [`f16_le_quiet`](../number.lm2#L13520):**

```lm2
number\float\softfloat\f16_le_quiet(input_arg1 input_arg2)
```

**C implementation:** [f16_le_quiet.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_le_quiet.c&lang=en#line-44)

Source: [softfloat.h:168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-168) · [LMX adapter: number.lm2:13495](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13495) · [f16_le_quiet.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_le_quiet.c&lang=en#line-44)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_b33be2445b6e9bdc"></a>
## `f16_lt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `float16_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `float16_t` | Second numeric operand of the arithmetic or comparison operation. † |

**LMX result type:** `native_bool`.

```c
bool f16_lt ( float16_t , float16_t )
```

**Native result:** `bool`.

**Call shape [`f16_lt`](../number.lm2#L13526):**

```lm2
number\float\softfloat\f16_lt(input_arg1 input_arg2)
```

**C implementation:** [f16_lt.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_lt.c&lang=en#line-43)

Source: [softfloat.h:166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-166) · [LMX adapter: number.lm2:13495](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13495) · [f16_lt.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_lt.c&lang=en#line-43)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_9a47e8520825d2af"></a>
## `f16_lt_quiet`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `float16_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `float16_t` | Second numeric operand of the arithmetic or comparison operation. † |

**LMX result type:** `native_bool`.

```c
bool f16_lt_quiet ( float16_t , float16_t )
```

**Native result:** `bool`.

**Call shape [`f16_lt_quiet`](../number.lm2#L13532):**

```lm2
number\float\softfloat\f16_lt_quiet(input_arg1 input_arg2)
```

**C implementation:** [f16_lt_quiet.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_lt_quiet.c&lang=en#line-44)

Source: [softfloat.h:169](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-169) · [LMX adapter: number.lm2:13495](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13495) · [f16_lt_quiet.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_lt_quiet.c&lang=en#line-44)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_840d3e110aae4c0b"></a>
## `f16_mul`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `float16_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `float16_t` | Second numeric operand of the arithmetic or comparison operation. † |

**LMX result type:** `float16_t`.

```c
float16_t f16_mul ( float16_t , float16_t )
```

**Native result:** `float16_t`.

**Call shape [`f16_mul`](../number.lm2#L13466):**

```lm2
number\float\softfloat\f16_mul(input_arg1 input_arg2)
```

**C implementation:** [f16_mul.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_mul.c&lang=en#line-44)

Source: [softfloat.h:159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-159) · [LMX adapter: number.lm2:13447](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13447) · [f16_mul.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_mul.c&lang=en#line-44)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_644e0c15c30540a4"></a>
## `f16_mulAdd`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `float16_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `float16_t` | Second numeric operand of the arithmetic or comparison operation. † |
| `arg3` | `float16_t` | Addend of the fused multiply-add operation. † |

**LMX result type:** `float16_t`.

```c
float16_t f16_mulAdd ( float16_t , float16_t , float16_t )
```

**Native result:** `float16_t`.

**Call shape [`f16_mulAdd`](../number.lm2#L13491):**

```lm2
number\float\softfloat\f16_mulAdd(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [f16_mulAdd.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_mulAdd.c&lang=en#line-42)

Source: [softfloat.h:160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-160) · [LMX adapter: number.lm2:13482](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13482) · [f16_mulAdd.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_mulAdd.c&lang=en#line-42)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_432477f7a1b7ed24"></a>
## `f16_rem`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `float16_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `float16_t` | Second numeric operand of the arithmetic or comparison operation. † |

**LMX result type:** `float16_t`.

```c
float16_t f16_rem ( float16_t , float16_t )
```

**Native result:** `float16_t`.

**Call shape [`f16_rem`](../number.lm2#L13472):**

```lm2
number\float\softfloat\f16_rem(input_arg1 input_arg2)
```

**C implementation:** [f16_rem.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_rem.c&lang=en#line-44)

Source: [softfloat.h:162](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-162) · [LMX adapter: number.lm2:13447](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13447) · [f16_rem.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_rem.c&lang=en#line-44)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_febe3b1bfaf41f4f"></a>
## `f16_roundToInt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `float16_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `uint_fast8_t` | Rounding mode applied to the conversion or rounding operation. † |
| `arg3` | `native_bool` | Whether an inexact result sets the floating-point inexact exception flag. † |

**LMX result type:** `float16_t`.

```c
float16_t f16_roundToInt ( float16_t , uint_fast8_t , bool )
```

**Native result:** `float16_t`.

**Call shape [`f16_roundToInt`](../number.lm2#L14280):**

```lm2
number\float\softfloat\f16_roundToInt(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [f16_roundToInt.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_roundToInt.c&lang=en#line-44)

Source: [softfloat.h:156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-156) · [LMX adapter: number.lm2:14271](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14271) · [f16_roundToInt.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_roundToInt.c&lang=en#line-44) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=en#line-88)

**Further reading:** [DevDocs: Numeric conversions (related C reference)](https://devdocs.io/c/language/conversion) · [Wikipedia: Rounding](https://en.wikipedia.org/wiki/Rounding) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_6c9d879d129b7849"></a>
## `f16_sqrt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `float16_t` | First numeric operand or source value of the conversion. † |

**LMX result type:** `float16_t`.

```c
float16_t f16_sqrt ( float16_t )
```

**Native result:** `float16_t`.

**Call shape [`f16_sqrt`](../number.lm2#L13443):**

```lm2
number\float\softfloat\f16_sqrt(input_arg1)
```

<a id="worked-capi_6c9d879d129b7849"></a>
**LMX example · `f16_sqrt`**

Collect the inputs of `f16_sqrt` in one method description.

```lm2
ReadF16Sqrt:
    number\float\softfloat\float16_t: inputFloat16T1
    return: number\float\softfloat\float16_t
    run:
        return: number\float\softfloat\f16_sqrt(inputFloat16T1)
```

Calling `run` yields a `float16_t` value that another method of the same input type can receive.

**C implementation:** [f16_sqrt.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_sqrt.c&lang=en#line-47)

Source: [softfloat.h:163](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-163) · [LMX adapter: number.lm2:13438](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13438) · [f16_sqrt.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_sqrt.c&lang=en#line-47)

**Further reading:** [DevDocs: sqrt (related C operation)](https://devdocs.io/c/numeric/math/sqrt) · [Wikipedia: Nth root](https://en.wikipedia.org/wiki/Nth_root) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_eedc30f6086699d9"></a>
## `f16_sub`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `float16_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `float16_t` | Second numeric operand of the arithmetic or comparison operation. † |

**LMX result type:** `float16_t`.

```c
float16_t f16_sub ( float16_t , float16_t )
```

**Native result:** `float16_t`.

**Call shape [`f16_sub`](../number.lm2#L13478):**

```lm2
number\float\softfloat\f16_sub(input_arg1 input_arg2)
```

**C implementation:** [f16_sub.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_sub.c&lang=en#line-43)

Source: [softfloat.h:158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-158) · [LMX adapter: number.lm2:13447](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13447) · [f16_sub.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_sub.c&lang=en#line-43)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_dfc4ff11c45061d1"></a>
## `f16_to_extF80`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `float16_t` | First numeric operand or source value of the conversion. † |

**LMX result type:** `extFloat80_t`.

```c
extFloat80_t f16_to_extF80 ( float16_t )
```

**Native result:** `extFloat80_t`.

**Call shape [`f16_to_extF80`](../number.lm2#L13541):**

```lm2
number\float\softfloat\f16_to_extF80(input_arg1)
```

**C implementation:** [f16_to_extF80.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_extF80.c&lang=en#line-44)

Source: [softfloat.h:151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-151) · [LMX adapter: number.lm2:13536](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13536) · [f16_to_extF80.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_extF80.c&lang=en#line-44)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_6f7e94b216025de0"></a>
## `f16_to_extF80M`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `float16_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `@extFloat80_t` | Storage for the resulting floating-point value. † |

```c
void f16_to_extF80M ( float16_t , extFloat80_t * )
```

**Native result:** `void`.

**Call shape [`f16_to_extF80M`](../number.lm2#L14255):**

```lm2
number\float\softfloat\f16_to_extF80M(input_arg1 input_arg2)
```

**C implementation — source variants:** [f16_to_extF80M.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_extF80M.c&lang=en#line-46) · [f16_to_extF80M.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_extF80M.c&lang=en#line-55)

Source: [softfloat.h:154](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-154) · [LMX adapter: number.lm2:14249](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14249) · [f16_to_extF80M.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_extF80M.c&lang=en#line-46)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_3aed9e2361e75396"></a>
## `f16_to_f128`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `float16_t` | First numeric operand or source value of the conversion. † |

**LMX result type:** `float128_t`.

```c
float128_t f16_to_f128 ( float16_t )
```

**Native result:** `float128_t`.

**Call shape [`f16_to_f128`](../number.lm2#L13550):**

```lm2
number\float\softfloat\f16_to_f128(input_arg1)
```

**C implementation:** [f16_to_f128.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_f128.c&lang=en#line-44)

Source: [softfloat.h:152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-152) · [LMX adapter: number.lm2:13545](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13545) · [f16_to_f128.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_f128.c&lang=en#line-44)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_addf765250d37a86"></a>
## `f16_to_f128M`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `float16_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `@float128_t` | Storage for the resulting floating-point value. † |

```c
void f16_to_f128M ( float16_t , float128_t * )
```

**Native result:** `void`.

**Call shape [`f16_to_f128M`](../number.lm2#L14266):**

```lm2
number\float\softfloat\f16_to_f128M(input_arg1 input_arg2)
```

**C implementation — source variants:** [f16_to_f128M.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_f128M.c&lang=en#line-46) · [f16_to_f128M.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_f128M.c&lang=en#line-55)

Source: [softfloat.h:155](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-155) · [LMX adapter: number.lm2:14260](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14260) · [f16_to_f128M.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_f128M.c&lang=en#line-46)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_37a8588cd062157d"></a>
## `f16_to_f32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `float16_t` | First numeric operand or source value of the conversion. † |

**LMX result type:** `float32_t`.

```c
float32_t f16_to_f32 ( float16_t )
```

**Native result:** `float32_t`.

**Call shape [`f16_to_f32`](../number.lm2#L13559):**

```lm2
number\float\softfloat\f16_to_f32(input_arg1)
```

**C implementation:** [f16_to_f32.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_f32.c&lang=en#line-44)

Source: [softfloat.h:148](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-148) · [LMX adapter: number.lm2:13554](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13554) · [f16_to_f32.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_f32.c&lang=en#line-44)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_5cf6d280930e7ffd"></a>
## `f16_to_f64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `float16_t` | First numeric operand or source value of the conversion. † |

**LMX result type:** `float64_t`.

```c
float64_t f16_to_f64 ( float16_t )
```

**Native result:** `float64_t`.

**Call shape [`f16_to_f64`](../number.lm2#L13568):**

```lm2
number\float\softfloat\f16_to_f64(input_arg1)
```

**C implementation:** [f16_to_f64.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_f64.c&lang=en#line-44)

Source: [softfloat.h:149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-149) · [LMX adapter: number.lm2:13563](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13563) · [f16_to_f64.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_f64.c&lang=en#line-44)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_e47e41f55af57379"></a>
## `f16_to_i32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `float16_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `uint_fast8_t` | Rounding mode applied to the conversion or rounding operation. † |
| `arg3` | `native_bool` | Whether an inexact result sets the floating-point inexact exception flag. † |

**LMX result type:** `int_fast32_t`.

```c
int_fast32_t f16_to_i32 ( float16_t , uint_fast8_t , bool )
```

**Native result:** `int_fast32_t`.

**Call shape [`f16_to_i32`](../number.lm2#L14293):**

```lm2
number\float\softfloat\f16_to_i32(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [f16_to_i32.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_i32.c&lang=en#line-44)

Source: [softfloat.h:142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-142) · [LMX adapter: number.lm2:14284](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14284) · [f16_to_i32.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_i32.c&lang=en#line-44) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=en#line-88)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_aafbfef62f72b831"></a>
## `f16_to_i32_r_minMag`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `float16_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `native_bool` | Whether an inexact result sets the floating-point inexact exception flag. † |

**LMX result type:** `int_fast32_t`.

```c
int_fast32_t f16_to_i32_r_minMag ( float16_t , bool )
```

**Native result:** `int_fast32_t`.

**Call shape [`f16_to_i32_r_minMag`](../number.lm2#L14211):**

```lm2
number\float\softfloat\f16_to_i32_r_minMag(input_arg1 input_arg2)
```

**C implementation:** [f16_to_i32_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_i32_r_minMag.c&lang=en#line-44)

Source: [softfloat.h:146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-146) · [LMX adapter: number.lm2:14204](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14204) · [f16_to_i32_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_i32_r_minMag.c&lang=en#line-44) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=en#line-88)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_652e1bb744d6692f"></a>
## `f16_to_i64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `float16_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `uint_fast8_t` | Rounding mode applied to the conversion or rounding operation. † |
| `arg3` | `native_bool` | Whether an inexact result sets the floating-point inexact exception flag. † |

**LMX result type:** `int_fast64_t`.

```c
int_fast64_t f16_to_i64 ( float16_t , uint_fast8_t , bool )
```

**Native result:** `int_fast64_t`.

**Call shape [`f16_to_i64`](../number.lm2#L14306):**

```lm2
number\float\softfloat\f16_to_i64(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [f16_to_i64.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_i64.c&lang=en#line-44)

Source: [softfloat.h:143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-143) · [LMX adapter: number.lm2:14297](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14297) · [f16_to_i64.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_i64.c&lang=en#line-44) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=en#line-88)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_eec5038a3ae861d2"></a>
## `f16_to_i64_r_minMag`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `float16_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `native_bool` | Whether an inexact result sets the floating-point inexact exception flag. † |

**LMX result type:** `int_fast64_t`.

```c
int_fast64_t f16_to_i64_r_minMag ( float16_t , bool )
```

**Native result:** `int_fast64_t`.

**Call shape [`f16_to_i64_r_minMag`](../number.lm2#L14222):**

```lm2
number\float\softfloat\f16_to_i64_r_minMag(input_arg1 input_arg2)
```

**C implementation:** [f16_to_i64_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_i64_r_minMag.c&lang=en#line-44)

Source: [softfloat.h:147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-147) · [LMX adapter: number.lm2:14215](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14215) · [f16_to_i64_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_i64_r_minMag.c&lang=en#line-44) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=en#line-88)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_1a798365d89d4c60"></a>
## `f16_to_ui32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `float16_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `uint_fast8_t` | Rounding mode applied to the conversion or rounding operation. † |
| `arg3` | `native_bool` | Whether an inexact result sets the floating-point inexact exception flag. † |

**LMX result type:** `uint_fast32_t`.

```c
uint_fast32_t f16_to_ui32 ( float16_t , uint_fast8_t , bool )
```

**Native result:** `uint_fast32_t`.

**Call shape [`f16_to_ui32`](../number.lm2#L14319):**

```lm2
number\float\softfloat\f16_to_ui32(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [f16_to_ui32.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_ui32.c&lang=en#line-44)

Source: [softfloat.h:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-140) · [LMX adapter: number.lm2:14310](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14310) · [f16_to_ui32.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_ui32.c&lang=en#line-44) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=en#line-88)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_18fc02fb3415981c"></a>
## `f16_to_ui32_r_minMag`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `float16_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `native_bool` | Whether an inexact result sets the floating-point inexact exception flag. † |

**LMX result type:** `uint_fast32_t`.

```c
uint_fast32_t f16_to_ui32_r_minMag ( float16_t , bool )
```

**Native result:** `uint_fast32_t`.

**Call shape [`f16_to_ui32_r_minMag`](../number.lm2#L14233):**

```lm2
number\float\softfloat\f16_to_ui32_r_minMag(input_arg1 input_arg2)
```

**C implementation:** [f16_to_ui32_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_ui32_r_minMag.c&lang=en#line-44)

Source: [softfloat.h:144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-144) · [LMX adapter: number.lm2:14226](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14226) · [f16_to_ui32_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_ui32_r_minMag.c&lang=en#line-44) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=en#line-88)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_056677fc1f126126"></a>
## `f16_to_ui64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `float16_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `uint_fast8_t` | Rounding mode applied to the conversion or rounding operation. † |
| `arg3` | `native_bool` | Whether an inexact result sets the floating-point inexact exception flag. † |

**LMX result type:** `uint_fast64_t`.

```c
uint_fast64_t f16_to_ui64 ( float16_t , uint_fast8_t , bool )
```

**Native result:** `uint_fast64_t`.

**Call shape [`f16_to_ui64`](../number.lm2#L14332):**

```lm2
number\float\softfloat\f16_to_ui64(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [f16_to_ui64.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_ui64.c&lang=en#line-44)

Source: [softfloat.h:141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-141) · [LMX adapter: number.lm2:14323](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14323) · [f16_to_ui64.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_ui64.c&lang=en#line-44) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=en#line-88)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_7a84325ff4a13c28"></a>
## `f16_to_ui64_r_minMag`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `float16_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `native_bool` | Whether an inexact result sets the floating-point inexact exception flag. † |

**LMX result type:** `uint_fast64_t`.

```c
uint_fast64_t f16_to_ui64_r_minMag ( float16_t , bool )
```

**Native result:** `uint_fast64_t`.

**Call shape [`f16_to_ui64_r_minMag`](../number.lm2#L14244):**

```lm2
number\float\softfloat\f16_to_ui64_r_minMag(input_arg1 input_arg2)
```

**C implementation:** [f16_to_ui64_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_ui64_r_minMag.c&lang=en#line-44)

Source: [softfloat.h:145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-145) · [LMX adapter: number.lm2:14237](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14237) · [f16_to_ui64_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_ui64_r_minMag.c&lang=en#line-44) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=en#line-88)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_1c243ee297004c7e"></a>
## `f32_add`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `float32_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `float32_t` | Second numeric operand of the arithmetic or comparison operation. † |

**LMX result type:** `float32_t`.

```c
float32_t f32_add ( float32_t , float32_t )
```

**Native result:** `float32_t`.

**Call shape [`f32_add`](../number.lm2#L13608):**

```lm2
number\float\softfloat\f32_add(input_arg1 input_arg2)
```

<a id="worked-capi_1c243ee297004c7e"></a>
**LMX example · `f32_add`**

Collect the inputs of `f32_add` in one method description.

```lm2
ReadF32Add:
    number\float\softfloat\float32_t: inputFloat32T1
    number\float\softfloat\float32_t: inputFloat32T2
    return: number\float\softfloat\float32_t
    run:
        return: number\float\softfloat\f32_add(inputFloat32T1 inputFloat32T2)
```

Calling `run` yields a `float32_t` value that another method of the same input type can receive.

**C implementation:** [f32_add.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_add.c&lang=en#line-43)

Source: [softfloat.h:192](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-192) · [LMX adapter: number.lm2:13601](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13601) · [f32_add.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_add.c&lang=en#line-43)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_906bc918952e7d7c"></a>
## `f32_div`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `float32_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `float32_t` | Second numeric operand of the arithmetic or comparison operation. † |

**LMX result type:** `float32_t`.

```c
float32_t f32_div ( float32_t , float32_t )
```

**Native result:** `float32_t`.

**Call shape [`f32_div`](../number.lm2#L13614):**

```lm2
number\float\softfloat\f32_div(input_arg1 input_arg2)
```

**C implementation:** [f32_div.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_div.c&lang=en#line-44)

Source: [softfloat.h:196](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-196) · [LMX adapter: number.lm2:13601](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13601) · [f32_div.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_div.c&lang=en#line-44)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_fd52152f1afd7d6e"></a>
## `f32_eq`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `float32_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `float32_t` | Second numeric operand of the arithmetic or comparison operation. † |

**LMX result type:** `native_bool`.

```c
bool f32_eq ( float32_t , float32_t )
```

**Native result:** `bool`.

**Call shape [`f32_eq`](../number.lm2#L13656):**

```lm2
number\float\softfloat\f32_eq(input_arg1 input_arg2)
```

**C implementation:** [f32_eq.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_eq.c&lang=en#line-44)

Source: [softfloat.h:199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-199) · [LMX adapter: number.lm2:13649](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13649) · [f32_eq.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_eq.c&lang=en#line-44)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_0de97c8e36c23621"></a>
## `f32_eq_signaling`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `float32_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `float32_t` | Second numeric operand of the arithmetic or comparison operation. † |

**LMX result type:** `native_bool`.

```c
bool f32_eq_signaling ( float32_t , float32_t )
```

**Native result:** `bool`.

**Call shape [`f32_eq_signaling`](../number.lm2#L13662):**

```lm2
number\float\softfloat\f32_eq_signaling(input_arg1 input_arg2)
```

**C implementation:** [f32_eq_signaling.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_eq_signaling.c&lang=en#line-43)

Source: [softfloat.h:202](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-202) · [LMX adapter: number.lm2:13649](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13649) · [f32_eq_signaling.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_eq_signaling.c&lang=en#line-43)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_85f75ff6579b686d"></a>
## `f32_isSignalingNaN`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `float32_t` | First numeric operand or source value of the conversion. † |

**LMX result type:** `native_bool`.

```c
bool f32_isSignalingNaN ( float32_t )
```

**Native result:** `bool`.

**Call shape [`f32_isSignalingNaN`](../number.lm2#L13731):**

```lm2
number\float\softfloat\f32_isSignalingNaN(input_arg1)
```

<a id="worked-capi_85f75ff6579b686d"></a>
**LMX example · `f32_isSignalingNaN`**

Record the answer from `f32_isSignalingNaN` and count true results.

```lm2
int: matches := 0
native_bool: flag := number\float\softfloat\f32_isSignalingNaN(inputFloat32T1)
if: flag
    matches += 1
```

After this call the count is 1 for true and 0 for false.

**C implementation:** [f32_isSignalingNaN.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_isSignalingNaN.c&lang=en#line-43)

Source: [softfloat.h:205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-205) · [LMX adapter: number.lm2:13726](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13726) · [f32_isSignalingNaN.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_isSignalingNaN.c&lang=en#line-43)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_7f0c90ad9c95c5e7"></a>
## `f32_le`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `float32_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `float32_t` | Second numeric operand of the arithmetic or comparison operation. † |

**LMX result type:** `native_bool`.

```c
bool f32_le ( float32_t , float32_t )
```

**Native result:** `bool`.

**Call shape [`f32_le`](../number.lm2#L13668):**

```lm2
number\float\softfloat\f32_le(input_arg1 input_arg2)
```

**C implementation:** [f32_le.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_le.c&lang=en#line-43)

Source: [softfloat.h:200](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-200) · [LMX adapter: number.lm2:13649](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13649) · [f32_le.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_le.c&lang=en#line-43)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_b381e09c412785d5"></a>
## `f32_le_quiet`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `float32_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `float32_t` | Second numeric operand of the arithmetic or comparison operation. † |

**LMX result type:** `native_bool`.

```c
bool f32_le_quiet ( float32_t , float32_t )
```

**Native result:** `bool`.

**Call shape [`f32_le_quiet`](../number.lm2#L13674):**

```lm2
number\float\softfloat\f32_le_quiet(input_arg1 input_arg2)
```

**C implementation:** [f32_le_quiet.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_le_quiet.c&lang=en#line-44)

Source: [softfloat.h:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-203) · [LMX adapter: number.lm2:13649](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13649) · [f32_le_quiet.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_le_quiet.c&lang=en#line-44)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_514e1c00bc14146b"></a>
## `f32_lt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `float32_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `float32_t` | Second numeric operand of the arithmetic or comparison operation. † |

**LMX result type:** `native_bool`.

```c
bool f32_lt ( float32_t , float32_t )
```

**Native result:** `bool`.

**Call shape [`f32_lt`](../number.lm2#L13680):**

```lm2
number\float\softfloat\f32_lt(input_arg1 input_arg2)
```

**C implementation:** [f32_lt.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_lt.c&lang=en#line-43)

Source: [softfloat.h:201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-201) · [LMX adapter: number.lm2:13649](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13649) · [f32_lt.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_lt.c&lang=en#line-43)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_afcb79a64d31dccf"></a>
## `f32_lt_quiet`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `float32_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `float32_t` | Second numeric operand of the arithmetic or comparison operation. † |

**LMX result type:** `native_bool`.

```c
bool f32_lt_quiet ( float32_t , float32_t )
```

**Native result:** `bool`.

**Call shape [`f32_lt_quiet`](../number.lm2#L13686):**

```lm2
number\float\softfloat\f32_lt_quiet(input_arg1 input_arg2)
```

**C implementation:** [f32_lt_quiet.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_lt_quiet.c&lang=en#line-44)

Source: [softfloat.h:204](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-204) · [LMX adapter: number.lm2:13649](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13649) · [f32_lt_quiet.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_lt_quiet.c&lang=en#line-44)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_6610eaaa4e6c7374"></a>
## `f32_mul`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `float32_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `float32_t` | Second numeric operand of the arithmetic or comparison operation. † |

**LMX result type:** `float32_t`.

```c
float32_t f32_mul ( float32_t , float32_t )
```

**Native result:** `float32_t`.

**Call shape [`f32_mul`](../number.lm2#L13620):**

```lm2
number\float\softfloat\f32_mul(input_arg1 input_arg2)
```

**C implementation:** [f32_mul.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_mul.c&lang=en#line-44)

Source: [softfloat.h:194](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-194) · [LMX adapter: number.lm2:13601](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13601) · [f32_mul.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_mul.c&lang=en#line-44)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_134c0c119f596a27"></a>
## `f32_mulAdd`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `float32_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `float32_t` | Second numeric operand of the arithmetic or comparison operation. † |
| `arg3` | `float32_t` | Addend of the fused multiply-add operation. † |

**LMX result type:** `float32_t`.

```c
float32_t f32_mulAdd ( float32_t , float32_t , float32_t )
```

**Native result:** `float32_t`.

**Call shape [`f32_mulAdd`](../number.lm2#L13645):**

```lm2
number\float\softfloat\f32_mulAdd(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [f32_mulAdd.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_mulAdd.c&lang=en#line-42)

Source: [softfloat.h:195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-195) · [LMX adapter: number.lm2:13636](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13636) · [f32_mulAdd.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_mulAdd.c&lang=en#line-42)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_38a8e6fe8acdfb48"></a>
## `f32_rem`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `float32_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `float32_t` | Second numeric operand of the arithmetic or comparison operation. † |

**LMX result type:** `float32_t`.

```c
float32_t f32_rem ( float32_t , float32_t )
```

**Native result:** `float32_t`.

**Call shape [`f32_rem`](../number.lm2#L13626):**

```lm2
number\float\softfloat\f32_rem(input_arg1 input_arg2)
```

**C implementation:** [f32_rem.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_rem.c&lang=en#line-44)

Source: [softfloat.h:197](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-197) · [LMX adapter: number.lm2:13601](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13601) · [f32_rem.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_rem.c&lang=en#line-44)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_4994121b4e3246b2"></a>
## `f32_roundToInt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `float32_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `uint_fast8_t` | Rounding mode applied to the conversion or rounding operation. † |
| `arg3` | `native_bool` | Whether an inexact result sets the floating-point inexact exception flag. † |

**LMX result type:** `float32_t`.

```c
float32_t f32_roundToInt ( float32_t , uint_fast8_t , bool )
```

**Native result:** `float32_t`.

**Call shape [`f32_roundToInt`](../number.lm2#L14413):**

```lm2
number\float\softfloat\f32_roundToInt(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [f32_roundToInt.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_roundToInt.c&lang=en#line-44)

Source: [softfloat.h:191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-191) · [LMX adapter: number.lm2:14404](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14404) · [f32_roundToInt.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_roundToInt.c&lang=en#line-44) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=en#line-88)

**Further reading:** [DevDocs: Numeric conversions (related C reference)](https://devdocs.io/c/language/conversion) · [Wikipedia: Rounding](https://en.wikipedia.org/wiki/Rounding) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_da15f789be9e1d22"></a>
## `f32_sqrt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `float32_t` | First numeric operand or source value of the conversion. † |

**LMX result type:** `float32_t`.

```c
float32_t f32_sqrt ( float32_t )
```

**Native result:** `float32_t`.

**Call shape [`f32_sqrt`](../number.lm2#L13597):**

```lm2
number\float\softfloat\f32_sqrt(input_arg1)
```

**C implementation:** [f32_sqrt.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_sqrt.c&lang=en#line-44)

Source: [softfloat.h:198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-198) · [LMX adapter: number.lm2:13592](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13592) · [f32_sqrt.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_sqrt.c&lang=en#line-44)

**Further reading:** [DevDocs: sqrt (related C operation)](https://devdocs.io/c/numeric/math/sqrt) · [Wikipedia: Nth root](https://en.wikipedia.org/wiki/Nth_root) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_59569f001979613b"></a>
## `f32_sub`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `float32_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `float32_t` | Second numeric operand of the arithmetic or comparison operation. † |

**LMX result type:** `float32_t`.

```c
float32_t f32_sub ( float32_t , float32_t )
```

**Native result:** `float32_t`.

**Call shape [`f32_sub`](../number.lm2#L13632):**

```lm2
number\float\softfloat\f32_sub(input_arg1 input_arg2)
```

**C implementation:** [f32_sub.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_sub.c&lang=en#line-43)

Source: [softfloat.h:193](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-193) · [LMX adapter: number.lm2:13601](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13601) · [f32_sub.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_sub.c&lang=en#line-43)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_849c49e7bb0fc719"></a>
## `f32_to_extF80`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `float32_t` | First numeric operand or source value of the conversion. † |

**LMX result type:** `extFloat80_t`.

```c
extFloat80_t f32_to_extF80 ( float32_t )
```

**Native result:** `extFloat80_t`.

**Call shape [`f32_to_extF80`](../number.lm2#L13695):**

```lm2
number\float\softfloat\f32_to_extF80(input_arg1)
```

**C implementation:** [f32_to_extF80.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_extF80.c&lang=en#line-44)

Source: [softfloat.h:186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-186) · [LMX adapter: number.lm2:13690](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13690) · [f32_to_extF80.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_extF80.c&lang=en#line-44)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_66e23123cc04b97a"></a>
## `f32_to_extF80M`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `float32_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `@extFloat80_t` | Storage for the resulting floating-point value. † |

```c
void f32_to_extF80M ( float32_t , extFloat80_t * )
```

**Native result:** `void`.

**Call shape [`f32_to_extF80M`](../number.lm2#L14388):**

```lm2
number\float\softfloat\f32_to_extF80M(input_arg1 input_arg2)
```

**C implementation — source variants:** [f32_to_extF80M.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_extF80M.c&lang=en#line-46) · [f32_to_extF80M.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_extF80M.c&lang=en#line-55)

Source: [softfloat.h:189](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-189) · [LMX adapter: number.lm2:14382](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14382) · [f32_to_extF80M.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_extF80M.c&lang=en#line-46)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_3e1627ba868a04fc"></a>
## `f32_to_f128`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `float32_t` | First numeric operand or source value of the conversion. † |

**LMX result type:** `float128_t`.

```c
float128_t f32_to_f128 ( float32_t )
```

**Native result:** `float128_t`.

**Call shape [`f32_to_f128`](../number.lm2#L13704):**

```lm2
number\float\softfloat\f32_to_f128(input_arg1)
```

**C implementation:** [f32_to_f128.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_f128.c&lang=en#line-44)

Source: [softfloat.h:187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-187) · [LMX adapter: number.lm2:13699](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13699) · [f32_to_f128.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_f128.c&lang=en#line-44)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_89df8c77abc0ff83"></a>
## `f32_to_f128M`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `float32_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `@float128_t` | Storage for the resulting floating-point value. † |

```c
void f32_to_f128M ( float32_t , float128_t * )
```

**Native result:** `void`.

**Call shape [`f32_to_f128M`](../number.lm2#L14399):**

```lm2
number\float\softfloat\f32_to_f128M(input_arg1 input_arg2)
```

**C implementation — source variants:** [f32_to_f128M.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_f128M.c&lang=en#line-46) · [f32_to_f128M.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_f128M.c&lang=en#line-55)

Source: [softfloat.h:190](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-190) · [LMX adapter: number.lm2:14393](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14393) · [f32_to_f128M.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_f128M.c&lang=en#line-46)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_28aad585384401b0"></a>
## `f32_to_f16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `float32_t` | First numeric operand or source value of the conversion. † |

**LMX result type:** `float16_t`.

```c
float16_t f32_to_f16 ( float32_t )
```

**Native result:** `float16_t`.

**Call shape [`f32_to_f16`](../number.lm2#L13713):**

```lm2
number\float\softfloat\f32_to_f16(input_arg1)
```

<a id="worked-capi_28aad585384401b0"></a>
**LMX example · `f32_to_f16`**

Collect the inputs of `f32_to_f16` in one method description.

```lm2
ReadF32ToF16:
    number\float\softfloat\float32_t: inputFloat32T1
    return: number\float\softfloat\float16_t
    run:
        return: number\float\softfloat\f32_to_f16(inputFloat32T1)
```

Calling `run` yields a `float16_t` value that another method of the same input type can receive.

**C implementation:** [f32_to_f16.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_f16.c&lang=en#line-44)

Source: [softfloat.h:183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-183) · [LMX adapter: number.lm2:13708](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13708) · [f32_to_f16.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_f16.c&lang=en#line-44)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_7db3420859b1d046"></a>
## `f32_to_f64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `float32_t` | First numeric operand or source value of the conversion. † |

**LMX result type:** `float64_t`.

```c
float64_t f32_to_f64 ( float32_t )
```

**Native result:** `float64_t`.

**Call shape [`f32_to_f64`](../number.lm2#L13722):**

```lm2
number\float\softfloat\f32_to_f64(input_arg1)
```

**C implementation:** [f32_to_f64.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_f64.c&lang=en#line-44)

Source: [softfloat.h:184](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-184) · [LMX adapter: number.lm2:13717](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13717) · [f32_to_f64.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_f64.c&lang=en#line-44)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_0b828faba2b87286"></a>
## `f32_to_i32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `float32_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `uint_fast8_t` | Rounding mode applied to the conversion or rounding operation. † |
| `arg3` | `native_bool` | Whether an inexact result sets the floating-point inexact exception flag. † |

**LMX result type:** `int_fast32_t`.

```c
int_fast32_t f32_to_i32 ( float32_t , uint_fast8_t , bool )
```

**Native result:** `int_fast32_t`.

**Call shape [`f32_to_i32`](../number.lm2#L14426):**

```lm2
number\float\softfloat\f32_to_i32(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [f32_to_i32.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_i32.c&lang=en#line-44)

Source: [softfloat.h:177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-177) · [LMX adapter: number.lm2:14417](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14417) · [f32_to_i32.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_i32.c&lang=en#line-44) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=en#line-88)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_63eb69b936060ee4"></a>
## `f32_to_i32_r_minMag`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `float32_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `native_bool` | Whether an inexact result sets the floating-point inexact exception flag. † |

**LMX result type:** `int_fast32_t`.

```c
int_fast32_t f32_to_i32_r_minMag ( float32_t , bool )
```

**Native result:** `int_fast32_t`.

**Call shape [`f32_to_i32_r_minMag`](../number.lm2#L14344):**

```lm2
number\float\softfloat\f32_to_i32_r_minMag(input_arg1 input_arg2)
```

**C implementation:** [f32_to_i32_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_i32_r_minMag.c&lang=en#line-44)

Source: [softfloat.h:181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-181) · [LMX adapter: number.lm2:14337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14337) · [f32_to_i32_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_i32_r_minMag.c&lang=en#line-44) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=en#line-88)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_ddb89d6aa8b44a28"></a>
## `f32_to_i64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `float32_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `uint_fast8_t` | Rounding mode applied to the conversion or rounding operation. † |
| `arg3` | `native_bool` | Whether an inexact result sets the floating-point inexact exception flag. † |

**LMX result type:** `int_fast64_t`.

```c
int_fast64_t f32_to_i64 ( float32_t , uint_fast8_t , bool )
```

**Native result:** `int_fast64_t`.

**Call shape [`f32_to_i64`](../number.lm2#L14439):**

```lm2
number\float\softfloat\f32_to_i64(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [f32_to_i64.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_i64.c&lang=en#line-44)

Source: [softfloat.h:178](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-178) · [LMX adapter: number.lm2:14430](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14430) · [f32_to_i64.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_i64.c&lang=en#line-44) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=en#line-88)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_3f52f440eb3a21f2"></a>
## `f32_to_i64_r_minMag`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `float32_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `native_bool` | Whether an inexact result sets the floating-point inexact exception flag. † |

**LMX result type:** `int_fast64_t`.

```c
int_fast64_t f32_to_i64_r_minMag ( float32_t , bool )
```

**Native result:** `int_fast64_t`.

**Call shape [`f32_to_i64_r_minMag`](../number.lm2#L14355):**

```lm2
number\float\softfloat\f32_to_i64_r_minMag(input_arg1 input_arg2)
```

**C implementation:** [f32_to_i64_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_i64_r_minMag.c&lang=en#line-44)

Source: [softfloat.h:182](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-182) · [LMX adapter: number.lm2:14348](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14348) · [f32_to_i64_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_i64_r_minMag.c&lang=en#line-44) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=en#line-88)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_2028477b5d6154df"></a>
## `f32_to_ui32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `float32_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `uint_fast8_t` | Rounding mode applied to the conversion or rounding operation. † |
| `arg3` | `native_bool` | Whether an inexact result sets the floating-point inexact exception flag. † |

**LMX result type:** `uint_fast32_t`.

```c
uint_fast32_t f32_to_ui32 ( float32_t , uint_fast8_t , bool )
```

**Native result:** `uint_fast32_t`.

**Call shape [`f32_to_ui32`](../number.lm2#L14452):**

```lm2
number\float\softfloat\f32_to_ui32(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [f32_to_ui32.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_ui32.c&lang=en#line-44)

Source: [softfloat.h:175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-175) · [LMX adapter: number.lm2:14443](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14443) · [f32_to_ui32.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_ui32.c&lang=en#line-44) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=en#line-88)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_98a289244468c645"></a>
## `f32_to_ui32_r_minMag`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `float32_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `native_bool` | Whether an inexact result sets the floating-point inexact exception flag. † |

**LMX result type:** `uint_fast32_t`.

```c
uint_fast32_t f32_to_ui32_r_minMag ( float32_t , bool )
```

**Native result:** `uint_fast32_t`.

**Call shape [`f32_to_ui32_r_minMag`](../number.lm2#L14366):**

```lm2
number\float\softfloat\f32_to_ui32_r_minMag(input_arg1 input_arg2)
```

**C implementation:** [f32_to_ui32_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_ui32_r_minMag.c&lang=en#line-44)

Source: [softfloat.h:179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-179) · [LMX adapter: number.lm2:14359](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14359) · [f32_to_ui32_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_ui32_r_minMag.c&lang=en#line-44) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=en#line-88)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_d8aa5f118dccb1ad"></a>
## `f32_to_ui64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `float32_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `uint_fast8_t` | Rounding mode applied to the conversion or rounding operation. † |
| `arg3` | `native_bool` | Whether an inexact result sets the floating-point inexact exception flag. † |

**LMX result type:** `uint_fast64_t`.

```c
uint_fast64_t f32_to_ui64 ( float32_t , uint_fast8_t , bool )
```

**Native result:** `uint_fast64_t`.

**Call shape [`f32_to_ui64`](../number.lm2#L14465):**

```lm2
number\float\softfloat\f32_to_ui64(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [f32_to_ui64.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_ui64.c&lang=en#line-44)

Source: [softfloat.h:176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-176) · [LMX adapter: number.lm2:14456](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14456) · [f32_to_ui64.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_ui64.c&lang=en#line-44) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=en#line-88)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_236609e67e664ff8"></a>
## `f32_to_ui64_r_minMag`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `float32_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `native_bool` | Whether an inexact result sets the floating-point inexact exception flag. † |

**LMX result type:** `uint_fast64_t`.

```c
uint_fast64_t f32_to_ui64_r_minMag ( float32_t , bool )
```

**Native result:** `uint_fast64_t`.

**Call shape [`f32_to_ui64_r_minMag`](../number.lm2#L14377):**

```lm2
number\float\softfloat\f32_to_ui64_r_minMag(input_arg1 input_arg2)
```

**C implementation:** [f32_to_ui64_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_ui64_r_minMag.c&lang=en#line-44)

Source: [softfloat.h:180](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-180) · [LMX adapter: number.lm2:14370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14370) · [f32_to_ui64_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_ui64_r_minMag.c&lang=en#line-44) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=en#line-88)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_6be15be8fda95332"></a>
## `f64_add`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `float64_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `float64_t` | Second numeric operand of the arithmetic or comparison operation. † |

**LMX result type:** `float64_t`.

```c
float64_t f64_add ( float64_t , float64_t )
```

**Native result:** `float64_t`.

**Call shape [`f64_add`](../number.lm2#L13762):**

```lm2
number\float\softfloat\f64_add(input_arg1 input_arg2)
```

<a id="worked-capi_6be15be8fda95332"></a>
**LMX example · `f64_add`**

Collect the inputs of `f64_add` in one method description.

```lm2
ReadF64Add:
    number\float\softfloat\float64_t: inputFloat64T1
    number\float\softfloat\float64_t: inputFloat64T2
    return: number\float\softfloat\float64_t
    run:
        return: number\float\softfloat\f64_add(inputFloat64T1 inputFloat64T2)
```

Calling `run` yields a `float64_t` value that another method of the same input type can receive.

**C implementation:** [f64_add.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_add.c&lang=en#line-43)

Source: [softfloat.h:227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-227) · [LMX adapter: number.lm2:13755](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13755) · [f64_add.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_add.c&lang=en#line-43)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

<a id="scenario-more_science_ieee_addition_flags"></a>
**Exact addition and IEEE 754 rounding flags**

Add 1.5 and 2.25 in software binary64. Then add 1 and 2⁻⁵³ with nearest-even rounding: this is exactly halfway between adjacent values.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/extensions/numeric_extra_softfloat.lm2"

IeeeAdditionFlags:
    return: int
    run:
        uint_fast8_t: old_mode := SoftFloatNative\roundingMode()
        uint_fast8_t: old_flags := SoftFloatNative\exceptionFlags()
        SoftFloatNative\setRoundingMode(SoftFloatNative\roundToNearestEven())
        SoftFloatNative\setExceptionFlags(0)
        number\float\softfloat\float64_t: a
        number\float\softfloat\float64_t: b
        a\v := 0x3ff8000000000000
        b\v := 0x4002000000000000
        number\float\softfloat\float64_t: sum := number\float\f64_add(a b)
        Standard\assert(sum\v = 0x400e000000000000 && SoftFloatNative\exceptionFlags() = 0)
        a\v := 0x3ff0000000000000
        b\v := 0x3ca0000000000000
        sum := number\float\f64_add(a b)
        Standard\assert(sum\v = a\v && SoftFloatNative\exceptionFlags() = SoftFloatNative\inexactFlag())
        SoftFloatNative\setRoundingMode(old_mode)
        SoftFloatNative\setExceptionFlags(old_flags)
        Standard\puts("binary64: 1.5 + 2.25 = 3.75; 1 + 2^-53 rounds to 1 with Inexact")
        return: 0
```

The first sum is 3.75 with no exceptions. The second rounds to 1 and sets Inexact; restore the previous rounding mode and flags afterward.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_ieee_addition_flags.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_ieee_addition_flags.lm3&lang=en&ref=main#line-1)


<a id="method-capi_d4957181f28596f8"></a>
## `f64_div`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `float64_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `float64_t` | Second numeric operand of the arithmetic or comparison operation. † |

**LMX result type:** `float64_t`.

```c
float64_t f64_div ( float64_t , float64_t )
```

**Native result:** `float64_t`.

**Call shape [`f64_div`](../number.lm2#L13768):**

```lm2
number\float\softfloat\f64_div(input_arg1 input_arg2)
```

**C implementation:** [f64_div.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_div.c&lang=en#line-44)

Source: [softfloat.h:231](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-231) · [LMX adapter: number.lm2:13755](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13755) · [f64_div.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_div.c&lang=en#line-44)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_313bcb4f4ad97903"></a>
## `f64_eq`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `float64_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `float64_t` | Second numeric operand of the arithmetic or comparison operation. † |

**LMX result type:** `native_bool`.

```c
bool f64_eq ( float64_t , float64_t )
```

**Native result:** `bool`.

**Call shape [`f64_eq`](../number.lm2#L13810):**

```lm2
number\float\softfloat\f64_eq(input_arg1 input_arg2)
```

**C implementation:** [f64_eq.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_eq.c&lang=en#line-44)

Source: [softfloat.h:234](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-234) · [LMX adapter: number.lm2:13803](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13803) · [f64_eq.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_eq.c&lang=en#line-44)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_74b0c44f609a993c"></a>
## `f64_eq_signaling`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `float64_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `float64_t` | Second numeric operand of the arithmetic or comparison operation. † |

**LMX result type:** `native_bool`.

```c
bool f64_eq_signaling ( float64_t , float64_t )
```

**Native result:** `bool`.

**Call shape [`f64_eq_signaling`](../number.lm2#L13816):**

```lm2
number\float\softfloat\f64_eq_signaling(input_arg1 input_arg2)
```

**C implementation:** [f64_eq_signaling.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_eq_signaling.c&lang=en#line-43)

Source: [softfloat.h:237](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-237) · [LMX adapter: number.lm2:13803](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13803) · [f64_eq_signaling.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_eq_signaling.c&lang=en#line-43)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_4e35b65da2f7a2ec"></a>
## `f64_isSignalingNaN`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `float64_t` | First numeric operand or source value of the conversion. † |

**LMX result type:** `native_bool`.

```c
bool f64_isSignalingNaN ( float64_t )
```

**Native result:** `bool`.

**Call shape [`f64_isSignalingNaN`](../number.lm2#L13885):**

```lm2
number\float\softfloat\f64_isSignalingNaN(input_arg1)
```

<a id="worked-capi_4e35b65da2f7a2ec"></a>
**LMX example · `f64_isSignalingNaN`**

Record the answer from `f64_isSignalingNaN` and count true results.

```lm2
int: matches := 0
native_bool: flag := number\float\softfloat\f64_isSignalingNaN(inputFloat64T1)
if: flag
    matches += 1
```

After this call the count is 1 for true and 0 for false.

**C implementation:** [f64_isSignalingNaN.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_isSignalingNaN.c&lang=en#line-43)

Source: [softfloat.h:240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-240) · [LMX adapter: number.lm2:13880](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13880) · [f64_isSignalingNaN.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_isSignalingNaN.c&lang=en#line-43)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_f724c59f96d68642"></a>
## `f64_le`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `float64_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `float64_t` | Second numeric operand of the arithmetic or comparison operation. † |

**LMX result type:** `native_bool`.

```c
bool f64_le ( float64_t , float64_t )
```

**Native result:** `bool`.

**Call shape [`f64_le`](../number.lm2#L13822):**

```lm2
number\float\softfloat\f64_le(input_arg1 input_arg2)
```

**C implementation:** [f64_le.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_le.c&lang=en#line-43)

Source: [softfloat.h:235](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-235) · [LMX adapter: number.lm2:13803](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13803) · [f64_le.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_le.c&lang=en#line-43)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_7989ee3a62904c78"></a>
## `f64_le_quiet`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `float64_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `float64_t` | Second numeric operand of the arithmetic or comparison operation. † |

**LMX result type:** `native_bool`.

```c
bool f64_le_quiet ( float64_t , float64_t )
```

**Native result:** `bool`.

**Call shape [`f64_le_quiet`](../number.lm2#L13828):**

```lm2
number\float\softfloat\f64_le_quiet(input_arg1 input_arg2)
```

**C implementation:** [f64_le_quiet.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_le_quiet.c&lang=en#line-44)

Source: [softfloat.h:238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-238) · [LMX adapter: number.lm2:13803](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13803) · [f64_le_quiet.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_le_quiet.c&lang=en#line-44)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_3fa1483a4dbf58de"></a>
## `f64_lt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `float64_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `float64_t` | Second numeric operand of the arithmetic or comparison operation. † |

**LMX result type:** `native_bool`.

```c
bool f64_lt ( float64_t , float64_t )
```

**Native result:** `bool`.

**Call shape [`f64_lt`](../number.lm2#L13834):**

```lm2
number\float\softfloat\f64_lt(input_arg1 input_arg2)
```

**C implementation:** [f64_lt.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_lt.c&lang=en#line-43)

Source: [softfloat.h:236](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-236) · [LMX adapter: number.lm2:13803](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13803) · [f64_lt.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_lt.c&lang=en#line-43)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_8e42d57607521465"></a>
## `f64_lt_quiet`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `float64_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `float64_t` | Second numeric operand of the arithmetic or comparison operation. † |

**LMX result type:** `native_bool`.

```c
bool f64_lt_quiet ( float64_t , float64_t )
```

**Native result:** `bool`.

**Call shape [`f64_lt_quiet`](../number.lm2#L13840):**

```lm2
number\float\softfloat\f64_lt_quiet(input_arg1 input_arg2)
```

**C implementation:** [f64_lt_quiet.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_lt_quiet.c&lang=en#line-44)

Source: [softfloat.h:239](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-239) · [LMX adapter: number.lm2:13803](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13803) · [f64_lt_quiet.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_lt_quiet.c&lang=en#line-44)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_9420b1b8c354b179"></a>
## `f64_mul`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `float64_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `float64_t` | Second numeric operand of the arithmetic or comparison operation. † |

**LMX result type:** `float64_t`.

```c
float64_t f64_mul ( float64_t , float64_t )
```

**Native result:** `float64_t`.

**Call shape [`f64_mul`](../number.lm2#L13774):**

```lm2
number\float\softfloat\f64_mul(input_arg1 input_arg2)
```

**C implementation:** [f64_mul.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_mul.c&lang=en#line-44)

Source: [softfloat.h:229](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-229) · [LMX adapter: number.lm2:13755](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13755) · [f64_mul.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_mul.c&lang=en#line-44)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_d1e7aa96cf23a65d"></a>
## `f64_mulAdd`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `float64_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `float64_t` | Second numeric operand of the arithmetic or comparison operation. † |
| `arg3` | `float64_t` | Addend of the fused multiply-add operation. † |

**LMX result type:** `float64_t`.

```c
float64_t f64_mulAdd ( float64_t , float64_t , float64_t )
```

**Native result:** `float64_t`.

**Call shape [`f64_mulAdd`](../number.lm2#L13799):**

```lm2
number\float\softfloat\f64_mulAdd(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [f64_mulAdd.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_mulAdd.c&lang=en#line-42)

Source: [softfloat.h:230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-230) · [LMX adapter: number.lm2:13790](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13790) · [f64_mulAdd.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_mulAdd.c&lang=en#line-42)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_8aa8e33ed3f113fd"></a>
## `f64_rem`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `float64_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `float64_t` | Second numeric operand of the arithmetic or comparison operation. † |

**LMX result type:** `float64_t`.

```c
float64_t f64_rem ( float64_t , float64_t )
```

**Native result:** `float64_t`.

**Call shape [`f64_rem`](../number.lm2#L13780):**

```lm2
number\float\softfloat\f64_rem(input_arg1 input_arg2)
```

**C implementation:** [f64_rem.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_rem.c&lang=en#line-44)

Source: [softfloat.h:232](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-232) · [LMX adapter: number.lm2:13755](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13755) · [f64_rem.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_rem.c&lang=en#line-44)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_4819eb8bf0337227"></a>
## `f64_roundToInt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `float64_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `uint_fast8_t` | Rounding mode applied to the conversion or rounding operation. † |
| `arg3` | `native_bool` | Whether an inexact result sets the floating-point inexact exception flag. † |

**LMX result type:** `float64_t`.

```c
float64_t f64_roundToInt ( float64_t , uint_fast8_t , bool )
```

**Native result:** `float64_t`.

**Call shape [`f64_roundToInt`](../number.lm2#L14546):**

```lm2
number\float\softfloat\f64_roundToInt(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [f64_roundToInt.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_roundToInt.c&lang=en#line-44)

Source: [softfloat.h:226](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-226) · [LMX adapter: number.lm2:14537](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14537) · [f64_roundToInt.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_roundToInt.c&lang=en#line-44) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=en#line-88)

**Further reading:** [DevDocs: Numeric conversions (related C reference)](https://devdocs.io/c/language/conversion) · [Wikipedia: Rounding](https://en.wikipedia.org/wiki/Rounding) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_f43747a304a4ec1f"></a>
## `f64_sqrt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `float64_t` | First numeric operand or source value of the conversion. † |

**LMX result type:** `float64_t`.

```c
float64_t f64_sqrt ( float64_t )
```

**Native result:** `float64_t`.

**Call shape [`f64_sqrt`](../number.lm2#L13751):**

```lm2
number\float\softfloat\f64_sqrt(input_arg1)
```

**C implementation:** [f64_sqrt.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_sqrt.c&lang=en#line-44)

Source: [softfloat.h:233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-233) · [LMX adapter: number.lm2:13746](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13746) · [f64_sqrt.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_sqrt.c&lang=en#line-44)

**Further reading:** [DevDocs: sqrt (related C operation)](https://devdocs.io/c/numeric/math/sqrt) · [Wikipedia: Nth root](https://en.wikipedia.org/wiki/Nth_root) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_1b5a96a2a6076c40"></a>
## `f64_sub`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `float64_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `float64_t` | Second numeric operand of the arithmetic or comparison operation. † |

**LMX result type:** `float64_t`.

```c
float64_t f64_sub ( float64_t , float64_t )
```

**Native result:** `float64_t`.

**Call shape [`f64_sub`](../number.lm2#L13786):**

```lm2
number\float\softfloat\f64_sub(input_arg1 input_arg2)
```

**C implementation:** [f64_sub.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_sub.c&lang=en#line-43)

Source: [softfloat.h:228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-228) · [LMX adapter: number.lm2:13755](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13755) · [f64_sub.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_sub.c&lang=en#line-43)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_38eafd6b6a8d08af"></a>
## `f64_to_extF80`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `float64_t` | First numeric operand or source value of the conversion. † |

**LMX result type:** `extFloat80_t`.

```c
extFloat80_t f64_to_extF80 ( float64_t )
```

**Native result:** `extFloat80_t`.

**Call shape [`f64_to_extF80`](../number.lm2#L13849):**

```lm2
number\float\softfloat\f64_to_extF80(input_arg1)
```

**C implementation:** [f64_to_extF80.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_extF80.c&lang=en#line-44)

Source: [softfloat.h:221](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-221) · [LMX adapter: number.lm2:13844](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13844) · [f64_to_extF80.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_extF80.c&lang=en#line-44)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_aca2746ce08ddcac"></a>
## `f64_to_extF80M`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `float64_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `@extFloat80_t` | Storage for the resulting floating-point value. † |

```c
void f64_to_extF80M ( float64_t , extFloat80_t * )
```

**Native result:** `void`.

**Call shape [`f64_to_extF80M`](../number.lm2#L14521):**

```lm2
number\float\softfloat\f64_to_extF80M(input_arg1 input_arg2)
```

**C implementation — source variants:** [f64_to_extF80M.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_extF80M.c&lang=en#line-46) · [f64_to_extF80M.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_extF80M.c&lang=en#line-55)

Source: [softfloat.h:224](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-224) · [LMX adapter: number.lm2:14515](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14515) · [f64_to_extF80M.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_extF80M.c&lang=en#line-46)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_ea491535809c2176"></a>
## `f64_to_f128`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `float64_t` | First numeric operand or source value of the conversion. † |

**LMX result type:** `float128_t`.

```c
float128_t f64_to_f128 ( float64_t )
```

**Native result:** `float128_t`.

**Call shape [`f64_to_f128`](../number.lm2#L13858):**

```lm2
number\float\softfloat\f64_to_f128(input_arg1)
```

**C implementation:** [f64_to_f128.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_f128.c&lang=en#line-44)

Source: [softfloat.h:222](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-222) · [LMX adapter: number.lm2:13853](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13853) · [f64_to_f128.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_f128.c&lang=en#line-44)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_3350cba54d40e24a"></a>
## `f64_to_f128M`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `float64_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `@float128_t` | Storage for the resulting floating-point value. † |

```c
void f64_to_f128M ( float64_t , float128_t * )
```

**Native result:** `void`.

**Call shape [`f64_to_f128M`](../number.lm2#L14532):**

```lm2
number\float\softfloat\f64_to_f128M(input_arg1 input_arg2)
```

**C implementation — source variants:** [f64_to_f128M.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_f128M.c&lang=en#line-46) · [f64_to_f128M.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_f128M.c&lang=en#line-55)

Source: [softfloat.h:225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-225) · [LMX adapter: number.lm2:14526](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14526) · [f64_to_f128M.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_f128M.c&lang=en#line-46)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_daba76c8b437021a"></a>
## `f64_to_f16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `float64_t` | First numeric operand or source value of the conversion. † |

**LMX result type:** `float16_t`.

```c
float16_t f64_to_f16 ( float64_t )
```

**Native result:** `float16_t`.

**Call shape [`f64_to_f16`](../number.lm2#L13867):**

```lm2
number\float\softfloat\f64_to_f16(input_arg1)
```

<a id="worked-capi_daba76c8b437021a"></a>
**LMX example · `f64_to_f16`**

Collect the inputs of `f64_to_f16` in one method description.

```lm2
ReadF64ToF16:
    number\float\softfloat\float64_t: inputFloat64T1
    return: number\float\softfloat\float16_t
    run:
        return: number\float\softfloat\f64_to_f16(inputFloat64T1)
```

Calling `run` yields a `float16_t` value that another method of the same input type can receive.

**C implementation:** [f64_to_f16.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_f16.c&lang=en#line-44)

Source: [softfloat.h:218](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-218) · [LMX adapter: number.lm2:13862](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13862) · [f64_to_f16.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_f16.c&lang=en#line-44)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_2469eaac1af29340"></a>
## `f64_to_f32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `float64_t` | First numeric operand or source value of the conversion. † |

**LMX result type:** `float32_t`.

```c
float32_t f64_to_f32 ( float64_t )
```

**Native result:** `float32_t`.

**Call shape [`f64_to_f32`](../number.lm2#L13876):**

```lm2
number\float\softfloat\f64_to_f32(input_arg1)
```

**C implementation:** [f64_to_f32.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_f32.c&lang=en#line-44)

Source: [softfloat.h:219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-219) · [LMX adapter: number.lm2:13871](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13871) · [f64_to_f32.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_f32.c&lang=en#line-44)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_b39fc24050b99e8f"></a>
## `f64_to_i32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `float64_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `uint_fast8_t` | Rounding mode applied to the conversion or rounding operation. † |
| `arg3` | `native_bool` | Whether an inexact result sets the floating-point inexact exception flag. † |

**LMX result type:** `int_fast32_t`.

```c
int_fast32_t f64_to_i32 ( float64_t , uint_fast8_t , bool )
```

**Native result:** `int_fast32_t`.

**Call shape [`f64_to_i32`](../number.lm2#L14559):**

```lm2
number\float\softfloat\f64_to_i32(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [f64_to_i32.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_i32.c&lang=en#line-44)

Source: [softfloat.h:212](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-212) · [LMX adapter: number.lm2:14550](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14550) · [f64_to_i32.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_i32.c&lang=en#line-44) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=en#line-88)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_4c7ece6c702a4992"></a>
## `f64_to_i32_r_minMag`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `float64_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `native_bool` | Whether an inexact result sets the floating-point inexact exception flag. † |

**LMX result type:** `int_fast32_t`.

```c
int_fast32_t f64_to_i32_r_minMag ( float64_t , bool )
```

**Native result:** `int_fast32_t`.

**Call shape [`f64_to_i32_r_minMag`](../number.lm2#L14477):**

```lm2
number\float\softfloat\f64_to_i32_r_minMag(input_arg1 input_arg2)
```

**C implementation:** [f64_to_i32_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_i32_r_minMag.c&lang=en#line-44)

Source: [softfloat.h:216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-216) · [LMX adapter: number.lm2:14470](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14470) · [f64_to_i32_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_i32_r_minMag.c&lang=en#line-44) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=en#line-88)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_54311251a136ed87"></a>
## `f64_to_i64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `float64_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `uint_fast8_t` | Rounding mode applied to the conversion or rounding operation. † |
| `arg3` | `native_bool` | Whether an inexact result sets the floating-point inexact exception flag. † |

**LMX result type:** `int_fast64_t`.

```c
int_fast64_t f64_to_i64 ( float64_t , uint_fast8_t , bool )
```

**Native result:** `int_fast64_t`.

**Call shape [`f64_to_i64`](../number.lm2#L14572):**

```lm2
number\float\softfloat\f64_to_i64(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [f64_to_i64.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_i64.c&lang=en#line-44)

Source: [softfloat.h:213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-213) · [LMX adapter: number.lm2:14563](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14563) · [f64_to_i64.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_i64.c&lang=en#line-44) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=en#line-88)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_0970eaa65dfa1645"></a>
## `f64_to_i64_r_minMag`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `float64_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `native_bool` | Whether an inexact result sets the floating-point inexact exception flag. † |

**LMX result type:** `int_fast64_t`.

```c
int_fast64_t f64_to_i64_r_minMag ( float64_t , bool )
```

**Native result:** `int_fast64_t`.

**Call shape [`f64_to_i64_r_minMag`](../number.lm2#L14488):**

```lm2
number\float\softfloat\f64_to_i64_r_minMag(input_arg1 input_arg2)
```

**C implementation:** [f64_to_i64_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_i64_r_minMag.c&lang=en#line-44)

Source: [softfloat.h:217](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-217) · [LMX adapter: number.lm2:14481](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14481) · [f64_to_i64_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_i64_r_minMag.c&lang=en#line-44) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=en#line-88)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_47df121659794e20"></a>
## `f64_to_ui32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `float64_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `uint_fast8_t` | Rounding mode applied to the conversion or rounding operation. † |
| `arg3` | `native_bool` | Whether an inexact result sets the floating-point inexact exception flag. † |

**LMX result type:** `uint_fast32_t`.

```c
uint_fast32_t f64_to_ui32 ( float64_t , uint_fast8_t , bool )
```

**Native result:** `uint_fast32_t`.

**Call shape [`f64_to_ui32`](../number.lm2#L14585):**

```lm2
number\float\softfloat\f64_to_ui32(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [f64_to_ui32.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_ui32.c&lang=en#line-44)

Source: [softfloat.h:210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-210) · [LMX adapter: number.lm2:14576](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14576) · [f64_to_ui32.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_ui32.c&lang=en#line-44) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=en#line-88)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_bb35110b97238306"></a>
## `f64_to_ui32_r_minMag`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `float64_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `native_bool` | Whether an inexact result sets the floating-point inexact exception flag. † |

**LMX result type:** `uint_fast32_t`.

```c
uint_fast32_t f64_to_ui32_r_minMag ( float64_t , bool )
```

**Native result:** `uint_fast32_t`.

**Call shape [`f64_to_ui32_r_minMag`](../number.lm2#L14499):**

```lm2
number\float\softfloat\f64_to_ui32_r_minMag(input_arg1 input_arg2)
```

**C implementation:** [f64_to_ui32_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_ui32_r_minMag.c&lang=en#line-44)

Source: [softfloat.h:214](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-214) · [LMX adapter: number.lm2:14492](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14492) · [f64_to_ui32_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_ui32_r_minMag.c&lang=en#line-44) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=en#line-88)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_3dff10b9188e7a36"></a>
## `f64_to_ui64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `float64_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `uint_fast8_t` | Rounding mode applied to the conversion or rounding operation. † |
| `arg3` | `native_bool` | Whether an inexact result sets the floating-point inexact exception flag. † |

**LMX result type:** `uint_fast64_t`.

```c
uint_fast64_t f64_to_ui64 ( float64_t , uint_fast8_t , bool )
```

**Native result:** `uint_fast64_t`.

**Call shape [`f64_to_ui64`](../number.lm2#L14598):**

```lm2
number\float\softfloat\f64_to_ui64(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [f64_to_ui64.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_ui64.c&lang=en#line-44)

Source: [softfloat.h:211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-211) · [LMX adapter: number.lm2:14589](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14589) · [f64_to_ui64.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_ui64.c&lang=en#line-44) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=en#line-88)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_7a3ff5f38ab3dadf"></a>
## `f64_to_ui64_r_minMag`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `float64_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `native_bool` | Whether an inexact result sets the floating-point inexact exception flag. † |

**LMX result type:** `uint_fast64_t`.

```c
uint_fast64_t f64_to_ui64_r_minMag ( float64_t , bool )
```

**Native result:** `uint_fast64_t`.

**Call shape [`f64_to_ui64_r_minMag`](../number.lm2#L14510):**

```lm2
number\float\softfloat\f64_to_ui64_r_minMag(input_arg1 input_arg2)
```

**C implementation:** [f64_to_ui64_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_ui64_r_minMag.c&lang=en#line-44)

Source: [softfloat.h:215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-215) · [LMX adapter: number.lm2:14503](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14503) · [f64_to_ui64_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_ui64_r_minMag.c&lang=en#line-44) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=en#line-88)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_10b19992bd17699f"></a>
## `i32_to_extF80`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `int32_t` | First numeric operand or source value of the conversion. † |

**LMX result type:** `extFloat80_t`.

```c
extFloat80_t i32_to_extF80 ( int32_t )
```

**Native result:** `extFloat80_t`.

**Call shape [`i32_to_extF80`](../number.lm2#L13895):**

```lm2
number\float\softfloat\i32_to_extF80(input_arg1)
```

**C implementation:** [i32_to_extF80.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_extF80.c&lang=en#line-43)

Source: [softfloat.h:122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-122) · [LMX adapter: number.lm2:13890](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13890) · [i32_to_extF80.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_extF80.c&lang=en#line-43)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_fcb4719d2ce6005d"></a>
## `i32_to_extF80M`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `int32_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `@extFloat80_t` | Storage for the resulting floating-point value. † |

```c
void i32_to_extF80M ( int32_t , extFloat80_t * )
```

**Native result:** `void`.

**Call shape [`i32_to_extF80M`](../number.lm2#L14609):**

```lm2
number\float\softfloat\i32_to_extF80M(input_arg1 input_arg2)
```

**C implementation — source variants:** [i32_to_extF80M.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_extF80M.c&lang=en#line-44) · [i32_to_extF80M.c:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_extF80M.c&lang=en#line-53)

Source: [softfloat.h:125](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-125) · [LMX adapter: number.lm2:14603](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14603) · [i32_to_extF80M.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_extF80M.c&lang=en#line-44)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_5af0a93eec380674"></a>
## `i32_to_f128`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `int32_t` | First numeric operand or source value of the conversion. † |

**LMX result type:** `float128_t`.

```c
float128_t i32_to_f128 ( int32_t )
```

**Native result:** `float128_t`.

**Call shape [`i32_to_f128`](../number.lm2#L13904):**

```lm2
number\float\softfloat\i32_to_f128(input_arg1)
```

**C implementation:** [i32_to_f128.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_f128.c&lang=en#line-42)

Source: [softfloat.h:123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-123) · [LMX adapter: number.lm2:13899](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13899) · [i32_to_f128.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_f128.c&lang=en#line-42)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_df25cf787b40def7"></a>
## `i32_to_f128M`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `int32_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `@float128_t` | Storage for the resulting floating-point value. † |

```c
void i32_to_f128M ( int32_t , float128_t * )
```

**Native result:** `void`.

**Call shape [`i32_to_f128M`](../number.lm2#L14620):**

```lm2
number\float\softfloat\i32_to_f128M(input_arg1 input_arg2)
```

**C implementation — source variants:** [i32_to_f128M.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_f128M.c&lang=en#line-44) · [i32_to_f128M.c:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_f128M.c&lang=en#line-53)

Source: [softfloat.h:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-126) · [LMX adapter: number.lm2:14614](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14614) · [i32_to_f128M.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_f128M.c&lang=en#line-44)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_22bda176c9691dbc"></a>
## `i32_to_f16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `int32_t` | First numeric operand or source value of the conversion. † |

**LMX result type:** `float16_t`.

```c
float16_t i32_to_f16 ( int32_t )
```

**Native result:** `float16_t`.

**Call shape [`i32_to_f16`](../number.lm2#L13913):**

```lm2
number\float\softfloat\i32_to_f16(input_arg1)
```

<a id="worked-capi_22bda176c9691dbc"></a>
**LMX example · `i32_to_f16`**

Collect the inputs of `i32_to_f16` in one method description.

```lm2
ReadI32ToF16:
    int32_t: inputInt32T1
    return: number\float\softfloat\float16_t
    run:
        return: number\float\softfloat\i32_to_f16(inputInt32T1)
```

Calling `run` yields a `float16_t` value that another method of the same input type can receive.

**C implementation:** [i32_to_f16.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_f16.c&lang=en#line-43)

Source: [softfloat.h:118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-118) · [LMX adapter: number.lm2:13908](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13908) · [i32_to_f16.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_f16.c&lang=en#line-43)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_5ed3a4857704fb89"></a>
## `i32_to_f32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `int32_t` | First numeric operand or source value of the conversion. † |

**LMX result type:** `float32_t`.

```c
float32_t i32_to_f32 ( int32_t )
```

**Native result:** `float32_t`.

**Call shape [`i32_to_f32`](../number.lm2#L13922):**

```lm2
number\float\softfloat\i32_to_f32(input_arg1)
```

**C implementation:** [i32_to_f32.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_f32.c&lang=en#line-43)

Source: [softfloat.h:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-119) · [LMX adapter: number.lm2:13917](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13917) · [i32_to_f32.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_f32.c&lang=en#line-43)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_1a08f820bca338b0"></a>
## `i32_to_f64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `int32_t` | First numeric operand or source value of the conversion. † |

**LMX result type:** `float64_t`.

```c
float64_t i32_to_f64 ( int32_t )
```

**Native result:** `float64_t`.

**Call shape [`i32_to_f64`](../number.lm2#L13931):**

```lm2
number\float\softfloat\i32_to_f64(input_arg1)
```

**C implementation:** [i32_to_f64.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_f64.c&lang=en#line-43)

Source: [softfloat.h:120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-120) · [LMX adapter: number.lm2:13926](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13926) · [i32_to_f64.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_f64.c&lang=en#line-43)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_f78e2183c87fc9ea"></a>
## `i64_to_extF80`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `int64_t` | First numeric operand or source value of the conversion. † |

**LMX result type:** `extFloat80_t`.

```c
extFloat80_t i64_to_extF80 ( int64_t )
```

**Native result:** `extFloat80_t`.

**Call shape [`i64_to_extF80`](../number.lm2#L13941):**

```lm2
number\float\softfloat\i64_to_extF80(input_arg1)
```

**C implementation:** [i64_to_extF80.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_extF80.c&lang=en#line-43)

Source: [softfloat.h:131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-131) · [LMX adapter: number.lm2:13936](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13936) · [i64_to_extF80.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_extF80.c&lang=en#line-43)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_5863428645b2266f"></a>
## `i64_to_extF80M`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `int64_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `@extFloat80_t` | Storage for the resulting floating-point value. † |

```c
void i64_to_extF80M ( int64_t , extFloat80_t * )
```

**Native result:** `void`.

**Call shape [`i64_to_extF80M`](../number.lm2#L14631):**

```lm2
number\float\softfloat\i64_to_extF80M(input_arg1 input_arg2)
```

**C implementation — source variants:** [i64_to_extF80M.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_extF80M.c&lang=en#line-44) · [i64_to_extF80M.c:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_extF80M.c&lang=en#line-53)

Source: [softfloat.h:134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-134) · [LMX adapter: number.lm2:14625](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14625) · [i64_to_extF80M.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_extF80M.c&lang=en#line-44)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_7c4d4013721787be"></a>
## `i64_to_f128`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `int64_t` | First numeric operand or source value of the conversion. † |

**LMX result type:** `float128_t`.

```c
float128_t i64_to_f128 ( int64_t )
```

**Native result:** `float128_t`.

**Call shape [`i64_to_f128`](../number.lm2#L13950):**

```lm2
number\float\softfloat\i64_to_f128(input_arg1)
```

**C implementation:** [i64_to_f128.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_f128.c&lang=en#line-42)

Source: [softfloat.h:132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-132) · [LMX adapter: number.lm2:13945](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13945) · [i64_to_f128.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_f128.c&lang=en#line-42)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_42151f4d9d1e3575"></a>
## `i64_to_f128M`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `int64_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `@float128_t` | Storage for the resulting floating-point value. † |

```c
void i64_to_f128M ( int64_t , float128_t * )
```

**Native result:** `void`.

**Call shape [`i64_to_f128M`](../number.lm2#L14642):**

```lm2
number\float\softfloat\i64_to_f128M(input_arg1 input_arg2)
```

**C implementation — source variants:** [i64_to_f128M.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_f128M.c&lang=en#line-44) · [i64_to_f128M.c:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_f128M.c&lang=en#line-53)

Source: [softfloat.h:135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-135) · [LMX adapter: number.lm2:14636](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14636) · [i64_to_f128M.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_f128M.c&lang=en#line-44)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_032dcfbe10dfe46c"></a>
## `i64_to_f16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `int64_t` | First numeric operand or source value of the conversion. † |

**LMX result type:** `float16_t`.

```c
float16_t i64_to_f16 ( int64_t )
```

**Native result:** `float16_t`.

**Call shape [`i64_to_f16`](../number.lm2#L13959):**

```lm2
number\float\softfloat\i64_to_f16(input_arg1)
```

**C implementation:** [i64_to_f16.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_f16.c&lang=en#line-43)

Source: [softfloat.h:127](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-127) · [LMX adapter: number.lm2:13954](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13954) · [i64_to_f16.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_f16.c&lang=en#line-43)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_081060c4cf847de7"></a>
## `i64_to_f32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `int64_t` | First numeric operand or source value of the conversion. † |

**LMX result type:** `float32_t`.

```c
float32_t i64_to_f32 ( int64_t )
```

**Native result:** `float32_t`.

**Call shape [`i64_to_f32`](../number.lm2#L13968):**

```lm2
number\float\softfloat\i64_to_f32(input_arg1)
```

**C implementation:** [i64_to_f32.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_f32.c&lang=en#line-43)

Source: [softfloat.h:128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-128) · [LMX adapter: number.lm2:13963](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13963) · [i64_to_f32.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_f32.c&lang=en#line-43)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_1a54e23e7563eaa6"></a>
## `i64_to_f64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `int64_t` | First numeric operand or source value of the conversion. † |

**LMX result type:** `float64_t`.

```c
float64_t i64_to_f64 ( int64_t )
```

**Native result:** `float64_t`.

**Call shape [`i64_to_f64`](../number.lm2#L13977):**

```lm2
number\float\softfloat\i64_to_f64(input_arg1)
```

**C implementation:** [i64_to_f64.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_f64.c&lang=en#line-43)

Source: [softfloat.h:129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-129) · [LMX adapter: number.lm2:13972](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13972) · [i64_to_f64.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_f64.c&lang=en#line-43)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_6c03e5dc42ae5b4e"></a>
## `softfloat_raiseFlags`

---------------------------------------------------------------------------- | Raises the exceptions specified by `flags'. Floating-point traps can be | defined here if desired. It is currently not possible for such a trap | to substitute a result value. If traps are not implemented, this routine | should be simply `softfloat_exceptionFlags |= flags;'. ----------------------------------------------------------------------------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `uint_fast8_t` | Floating-point exception flags to raise. † |

```c
void softfloat_raiseFlags ( uint_fast8_t )
```

**Native result:** `void`.

**Call shape [`softfloat_raiseFlags`](../number.lm2#L15313):**

```lm2
number\float\softfloat\softfloat_raiseFlags(input_arg1)
```

<a id="worked-capi_6c03e5dc42ae5b4e"></a>
**LMX example · `softfloat_raiseFlags`**

Count calls to `softfloat_raiseFlags` while processing the next item.

```lm2
if: hasItem
    number\float\softfloat\softfloat_raiseFlags(inputUintFast8T1)
    calls += 1
```

Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

**C implementation:** [softfloat_raiseFlags.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2F8086-SSE%2Fsoftfloat_raiseFlags.c&lang=en#line-46)

Source: [softfloat_raiseFlags.c:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2F8086-SSE%2Fsoftfloat_raiseFlags.c&lang=en#line-40) · [softfloat.h:95](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-95) · [LMX adapter: number.lm2:15306](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15306) · [softfloat_raiseFlags.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2F8086-SSE%2Fsoftfloat_raiseFlags.c&lang=en#line-46)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_722ab3432edc31dc"></a>
## `ui32_to_extF80`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `uint32_t` | First numeric operand or source value of the conversion. † |

**LMX result type:** `extFloat80_t`.

```c
extFloat80_t ui32_to_extF80 ( uint32_t )
```

**Native result:** `extFloat80_t`.

**Call shape [`ui32_to_extF80`](../number.lm2#L15219):**

```lm2
number\float\softfloat\ui32_to_extF80(input_arg1)
```

**C implementation:** [ui32_to_extF80.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_extF80.c&lang=en#line-42)

Source: [softfloat.h:104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-104) · [LMX adapter: number.lm2:15214](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15214) · [ui32_to_extF80.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_extF80.c&lang=en#line-42)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_282ff5ae017532f1"></a>
## `ui32_to_extF80M`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `uint32_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `@extFloat80_t` | Storage for the resulting floating-point value. † |

```c
void ui32_to_extF80M ( uint32_t , extFloat80_t * )
```

**Native result:** `void`.

**Call shape [`ui32_to_extF80M`](../number.lm2#L15020):**

```lm2
number\float\softfloat\ui32_to_extF80M(input_arg1 input_arg2)
```

**C implementation — source variants:** [ui32_to_extF80M.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_extF80M.c&lang=en#line-44) · [ui32_to_extF80M.c:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_extF80M.c&lang=en#line-53)

Source: [softfloat.h:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-107) · [LMX adapter: number.lm2:15014](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15014) · [ui32_to_extF80M.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_extF80M.c&lang=en#line-44)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_b2a4324e0d66d0a3"></a>
## `ui32_to_f128`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `uint32_t` | First numeric operand or source value of the conversion. † |

**LMX result type:** `float128_t`.

```c
float128_t ui32_to_f128 ( uint32_t )
```

**Native result:** `float128_t`.

**Call shape [`ui32_to_f128`](../number.lm2#L15228):**

```lm2
number\float\softfloat\ui32_to_f128(input_arg1)
```

**C implementation:** [ui32_to_f128.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_f128.c&lang=en#line-42)

Source: [softfloat.h:105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-105) · [LMX adapter: number.lm2:15223](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15223) · [ui32_to_f128.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_f128.c&lang=en#line-42)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_ee11b7af19d433fd"></a>
## `ui32_to_f128M`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `uint32_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `@float128_t` | Storage for the resulting floating-point value. † |

```c
void ui32_to_f128M ( uint32_t , float128_t * )
```

**Native result:** `void`.

**Call shape [`ui32_to_f128M`](../number.lm2#L15031):**

```lm2
number\float\softfloat\ui32_to_f128M(input_arg1 input_arg2)
```

**C implementation — source variants:** [ui32_to_f128M.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_f128M.c&lang=en#line-44) · [ui32_to_f128M.c:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_f128M.c&lang=en#line-53)

Source: [softfloat.h:108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-108) · [LMX adapter: number.lm2:15025](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15025) · [ui32_to_f128M.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_f128M.c&lang=en#line-44)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_8bfbdb6e8f845964"></a>
## `ui32_to_f16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `uint32_t` | First numeric operand or source value of the conversion. † |

**LMX result type:** `float16_t`.

```c
float16_t ui32_to_f16 ( uint32_t )
```

**Native result:** `float16_t`.

**Call shape [`ui32_to_f16`](../number.lm2#L15237):**

```lm2
number\float\softfloat\ui32_to_f16(input_arg1)
```

**C implementation:** [ui32_to_f16.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_f16.c&lang=en#line-42)

Source: [softfloat.h:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-100) · [LMX adapter: number.lm2:15232](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15232) · [ui32_to_f16.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_f16.c&lang=en#line-42)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_99742a7a9cfc8820"></a>
## `ui32_to_f32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `uint32_t` | First numeric operand or source value of the conversion. † |

**LMX result type:** `float32_t`.

```c
float32_t ui32_to_f32 ( uint32_t )
```

**Native result:** `float32_t`.

**Call shape [`ui32_to_f32`](../number.lm2#L15246):**

```lm2
number\float\softfloat\ui32_to_f32(input_arg1)
```

**C implementation:** [ui32_to_f32.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_f32.c&lang=en#line-42)

Source: [softfloat.h:101](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-101) · [LMX adapter: number.lm2:15241](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15241) · [ui32_to_f32.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_f32.c&lang=en#line-42)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_52f05f046b9e3296"></a>
## `ui32_to_f64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `uint32_t` | First numeric operand or source value of the conversion. † |

**LMX result type:** `float64_t`.

```c
float64_t ui32_to_f64 ( uint32_t )
```

**Native result:** `float64_t`.

**Call shape [`ui32_to_f64`](../number.lm2#L15255):**

```lm2
number\float\softfloat\ui32_to_f64(input_arg1)
```

**C implementation:** [ui32_to_f64.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_f64.c&lang=en#line-42)

Source: [softfloat.h:102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-102) · [LMX adapter: number.lm2:15250](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15250) · [ui32_to_f64.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_f64.c&lang=en#line-42)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_e8bdc436e2c60340"></a>
## `ui64_to_extF80`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `uint64_t` | First numeric operand or source value of the conversion. † |

**LMX result type:** `extFloat80_t`.

```c
extFloat80_t ui64_to_extF80 ( uint64_t )
```

**Native result:** `extFloat80_t`.

**Call shape [`ui64_to_extF80`](../number.lm2#L15265):**

```lm2
number\float\softfloat\ui64_to_extF80(input_arg1)
```

**C implementation:** [ui64_to_extF80.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_extF80.c&lang=en#line-42)

Source: [softfloat.h:113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-113) · [LMX adapter: number.lm2:15260](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15260) · [ui64_to_extF80.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_extF80.c&lang=en#line-42)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_2f3df2b04b59a405"></a>
## `ui64_to_extF80M`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `uint64_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `@extFloat80_t` | Storage for the resulting floating-point value. † |

```c
void ui64_to_extF80M ( uint64_t , extFloat80_t * )
```

**Native result:** `void`.

**Call shape [`ui64_to_extF80M`](../number.lm2#L15042):**

```lm2
number\float\softfloat\ui64_to_extF80M(input_arg1 input_arg2)
```

**C implementation — source variants:** [ui64_to_extF80M.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_extF80M.c&lang=en#line-44) · [ui64_to_extF80M.c:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_extF80M.c&lang=en#line-53)

Source: [softfloat.h:116](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-116) · [LMX adapter: number.lm2:15036](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15036) · [ui64_to_extF80M.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_extF80M.c&lang=en#line-44)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_e31075d1ac295b39"></a>
## `ui64_to_f128`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `uint64_t` | First numeric operand or source value of the conversion. † |

**LMX result type:** `float128_t`.

```c
float128_t ui64_to_f128 ( uint64_t )
```

**Native result:** `float128_t`.

**Call shape [`ui64_to_f128`](../number.lm2#L15274):**

```lm2
number\float\softfloat\ui64_to_f128(input_arg1)
```

**C implementation:** [ui64_to_f128.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_f128.c&lang=en#line-42)

Source: [softfloat.h:114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-114) · [LMX adapter: number.lm2:15269](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15269) · [ui64_to_f128.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_f128.c&lang=en#line-42)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_b5e816686d88197b"></a>
## `ui64_to_f128M`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `uint64_t` | First numeric operand or source value of the conversion. † |
| `arg2` | `@float128_t` | Storage for the resulting floating-point value. † |

```c
void ui64_to_f128M ( uint64_t , float128_t * )
```

**Native result:** `void`.

**Call shape [`ui64_to_f128M`](../number.lm2#L15053):**

```lm2
number\float\softfloat\ui64_to_f128M(input_arg1 input_arg2)
```

**C implementation — source variants:** [ui64_to_f128M.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_f128M.c&lang=en#line-44) · [ui64_to_f128M.c:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_f128M.c&lang=en#line-53)

Source: [softfloat.h:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-117) · [LMX adapter: number.lm2:15047](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15047) · [ui64_to_f128M.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_f128M.c&lang=en#line-44)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_2eae39082113d72b"></a>
## `ui64_to_f16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `uint64_t` | First numeric operand or source value of the conversion. † |

**LMX result type:** `float16_t`.

```c
float16_t ui64_to_f16 ( uint64_t )
```

**Native result:** `float16_t`.

**Call shape [`ui64_to_f16`](../number.lm2#L15283):**

```lm2
number\float\softfloat\ui64_to_f16(input_arg1)
```

**C implementation:** [ui64_to_f16.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_f16.c&lang=en#line-42)

Source: [softfloat.h:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-109) · [LMX adapter: number.lm2:15278](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15278) · [ui64_to_f16.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_f16.c&lang=en#line-42)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_06912acde5b8bfcf"></a>
## `ui64_to_f32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `uint64_t` | First numeric operand or source value of the conversion. † |

**LMX result type:** `float32_t`.

```c
float32_t ui64_to_f32 ( uint64_t )
```

**Native result:** `float32_t`.

**Call shape [`ui64_to_f32`](../number.lm2#L15292):**

```lm2
number\float\softfloat\ui64_to_f32(input_arg1)
```

**C implementation:** [ui64_to_f32.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_f32.c&lang=en#line-42)

Source: [softfloat.h:110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-110) · [LMX adapter: number.lm2:15287](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15287) · [ui64_to_f32.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_f32.c&lang=en#line-42)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_3257adc27c9c1541"></a>
## `ui64_to_f64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `uint64_t` | First numeric operand or source value of the conversion. † |

**LMX result type:** `float64_t`.

```c
float64_t ui64_to_f64 ( uint64_t )
```

**Native result:** `float64_t`.

**Call shape [`ui64_to_f64`](../number.lm2#L15301):**

```lm2
number\float\softfloat\ui64_to_f64(input_arg1)
```

**C implementation:** [ui64_to_f64.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_f64.c&lang=en#line-42)

Source: [softfloat.h:111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-111) · [LMX adapter: number.lm2:15296](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15296) · [ui64_to_f64.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_f64.c&lang=en#line-42)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)
