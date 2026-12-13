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

**Call shape [`extF80M_add`](../number.lm2#L14836):**

```lm2
number\float\softfloat\extF80M_add(input_arg1 input_arg2 input_arg3)
```

**C implementation — source variants:** [extF80M_add.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_add.c&lang=en#line-45) · [extF80M_add.c:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_add.c&lang=en#line-86)

Source: [softfloat.h:294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-294) · [LMX adapter: number.lm2:14829](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14829) · [extF80M_add.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_add.c&lang=en#line-45)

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

**Call shape [`extF80M_div`](../number.lm2#L14843):**

```lm2
number\float\softfloat\extF80M_div(input_arg1 input_arg2 input_arg3)
```

**C implementation — source variants:** [extF80M_div.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_div.c&lang=en#line-47) · [extF80M_div.c:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_div.c&lang=en#line-58)

Source: [softfloat.h:297](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-297) · [LMX adapter: number.lm2:14829](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14829) · [extF80M_div.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_div.c&lang=en#line-47)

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

**Call shape [`extF80M_eq`](../number.lm2#L15197):**

```lm2
number\float\softfloat\extF80M_eq(input_arg1 input_arg2)
```

**C implementation — source variants:** [extF80M_eq.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_eq.c&lang=en#line-46) · [extF80M_eq.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_eq.c&lang=en#line-55)

Source: [softfloat.h:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-300) · [LMX adapter: number.lm2:15191](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15191) · [extF80M_eq.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_eq.c&lang=en#line-46)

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

**Call shape [`extF80M_eq_signaling`](../number.lm2#L15203):**

```lm2
number\float\softfloat\extF80M_eq_signaling(input_arg1 input_arg2)
```

**C implementation — source variants:** [extF80M_eq_signaling.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_eq_signaling.c&lang=en#line-45) · [extF80M_eq_signaling.c:54](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_eq_signaling.c&lang=en#line-54)

Source: [softfloat.h:303](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-303) · [LMX adapter: number.lm2:15191](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15191) · [extF80M_eq_signaling.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_eq_signaling.c&lang=en#line-45)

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

**Call shape [`extF80M_isSignalingNaN`](../number.lm2#L15263):**

```lm2
number\float\softfloat\extF80M_isSignalingNaN(input_arg1)
```

**C implementation:** [extF80M_isSignalingNaN.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2F8086-SSE%2FextF80M_isSignalingNaN.c&lang=en#line-44)

Source: [softfloat.h:306](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-306) · [LMX adapter: number.lm2:15258](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15258) · [extF80M_isSignalingNaN.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2F8086-SSE%2FextF80M_isSignalingNaN.c&lang=en#line-44)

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

**Call shape [`extF80M_le`](../number.lm2#L15209):**

```lm2
number\float\softfloat\extF80M_le(input_arg1 input_arg2)
```

**C implementation — source variants:** [extF80M_le.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_le.c&lang=en#line-45) · [extF80M_le.c:54](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_le.c&lang=en#line-54)

Source: [softfloat.h:301](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-301) · [LMX adapter: number.lm2:15191](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15191) · [extF80M_le.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_le.c&lang=en#line-45)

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

**Call shape [`extF80M_le_quiet`](../number.lm2#L15215):**

```lm2
number\float\softfloat\extF80M_le_quiet(input_arg1 input_arg2)
```

**C implementation — source variants:** [extF80M_le_quiet.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_le_quiet.c&lang=en#line-46) · [extF80M_le_quiet.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_le_quiet.c&lang=en#line-55)

Source: [softfloat.h:304](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-304) · [LMX adapter: number.lm2:15191](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15191) · [extF80M_le_quiet.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_le_quiet.c&lang=en#line-46)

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

**Call shape [`extF80M_lt`](../number.lm2#L15221):**

```lm2
number\float\softfloat\extF80M_lt(input_arg1 input_arg2)
```

**C implementation — source variants:** [extF80M_lt.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_lt.c&lang=en#line-45) · [extF80M_lt.c:54](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_lt.c&lang=en#line-54)

Source: [softfloat.h:302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-302) · [LMX adapter: number.lm2:15191](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15191) · [extF80M_lt.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_lt.c&lang=en#line-45)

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

**Call shape [`extF80M_lt_quiet`](../number.lm2#L15227):**

```lm2
number\float\softfloat\extF80M_lt_quiet(input_arg1 input_arg2)
```

**C implementation — source variants:** [extF80M_lt_quiet.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_lt_quiet.c&lang=en#line-46) · [extF80M_lt_quiet.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_lt_quiet.c&lang=en#line-55)

Source: [softfloat.h:305](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-305) · [LMX adapter: number.lm2:15191](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15191) · [extF80M_lt_quiet.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_lt_quiet.c&lang=en#line-46)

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

**Call shape [`extF80M_mul`](../number.lm2#L14850):**

```lm2
number\float\softfloat\extF80M_mul(input_arg1 input_arg2 input_arg3)
```

**C implementation — source variants:** [extF80M_mul.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_mul.c&lang=en#line-47) · [extF80M_mul.c:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_mul.c&lang=en#line-58)

Source: [softfloat.h:296](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-296) · [LMX adapter: number.lm2:14829](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14829) · [extF80M_mul.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_mul.c&lang=en#line-47)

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

**Call shape [`extF80M_rem`](../number.lm2#L14857):**

```lm2
number\float\softfloat\extF80M_rem(input_arg1 input_arg2 input_arg3)
```

**C implementation — source variants:** [extF80M_rem.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_rem.c&lang=en#line-47) · [extF80M_rem.c:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_rem.c&lang=en#line-58)

Source: [softfloat.h:298](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-298) · [LMX adapter: number.lm2:14829](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14829) · [extF80M_rem.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_rem.c&lang=en#line-47)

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

**Call shape [`extF80M_roundToInt`](../number.lm2#L14954):**

```lm2
number\float\softfloat\extF80M_roundToInt(input_arg1 input_arg2 input_arg3 input_arg4)
```

**C implementation — source variants:** [extF80M_roundToInt.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_roundToInt.c&lang=en#line-47) · [extF80M_roundToInt.c:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_roundToInt.c&lang=en#line-62)

Source: [softfloat.h:292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-292) · [LMX adapter: number.lm2:14944](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14944) · [extF80M_roundToInt.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_roundToInt.c&lang=en#line-47) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=en#line-88)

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

**Call shape [`extF80M_sqrt`](../number.lm2#L14875):**

```lm2
number\float\softfloat\extF80M_sqrt(input_arg1 input_arg2)
```

**C implementation — source variants:** [extF80M_sqrt.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_sqrt.c&lang=en#line-46) · [extF80M_sqrt.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_sqrt.c&lang=en#line-55)

Source: [softfloat.h:299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-299) · [LMX adapter: number.lm2:14869](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14869) · [extF80M_sqrt.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_sqrt.c&lang=en#line-46)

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

**Call shape [`extF80M_sub`](../number.lm2#L14864):**

```lm2
number\float\softfloat\extF80M_sub(input_arg1 input_arg2 input_arg3)
```

**C implementation — source variants:** [extF80M_sub.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_sub.c&lang=en#line-45) · [extF80M_sub.c:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_sub.c&lang=en#line-86)

Source: [softfloat.h:295](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-295) · [LMX adapter: number.lm2:14829](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14829) · [extF80M_sub.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_sub.c&lang=en#line-45)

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

**Call shape [`extF80M_to_f128M`](../number.lm2#L14886):**

```lm2
number\float\softfloat\extF80M_to_f128M(input_arg1 input_arg2)
```

**C implementation — source variants:** [extF80M_to_f128M.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_f128M.c&lang=en#line-46) · [extF80M_to_f128M.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_f128M.c&lang=en#line-55)

Source: [softfloat.h:290](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-290) · [LMX adapter: number.lm2:14880](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14880) · [extF80M_to_f128M.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_f128M.c&lang=en#line-46)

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

**Call shape [`extF80M_to_f16`](../number.lm2#L15236):**

```lm2
number\float\softfloat\extF80M_to_f16(input_arg1)
```

**C implementation — source variants:** [extF80M_to_f16.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_f16.c&lang=en#line-46) · [extF80M_to_f16.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_f16.c&lang=en#line-55)

Source: [softfloat.h:287](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-287) · [LMX adapter: number.lm2:15231](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15231) · [extF80M_to_f16.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_f16.c&lang=en#line-46)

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

**Call shape [`extF80M_to_f32`](../number.lm2#L15245):**

```lm2
number\float\softfloat\extF80M_to_f32(input_arg1)
```

**C implementation — source variants:** [extF80M_to_f32.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_f32.c&lang=en#line-46) · [extF80M_to_f32.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_f32.c&lang=en#line-55)

Source: [softfloat.h:288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-288) · [LMX adapter: number.lm2:15240](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15240) · [extF80M_to_f32.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_f32.c&lang=en#line-46)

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

**Call shape [`extF80M_to_f64`](../number.lm2#L15254):**

```lm2
number\float\softfloat\extF80M_to_f64(input_arg1)
```

**C implementation — source variants:** [extF80M_to_f64.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_f64.c&lang=en#line-46) · [extF80M_to_f64.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_f64.c&lang=en#line-55)

Source: [softfloat.h:289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-289) · [LMX adapter: number.lm2:15249](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15249) · [extF80M_to_f64.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_f64.c&lang=en#line-46)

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

**Call shape [`extF80M_to_i32`](../number.lm2#L14900):**

```lm2
number\float\softfloat\extF80M_to_i32(input_arg1 input_arg2 input_arg3)
```

**C implementation — source variants:** [extF80M_to_i32.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_i32.c&lang=en#line-47) · [extF80M_to_i32.c:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_i32.c&lang=en#line-58)

Source: [softfloat.h:281](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-281) · [LMX adapter: number.lm2:14891](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14891) · [extF80M_to_i32.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_i32.c&lang=en#line-47) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=en#line-88)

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

**Call shape [`extF80M_to_i32_r_minMag`](../number.lm2#L14791):**

```lm2
number\float\softfloat\extF80M_to_i32_r_minMag(input_arg1 input_arg2)
```

**C implementation — source variants:** [extF80M_to_i32_r_minMag.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_i32_r_minMag.c&lang=en#line-46) · [extF80M_to_i32_r_minMag.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_i32_r_minMag.c&lang=en#line-55)

Source: [softfloat.h:285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-285) · [LMX adapter: number.lm2:14784](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14784) · [extF80M_to_i32_r_minMag.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_i32_r_minMag.c&lang=en#line-46) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=en#line-88)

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

**Call shape [`extF80M_to_i64`](../number.lm2#L14913):**

```lm2
number\float\softfloat\extF80M_to_i64(input_arg1 input_arg2 input_arg3)
```

**C implementation — source variants:** [extF80M_to_i64.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_i64.c&lang=en#line-47) · [extF80M_to_i64.c:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_i64.c&lang=en#line-58)

Source: [softfloat.h:282](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-282) · [LMX adapter: number.lm2:14904](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14904) · [extF80M_to_i64.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_i64.c&lang=en#line-47) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=en#line-88)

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

**Call shape [`extF80M_to_i64_r_minMag`](../number.lm2#L14802):**

```lm2
number\float\softfloat\extF80M_to_i64_r_minMag(input_arg1 input_arg2)
```

**C implementation — source variants:** [extF80M_to_i64_r_minMag.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_i64_r_minMag.c&lang=en#line-46) · [extF80M_to_i64_r_minMag.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_i64_r_minMag.c&lang=en#line-55)

Source: [softfloat.h:286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-286) · [LMX adapter: number.lm2:14795](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14795) · [extF80M_to_i64_r_minMag.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_i64_r_minMag.c&lang=en#line-46) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=en#line-88)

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

**Call shape [`extF80M_to_ui32`](../number.lm2#L14926):**

```lm2
number\float\softfloat\extF80M_to_ui32(input_arg1 input_arg2 input_arg3)
```

**C implementation — source variants:** [extF80M_to_ui32.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_ui32.c&lang=en#line-47) · [extF80M_to_ui32.c:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_ui32.c&lang=en#line-58)

Source: [softfloat.h:279](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-279) · [LMX adapter: number.lm2:14917](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14917) · [extF80M_to_ui32.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_ui32.c&lang=en#line-47) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=en#line-88)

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

**Call shape [`extF80M_to_ui32_r_minMag`](../number.lm2#L14813):**

```lm2
number\float\softfloat\extF80M_to_ui32_r_minMag(input_arg1 input_arg2)
```

**C implementation — source variants:** [extF80M_to_ui32_r_minMag.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_ui32_r_minMag.c&lang=en#line-46) · [extF80M_to_ui32_r_minMag.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_ui32_r_minMag.c&lang=en#line-55)

Source: [softfloat.h:283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-283) · [LMX adapter: number.lm2:14806](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14806) · [extF80M_to_ui32_r_minMag.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_ui32_r_minMag.c&lang=en#line-46) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=en#line-88)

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

**Call shape [`extF80M_to_ui64`](../number.lm2#L14939):**

```lm2
number\float\softfloat\extF80M_to_ui64(input_arg1 input_arg2 input_arg3)
```

**C implementation — source variants:** [extF80M_to_ui64.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_ui64.c&lang=en#line-47) · [extF80M_to_ui64.c:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_ui64.c&lang=en#line-58)

Source: [softfloat.h:280](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-280) · [LMX adapter: number.lm2:14930](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14930) · [extF80M_to_ui64.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_ui64.c&lang=en#line-47) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=en#line-88)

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

**Call shape [`extF80M_to_ui64_r_minMag`](../number.lm2#L14824):**

```lm2
number\float\softfloat\extF80M_to_ui64_r_minMag(input_arg1 input_arg2)
```

**C implementation — source variants:** [extF80M_to_ui64_r_minMag.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_ui64_r_minMag.c&lang=en#line-46) · [extF80M_to_ui64_r_minMag.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_ui64_r_minMag.c&lang=en#line-55)

Source: [softfloat.h:284](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-284) · [LMX adapter: number.lm2:14817](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14817) · [extF80M_to_ui64_r_minMag.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_ui64_r_minMag.c&lang=en#line-46) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=en#line-88)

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

**Call shape [`extF80_add`](../number.lm2#L13305):**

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

Source: [softfloat.h:265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-265) · [LMX adapter: number.lm2:13299](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13299) · [extF80_add.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_add.c&lang=en#line-43)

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

**Call shape [`extF80_div`](../number.lm2#L13311):**

```lm2
number\float\softfloat\extF80_div(input_arg1 input_arg2)
```

**C implementation:** [extF80_div.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_div.c&lang=en#line-44)

Source: [softfloat.h:268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-268) · [LMX adapter: number.lm2:13299](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13299) · [extF80_div.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_div.c&lang=en#line-44)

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

**Call shape [`extF80_eq`](../number.lm2#L13339):**

```lm2
number\float\softfloat\extF80_eq(input_arg1 input_arg2)
```

**C implementation:** [extF80_eq.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_eq.c&lang=en#line-44)

Source: [softfloat.h:271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-271) · [LMX adapter: number.lm2:13333](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13333) · [extF80_eq.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_eq.c&lang=en#line-44)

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

**Call shape [`extF80_eq_signaling`](../number.lm2#L13345):**

```lm2
number\float\softfloat\extF80_eq_signaling(input_arg1 input_arg2)
```

**C implementation:** [extF80_eq_signaling.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_eq_signaling.c&lang=en#line-43)

Source: [softfloat.h:274](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-274) · [LMX adapter: number.lm2:13333](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13333) · [extF80_eq_signaling.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_eq_signaling.c&lang=en#line-43)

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

**Call shape [`extF80_isSignalingNaN`](../number.lm2#L13414):**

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

Source: [softfloat.h:277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-277) · [LMX adapter: number.lm2:13409](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13409) · [extF80_isSignalingNaN.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_isSignalingNaN.c&lang=en#line-43)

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

**Call shape [`extF80_le`](../number.lm2#L13351):**

```lm2
number\float\softfloat\extF80_le(input_arg1 input_arg2)
```

**C implementation:** [extF80_le.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_le.c&lang=en#line-44)

Source: [softfloat.h:272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-272) · [LMX adapter: number.lm2:13333](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13333) · [extF80_le.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_le.c&lang=en#line-44)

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

**Call shape [`extF80_le_quiet`](../number.lm2#L13357):**

```lm2
number\float\softfloat\extF80_le_quiet(input_arg1 input_arg2)
```

**C implementation:** [extF80_le_quiet.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_le_quiet.c&lang=en#line-44)

Source: [softfloat.h:275](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-275) · [LMX adapter: number.lm2:13333](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13333) · [extF80_le_quiet.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_le_quiet.c&lang=en#line-44)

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

**Call shape [`extF80_lt`](../number.lm2#L13363):**

```lm2
number\float\softfloat\extF80_lt(input_arg1 input_arg2)
```

**C implementation:** [extF80_lt.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_lt.c&lang=en#line-44)

Source: [softfloat.h:273](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-273) · [LMX adapter: number.lm2:13333](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13333) · [extF80_lt.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_lt.c&lang=en#line-44)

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

**Call shape [`extF80_lt_quiet`](../number.lm2#L13369):**

```lm2
number\float\softfloat\extF80_lt_quiet(input_arg1 input_arg2)
```

**C implementation:** [extF80_lt_quiet.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_lt_quiet.c&lang=en#line-44)

Source: [softfloat.h:276](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-276) · [LMX adapter: number.lm2:13333](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13333) · [extF80_lt_quiet.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_lt_quiet.c&lang=en#line-44)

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

**Call shape [`extF80_mul`](../number.lm2#L13317):**

```lm2
number\float\softfloat\extF80_mul(input_arg1 input_arg2)
```

**C implementation:** [extF80_mul.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_mul.c&lang=en#line-44)

Source: [softfloat.h:267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-267) · [LMX adapter: number.lm2:13299](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13299) · [extF80_mul.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_mul.c&lang=en#line-44)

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

**Call shape [`extF80_rem`](../number.lm2#L13323):**

```lm2
number\float\softfloat\extF80_rem(input_arg1 input_arg2)
```

**C implementation:** [extF80_rem.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_rem.c&lang=en#line-44)

Source: [softfloat.h:269](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-269) · [LMX adapter: number.lm2:13299](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13299) · [extF80_rem.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_rem.c&lang=en#line-44)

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

**Call shape [`extF80_roundToInt`](../number.lm2#L14173):**

```lm2
number\float\softfloat\extF80_roundToInt(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [extF80_roundToInt.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_roundToInt.c&lang=en#line-45)

Source: [softfloat.h:264](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-264) · [LMX adapter: number.lm2:14164](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14164) · [extF80_roundToInt.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_roundToInt.c&lang=en#line-45) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=en#line-88)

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

**Call shape [`extF80_sqrt`](../number.lm2#L13295):**

```lm2
number\float\softfloat\extF80_sqrt(input_arg1)
```

**C implementation:** [extF80_sqrt.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_sqrt.c&lang=en#line-44)

Source: [softfloat.h:270](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-270) · [LMX adapter: number.lm2:13290](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13290) · [extF80_sqrt.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_sqrt.c&lang=en#line-44)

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

**Call shape [`extF80_sub`](../number.lm2#L13329):**

```lm2
number\float\softfloat\extF80_sub(input_arg1 input_arg2)
```

**C implementation:** [extF80_sub.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_sub.c&lang=en#line-43)

Source: [softfloat.h:266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-266) · [LMX adapter: number.lm2:13299](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13299) · [extF80_sub.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_sub.c&lang=en#line-43)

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

**Call shape [`extF80_to_f128`](../number.lm2#L13378):**

```lm2
number\float\softfloat\extF80_to_f128(input_arg1)
```

**C implementation:** [extF80_to_f128.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_f128.c&lang=en#line-44)

Source: [softfloat.h:263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-263) · [LMX adapter: number.lm2:13373](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13373) · [extF80_to_f128.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_f128.c&lang=en#line-44)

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

**Call shape [`extF80_to_f16`](../number.lm2#L13387):**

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

Source: [softfloat.h:260](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-260) · [LMX adapter: number.lm2:13382](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13382) · [extF80_to_f16.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_f16.c&lang=en#line-44)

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

**Call shape [`extF80_to_f32`](../number.lm2#L13396):**

```lm2
number\float\softfloat\extF80_to_f32(input_arg1)
```

**C implementation:** [extF80_to_f32.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_f32.c&lang=en#line-44)

Source: [softfloat.h:261](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-261) · [LMX adapter: number.lm2:13391](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13391) · [extF80_to_f32.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_f32.c&lang=en#line-44)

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

**Call shape [`extF80_to_f64`](../number.lm2#L13405):**

```lm2
number\float\softfloat\extF80_to_f64(input_arg1)
```

**C implementation:** [extF80_to_f64.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_f64.c&lang=en#line-44)

Source: [softfloat.h:262](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-262) · [LMX adapter: number.lm2:13400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13400) · [extF80_to_f64.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_f64.c&lang=en#line-44)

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

**Call shape [`extF80_to_i32`](../number.lm2#L14186):**

```lm2
number\float\softfloat\extF80_to_i32(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [extF80_to_i32.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_i32.c&lang=en#line-45)

Source: [softfloat.h:254](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-254) · [LMX adapter: number.lm2:14177](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14177) · [extF80_to_i32.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_i32.c&lang=en#line-45) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=en#line-88)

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

**Call shape [`extF80_to_i32_r_minMag`](../number.lm2#L14126):**

```lm2
number\float\softfloat\extF80_to_i32_r_minMag(input_arg1 input_arg2)
```

**C implementation:** [extF80_to_i32_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_i32_r_minMag.c&lang=en#line-44)

Source: [softfloat.h:258](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-258) · [LMX adapter: number.lm2:14119](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14119) · [extF80_to_i32_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_i32_r_minMag.c&lang=en#line-44) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=en#line-88)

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

**Call shape [`extF80_to_i64`](../number.lm2#L14199):**

```lm2
number\float\softfloat\extF80_to_i64(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [extF80_to_i64.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_i64.c&lang=en#line-45)

Source: [softfloat.h:255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-255) · [LMX adapter: number.lm2:14190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14190) · [extF80_to_i64.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_i64.c&lang=en#line-45) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=en#line-88)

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

**Call shape [`extF80_to_i64_r_minMag`](../number.lm2#L14137):**

```lm2
number\float\softfloat\extF80_to_i64_r_minMag(input_arg1 input_arg2)
```

**C implementation:** [extF80_to_i64_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_i64_r_minMag.c&lang=en#line-44)

Source: [softfloat.h:259](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-259) · [LMX adapter: number.lm2:14130](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14130) · [extF80_to_i64_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_i64_r_minMag.c&lang=en#line-44) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=en#line-88)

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

**Call shape [`extF80_to_ui32`](../number.lm2#L14212):**

```lm2
number\float\softfloat\extF80_to_ui32(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [extF80_to_ui32.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_ui32.c&lang=en#line-45)

Source: [softfloat.h:252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-252) · [LMX adapter: number.lm2:14203](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14203) · [extF80_to_ui32.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_ui32.c&lang=en#line-45) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=en#line-88)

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

**Call shape [`extF80_to_ui32_r_minMag`](../number.lm2#L14148):**

```lm2
number\float\softfloat\extF80_to_ui32_r_minMag(input_arg1 input_arg2)
```

**C implementation:** [extF80_to_ui32_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_ui32_r_minMag.c&lang=en#line-44)

Source: [softfloat.h:256](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-256) · [LMX adapter: number.lm2:14141](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14141) · [extF80_to_ui32_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_ui32_r_minMag.c&lang=en#line-44) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=en#line-88)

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

**Call shape [`extF80_to_ui64`](../number.lm2#L14225):**

```lm2
number\float\softfloat\extF80_to_ui64(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [extF80_to_ui64.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_ui64.c&lang=en#line-45)

Source: [softfloat.h:253](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-253) · [LMX adapter: number.lm2:14216](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14216) · [extF80_to_ui64.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_ui64.c&lang=en#line-45) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=en#line-88)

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

**Call shape [`extF80_to_ui64_r_minMag`](../number.lm2#L14159):**

```lm2
number\float\softfloat\extF80_to_ui64_r_minMag(input_arg1 input_arg2)
```

**C implementation:** [extF80_to_ui64_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_ui64_r_minMag.c&lang=en#line-44)

Source: [softfloat.h:257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-257) · [LMX adapter: number.lm2:14152](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14152) · [extF80_to_ui64_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_ui64_r_minMag.c&lang=en#line-44) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=en#line-88)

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

**Call shape [`f128M_add`](../number.lm2#L15024):**

```lm2
number\float\softfloat\f128M_add(input_arg1 input_arg2 input_arg3)
```

**C implementation — source variants:** [f128M_add.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_add.c&lang=en#line-46) · [f128M_add.c:84](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_add.c&lang=en#line-84)

Source: [softfloat.h:353](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-353) · [LMX adapter: number.lm2:15017](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15017) · [f128M_add.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_add.c&lang=en#line-46)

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

**Call shape [`f128M_div`](../number.lm2#L15031):**

```lm2
number\float\softfloat\f128M_div(input_arg1 input_arg2 input_arg3)
```

**C implementation — source variants:** [f128M_div.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_div.c&lang=en#line-47) · [f128M_div.c:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_div.c&lang=en#line-57)

Source: [softfloat.h:360](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-360) · [LMX adapter: number.lm2:15017](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15017) · [f128M_div.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_div.c&lang=en#line-47)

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

**Call shape [`f128M_eq`](../number.lm2#L15274):**

```lm2
number\float\softfloat\f128M_eq(input_arg1 input_arg2)
```

**C implementation — source variants:** [f128M_eq.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_eq.c&lang=en#line-46) · [f128M_eq.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_eq.c&lang=en#line-55)

Source: [softfloat.h:363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-363) · [LMX adapter: number.lm2:15268](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15268) · [f128M_eq.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_eq.c&lang=en#line-46)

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

**Call shape [`f128M_eq_signaling`](../number.lm2#L15280):**

```lm2
number\float\softfloat\f128M_eq_signaling(input_arg1 input_arg2)
```

**C implementation — source variants:** [f128M_eq_signaling.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_eq_signaling.c&lang=en#line-46) · [f128M_eq_signaling.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_eq_signaling.c&lang=en#line-55)

Source: [softfloat.h:366](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-366) · [LMX adapter: number.lm2:15268](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15268) · [f128M_eq_signaling.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_eq_signaling.c&lang=en#line-46)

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

**Call shape [`f128M_isSignalingNaN`](../number.lm2#L15340):**

```lm2
number\float\softfloat\f128M_isSignalingNaN(input_arg1)
```

**C implementation:** [f128M_isSignalingNaN.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2F8086-SSE%2Ff128M_isSignalingNaN.c&lang=en#line-45)

Source: [softfloat.h:369](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-369) · [LMX adapter: number.lm2:15335](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15335) · [f128M_isSignalingNaN.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2F8086-SSE%2Ff128M_isSignalingNaN.c&lang=en#line-45)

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

**Call shape [`f128M_le`](../number.lm2#L15286):**

```lm2
number\float\softfloat\f128M_le(input_arg1 input_arg2)
```

**C implementation — source variants:** [f128M_le.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_le.c&lang=en#line-45) · [f128M_le.c:54](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_le.c&lang=en#line-54)

Source: [softfloat.h:364](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-364) · [LMX adapter: number.lm2:15268](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15268) · [f128M_le.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_le.c&lang=en#line-45)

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

**Call shape [`f128M_le_quiet`](../number.lm2#L15292):**

```lm2
number\float\softfloat\f128M_le_quiet(input_arg1 input_arg2)
```

**C implementation — source variants:** [f128M_le_quiet.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_le_quiet.c&lang=en#line-46) · [f128M_le_quiet.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_le_quiet.c&lang=en#line-55)

Source: [softfloat.h:367](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-367) · [LMX adapter: number.lm2:15268](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15268) · [f128M_le_quiet.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_le_quiet.c&lang=en#line-46)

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

**Call shape [`f128M_lt`](../number.lm2#L15298):**

```lm2
number\float\softfloat\f128M_lt(input_arg1 input_arg2)
```

**C implementation — source variants:** [f128M_lt.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_lt.c&lang=en#line-45) · [f128M_lt.c:54](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_lt.c&lang=en#line-54)

Source: [softfloat.h:365](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-365) · [LMX adapter: number.lm2:15268](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15268) · [f128M_lt.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_lt.c&lang=en#line-45)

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

**Call shape [`f128M_lt_quiet`](../number.lm2#L15304):**

```lm2
number\float\softfloat\f128M_lt_quiet(input_arg1 input_arg2)
```

**C implementation — source variants:** [f128M_lt_quiet.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_lt_quiet.c&lang=en#line-46) · [f128M_lt_quiet.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_lt_quiet.c&lang=en#line-55)

Source: [softfloat.h:368](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-368) · [LMX adapter: number.lm2:15268](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15268) · [f128M_lt_quiet.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_lt_quiet.c&lang=en#line-46)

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

**Call shape [`f128M_mul`](../number.lm2#L15038):**

```lm2
number\float\softfloat\f128M_mul(input_arg1 input_arg2 input_arg3)
```

**C implementation — source variants:** [f128M_mul.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_mul.c&lang=en#line-47) · [f128M_mul.c:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_mul.c&lang=en#line-57)

Source: [softfloat.h:355](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-355) · [LMX adapter: number.lm2:15017](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15017) · [f128M_mul.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_mul.c&lang=en#line-47)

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

**Call shape [`f128M_mulAdd`](../number.lm2#L15012):**

```lm2
number\float\softfloat\f128M_mulAdd(input_arg1 input_arg2 input_arg3 input_arg4)
```

**C implementation — source variants:** [f128M_mulAdd.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_mulAdd.c&lang=en#line-45) · [f128M_mulAdd.c:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_mulAdd.c&lang=en#line-73)

Source: [softfloat.h:357](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-357) · [LMX adapter: number.lm2:15004](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15004) · [f128M_mulAdd.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_mulAdd.c&lang=en#line-45)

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

**Call shape [`f128M_rem`](../number.lm2#L15045):**

```lm2
number\float\softfloat\f128M_rem(input_arg1 input_arg2 input_arg3)
```

**C implementation — source variants:** [f128M_rem.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_rem.c&lang=en#line-47) · [f128M_rem.c:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_rem.c&lang=en#line-57)

Source: [softfloat.h:361](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-361) · [LMX adapter: number.lm2:15017](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15017) · [f128M_rem.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_rem.c&lang=en#line-47)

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

**Call shape [`f128M_roundToInt`](../number.lm2#L15142):**

```lm2
number\float\softfloat\f128M_roundToInt(input_arg1 input_arg2 input_arg3 input_arg4)
```

**C implementation — source variants:** [f128M_roundToInt.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_roundToInt.c&lang=en#line-47) · [f128M_roundToInt.c:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_roundToInt.c&lang=en#line-62)

Source: [softfloat.h:352](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-352) · [LMX adapter: number.lm2:15132](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15132) · [f128M_roundToInt.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_roundToInt.c&lang=en#line-47) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=en#line-88)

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

**Call shape [`f128M_sqrt`](../number.lm2#L15074):**

```lm2
number\float\softfloat\f128M_sqrt(input_arg1 input_arg2)
```

**C implementation — source variants:** [f128M_sqrt.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_sqrt.c&lang=en#line-46) · [f128M_sqrt.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_sqrt.c&lang=en#line-55)

Source: [softfloat.h:362](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-362) · [LMX adapter: number.lm2:15068](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15068) · [f128M_sqrt.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_sqrt.c&lang=en#line-46)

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

**Call shape [`f128M_sub`](../number.lm2#L15052):**

```lm2
number\float\softfloat\f128M_sub(input_arg1 input_arg2 input_arg3)
```

**C implementation — source variants:** [f128M_sub.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_sub.c&lang=en#line-46) · [f128M_sub.c:84](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_sub.c&lang=en#line-84)

Source: [softfloat.h:354](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-354) · [LMX adapter: number.lm2:15017](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15017) · [f128M_sub.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_sub.c&lang=en#line-46)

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

**Call shape [`f128M_to_extF80M`](../number.lm2#L15063):**

```lm2
number\float\softfloat\f128M_to_extF80M(input_arg1 input_arg2)
```

**C implementation — source variants:** [f128M_to_extF80M.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_extF80M.c&lang=en#line-46) · [f128M_to_extF80M.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_extF80M.c&lang=en#line-55)

Source: [softfloat.h:351](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-351) · [LMX adapter: number.lm2:15057](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15057) · [f128M_to_extF80M.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_extF80M.c&lang=en#line-46)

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

**Call shape [`f128M_to_f16`](../number.lm2#L15313):**

```lm2
number\float\softfloat\f128M_to_f16(input_arg1)
```

**C implementation — source variants:** [f128M_to_f16.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_f16.c&lang=en#line-46) · [f128M_to_f16.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_f16.c&lang=en#line-55)

Source: [softfloat.h:348](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-348) · [LMX adapter: number.lm2:15308](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15308) · [f128M_to_f16.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_f16.c&lang=en#line-46)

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

**Call shape [`f128M_to_f32`](../number.lm2#L15322):**

```lm2
number\float\softfloat\f128M_to_f32(input_arg1)
```

**C implementation — source variants:** [f128M_to_f32.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_f32.c&lang=en#line-46) · [f128M_to_f32.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_f32.c&lang=en#line-55)

Source: [softfloat.h:349](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-349) · [LMX adapter: number.lm2:15317](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15317) · [f128M_to_f32.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_f32.c&lang=en#line-46)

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

**Call shape [`f128M_to_f64`](../number.lm2#L15331):**

```lm2
number\float\softfloat\f128M_to_f64(input_arg1)
```

**C implementation — source variants:** [f128M_to_f64.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_f64.c&lang=en#line-46) · [f128M_to_f64.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_f64.c&lang=en#line-55)

Source: [softfloat.h:350](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-350) · [LMX adapter: number.lm2:15326](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15326) · [f128M_to_f64.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_f64.c&lang=en#line-46)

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

**Call shape [`f128M_to_i32`](../number.lm2#L15088):**

```lm2
number\float\softfloat\f128M_to_i32(input_arg1 input_arg2 input_arg3)
```

**C implementation — source variants:** [f128M_to_i32.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_i32.c&lang=en#line-47) · [f128M_to_i32.c:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_i32.c&lang=en#line-57)

Source: [softfloat.h:342](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-342) · [LMX adapter: number.lm2:15079](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15079) · [f128M_to_i32.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_i32.c&lang=en#line-47) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=en#line-88)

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

**Call shape [`f128M_to_i32_r_minMag`](../number.lm2#L14966):**

```lm2
number\float\softfloat\f128M_to_i32_r_minMag(input_arg1 input_arg2)
```

**C implementation — source variants:** [f128M_to_i32_r_minMag.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_i32_r_minMag.c&lang=en#line-46) · [f128M_to_i32_r_minMag.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_i32_r_minMag.c&lang=en#line-55)

Source: [softfloat.h:346](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-346) · [LMX adapter: number.lm2:14959](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14959) · [f128M_to_i32_r_minMag.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_i32_r_minMag.c&lang=en#line-46) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=en#line-88)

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

**Call shape [`f128M_to_i64`](../number.lm2#L15101):**

```lm2
number\float\softfloat\f128M_to_i64(input_arg1 input_arg2 input_arg3)
```

**C implementation — source variants:** [f128M_to_i64.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_i64.c&lang=en#line-47) · [f128M_to_i64.c:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_i64.c&lang=en#line-57)

Source: [softfloat.h:343](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-343) · [LMX adapter: number.lm2:15092](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15092) · [f128M_to_i64.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_i64.c&lang=en#line-47) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=en#line-88)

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

**Call shape [`f128M_to_i64_r_minMag`](../number.lm2#L14977):**

```lm2
number\float\softfloat\f128M_to_i64_r_minMag(input_arg1 input_arg2)
```

**C implementation — source variants:** [f128M_to_i64_r_minMag.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_i64_r_minMag.c&lang=en#line-46) · [f128M_to_i64_r_minMag.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_i64_r_minMag.c&lang=en#line-55)

Source: [softfloat.h:347](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-347) · [LMX adapter: number.lm2:14970](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14970) · [f128M_to_i64_r_minMag.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_i64_r_minMag.c&lang=en#line-46) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=en#line-88)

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

**Call shape [`f128M_to_ui32`](../number.lm2#L15114):**

```lm2
number\float\softfloat\f128M_to_ui32(input_arg1 input_arg2 input_arg3)
```

**C implementation — source variants:** [f128M_to_ui32.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_ui32.c&lang=en#line-47) · [f128M_to_ui32.c:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_ui32.c&lang=en#line-57)

Source: [softfloat.h:340](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-340) · [LMX adapter: number.lm2:15105](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15105) · [f128M_to_ui32.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_ui32.c&lang=en#line-47) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=en#line-88)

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

**Call shape [`f128M_to_ui32_r_minMag`](../number.lm2#L14988):**

```lm2
number\float\softfloat\f128M_to_ui32_r_minMag(input_arg1 input_arg2)
```

**C implementation — source variants:** [f128M_to_ui32_r_minMag.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_ui32_r_minMag.c&lang=en#line-46) · [f128M_to_ui32_r_minMag.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_ui32_r_minMag.c&lang=en#line-55)

Source: [softfloat.h:344](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-344) · [LMX adapter: number.lm2:14981](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14981) · [f128M_to_ui32_r_minMag.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_ui32_r_minMag.c&lang=en#line-46) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=en#line-88)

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

**Call shape [`f128M_to_ui64`](../number.lm2#L15127):**

```lm2
number\float\softfloat\f128M_to_ui64(input_arg1 input_arg2 input_arg3)
```

**C implementation — source variants:** [f128M_to_ui64.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_ui64.c&lang=en#line-47) · [f128M_to_ui64.c:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_ui64.c&lang=en#line-57)

Source: [softfloat.h:341](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-341) · [LMX adapter: number.lm2:15118](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15118) · [f128M_to_ui64.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_ui64.c&lang=en#line-47) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=en#line-88)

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

**Call shape [`f128M_to_ui64_r_minMag`](../number.lm2#L14999):**

```lm2
number\float\softfloat\f128M_to_ui64_r_minMag(input_arg1 input_arg2)
```

**C implementation — source variants:** [f128M_to_ui64_r_minMag.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_ui64_r_minMag.c&lang=en#line-46) · [f128M_to_ui64_r_minMag.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_ui64_r_minMag.c&lang=en#line-55)

Source: [softfloat.h:345](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-345) · [LMX adapter: number.lm2:14992](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14992) · [f128M_to_ui64_r_minMag.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_ui64_r_minMag.c&lang=en#line-46) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=en#line-88)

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

**Call shape [`f128_add`](../number.lm2#L13446):**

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

Source: [softfloat.h:325](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-325) · [LMX adapter: number.lm2:13440](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13440) · [f128_add.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_add.c&lang=en#line-43)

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

**Call shape [`f128_div`](../number.lm2#L13452):**

```lm2
number\float\softfloat\f128_div(input_arg1 input_arg2)
```

**C implementation:** [f128_div.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_div.c&lang=en#line-44)

Source: [softfloat.h:329](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-329) · [LMX adapter: number.lm2:13440](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13440) · [f128_div.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_div.c&lang=en#line-44)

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

**Call shape [`f128_eq`](../number.lm2#L13491):**

```lm2
number\float\softfloat\f128_eq(input_arg1 input_arg2)
```

**C implementation:** [f128_eq.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_eq.c&lang=en#line-44)

Source: [softfloat.h:332](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-332) · [LMX adapter: number.lm2:13485](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13485) · [f128_eq.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_eq.c&lang=en#line-44)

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

**Call shape [`f128_eq_signaling`](../number.lm2#L13497):**

```lm2
number\float\softfloat\f128_eq_signaling(input_arg1 input_arg2)
```

**C implementation:** [f128_eq_signaling.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_eq_signaling.c&lang=en#line-43)

Source: [softfloat.h:335](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-335) · [LMX adapter: number.lm2:13485](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13485) · [f128_eq_signaling.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_eq_signaling.c&lang=en#line-43)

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

**Call shape [`f128_isSignalingNaN`](../number.lm2#L13566):**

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

Source: [softfloat.h:338](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-338) · [LMX adapter: number.lm2:13561](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13561) · [f128_isSignalingNaN.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_isSignalingNaN.c&lang=en#line-43)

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

**Call shape [`f128_le`](../number.lm2#L13503):**

```lm2
number\float\softfloat\f128_le(input_arg1 input_arg2)
```

**C implementation:** [f128_le.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_le.c&lang=en#line-43)

Source: [softfloat.h:333](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-333) · [LMX adapter: number.lm2:13485](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13485) · [f128_le.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_le.c&lang=en#line-43)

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

**Call shape [`f128_le_quiet`](../number.lm2#L13509):**

```lm2
number\float\softfloat\f128_le_quiet(input_arg1 input_arg2)
```

**C implementation:** [f128_le_quiet.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_le_quiet.c&lang=en#line-44)

Source: [softfloat.h:336](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-336) · [LMX adapter: number.lm2:13485](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13485) · [f128_le_quiet.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_le_quiet.c&lang=en#line-44)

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

**Call shape [`f128_lt`](../number.lm2#L13515):**

```lm2
number\float\softfloat\f128_lt(input_arg1 input_arg2)
```

**C implementation:** [f128_lt.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_lt.c&lang=en#line-43)

Source: [softfloat.h:334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-334) · [LMX adapter: number.lm2:13485](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13485) · [f128_lt.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_lt.c&lang=en#line-43)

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

**Call shape [`f128_lt_quiet`](../number.lm2#L13521):**

```lm2
number\float\softfloat\f128_lt_quiet(input_arg1 input_arg2)
```

**C implementation:** [f128_lt_quiet.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_lt_quiet.c&lang=en#line-44)

Source: [softfloat.h:337](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-337) · [LMX adapter: number.lm2:13485](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13485) · [f128_lt_quiet.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_lt_quiet.c&lang=en#line-44)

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

**Call shape [`f128_mul`](../number.lm2#L13458):**

```lm2
number\float\softfloat\f128_mul(input_arg1 input_arg2)
```

**C implementation:** [f128_mul.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_mul.c&lang=en#line-44)

Source: [softfloat.h:327](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-327) · [LMX adapter: number.lm2:13440](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13440) · [f128_mul.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_mul.c&lang=en#line-44)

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

**Call shape [`f128_mulAdd`](../number.lm2#L13481):**

```lm2
number\float\softfloat\f128_mulAdd(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [f128_mulAdd.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_mulAdd.c&lang=en#line-42)

Source: [softfloat.h:328](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-328) · [LMX adapter: number.lm2:13474](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13474) · [f128_mulAdd.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_mulAdd.c&lang=en#line-42)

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

**Call shape [`f128_rem`](../number.lm2#L13464):**

```lm2
number\float\softfloat\f128_rem(input_arg1 input_arg2)
```

**C implementation:** [f128_rem.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_rem.c&lang=en#line-44)

Source: [softfloat.h:330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-330) · [LMX adapter: number.lm2:13440](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13440) · [f128_rem.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_rem.c&lang=en#line-44)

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

**Call shape [`f128_roundToInt`](../number.lm2#L14284):**

```lm2
number\float\softfloat\f128_roundToInt(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [f128_roundToInt.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_roundToInt.c&lang=en#line-45)

Source: [softfloat.h:324](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-324) · [LMX adapter: number.lm2:14275](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14275) · [f128_roundToInt.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_roundToInt.c&lang=en#line-45) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=en#line-88)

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

**Call shape [`f128_sqrt`](../number.lm2#L13436):**

```lm2
number\float\softfloat\f128_sqrt(input_arg1)
```

**C implementation:** [f128_sqrt.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_sqrt.c&lang=en#line-44)

Source: [softfloat.h:331](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-331) · [LMX adapter: number.lm2:13431](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13431) · [f128_sqrt.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_sqrt.c&lang=en#line-44)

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

**Call shape [`f128_sub`](../number.lm2#L13470):**

```lm2
number\float\softfloat\f128_sub(input_arg1 input_arg2)
```

**C implementation:** [f128_sub.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_sub.c&lang=en#line-43)

Source: [softfloat.h:326](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-326) · [LMX adapter: number.lm2:13440](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13440) · [f128_sub.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_sub.c&lang=en#line-43)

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

**Call shape [`f128_to_extF80`](../number.lm2#L13530):**

```lm2
number\float\softfloat\f128_to_extF80(input_arg1)
```

**C implementation:** [f128_to_extF80.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_extF80.c&lang=en#line-44)

Source: [softfloat.h:323](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-323) · [LMX adapter: number.lm2:13525](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13525) · [f128_to_extF80.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_extF80.c&lang=en#line-44)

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

**Call shape [`f128_to_f16`](../number.lm2#L13539):**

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

Source: [softfloat.h:320](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-320) · [LMX adapter: number.lm2:13534](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13534) · [f128_to_f16.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_f16.c&lang=en#line-44)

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

**Call shape [`f128_to_f32`](../number.lm2#L13548):**

```lm2
number\float\softfloat\f128_to_f32(input_arg1)
```

**C implementation:** [f128_to_f32.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_f32.c&lang=en#line-44)

Source: [softfloat.h:321](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-321) · [LMX adapter: number.lm2:13543](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13543) · [f128_to_f32.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_f32.c&lang=en#line-44)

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

**Call shape [`f128_to_f64`](../number.lm2#L13557):**

```lm2
number\float\softfloat\f128_to_f64(input_arg1)
```

**C implementation:** [f128_to_f64.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_f64.c&lang=en#line-44)

Source: [softfloat.h:322](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-322) · [LMX adapter: number.lm2:13552](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13552) · [f128_to_f64.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_f64.c&lang=en#line-44)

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

**Call shape [`f128_to_i32`](../number.lm2#L14297):**

```lm2
number\float\softfloat\f128_to_i32(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [f128_to_i32.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_i32.c&lang=en#line-44)

Source: [softfloat.h:314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-314) · [LMX adapter: number.lm2:14288](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14288) · [f128_to_i32.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_i32.c&lang=en#line-44) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=en#line-88)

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

**Call shape [`f128_to_i32_r_minMag`](../number.lm2#L14237):**

```lm2
number\float\softfloat\f128_to_i32_r_minMag(input_arg1 input_arg2)
```

**C implementation:** [f128_to_i32_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_i32_r_minMag.c&lang=en#line-44)

Source: [softfloat.h:318](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-318) · [LMX adapter: number.lm2:14230](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14230) · [f128_to_i32_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_i32_r_minMag.c&lang=en#line-44) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=en#line-88)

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

**Call shape [`f128_to_i64`](../number.lm2#L14310):**

```lm2
number\float\softfloat\f128_to_i64(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [f128_to_i64.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_i64.c&lang=en#line-44)

Source: [softfloat.h:315](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-315) · [LMX adapter: number.lm2:14301](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14301) · [f128_to_i64.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_i64.c&lang=en#line-44) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=en#line-88)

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

**Call shape [`f128_to_i64_r_minMag`](../number.lm2#L14248):**

```lm2
number\float\softfloat\f128_to_i64_r_minMag(input_arg1 input_arg2)
```

**C implementation:** [f128_to_i64_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_i64_r_minMag.c&lang=en#line-44)

Source: [softfloat.h:319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-319) · [LMX adapter: number.lm2:14241](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14241) · [f128_to_i64_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_i64_r_minMag.c&lang=en#line-44) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=en#line-88)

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

**Call shape [`f128_to_ui32`](../number.lm2#L14323):**

```lm2
number\float\softfloat\f128_to_ui32(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [f128_to_ui32.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_ui32.c&lang=en#line-45)

Source: [softfloat.h:312](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-312) · [LMX adapter: number.lm2:14314](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14314) · [f128_to_ui32.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_ui32.c&lang=en#line-45) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=en#line-88)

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

**Call shape [`f128_to_ui32_r_minMag`](../number.lm2#L14259):**

```lm2
number\float\softfloat\f128_to_ui32_r_minMag(input_arg1 input_arg2)
```

**C implementation:** [f128_to_ui32_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_ui32_r_minMag.c&lang=en#line-44)

Source: [softfloat.h:316](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-316) · [LMX adapter: number.lm2:14252](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14252) · [f128_to_ui32_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_ui32_r_minMag.c&lang=en#line-44) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=en#line-88)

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

**Call shape [`f128_to_ui64`](../number.lm2#L14336):**

```lm2
number\float\softfloat\f128_to_ui64(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [f128_to_ui64.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_ui64.c&lang=en#line-45)

Source: [softfloat.h:313](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-313) · [LMX adapter: number.lm2:14327](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14327) · [f128_to_ui64.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_ui64.c&lang=en#line-45) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=en#line-88)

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

**Call shape [`f128_to_ui64_r_minMag`](../number.lm2#L14270):**

```lm2
number\float\softfloat\f128_to_ui64_r_minMag(input_arg1 input_arg2)
```

**C implementation:** [f128_to_ui64_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_ui64_r_minMag.c&lang=en#line-44)

Source: [softfloat.h:317](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-317) · [LMX adapter: number.lm2:14263](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14263) · [f128_to_ui64_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_ui64_r_minMag.c&lang=en#line-44) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=en#line-88)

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

**Call shape [`f16_add`](../number.lm2#L13598):**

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

Source: [softfloat.h:157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-157) · [LMX adapter: number.lm2:13592](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13592) · [f16_add.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_add.c&lang=en#line-43)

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

**Call shape [`f16_div`](../number.lm2#L13604):**

```lm2
number\float\softfloat\f16_div(input_arg1 input_arg2)
```

**C implementation:** [f16_div.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_div.c&lang=en#line-47)

Source: [softfloat.h:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-161) · [LMX adapter: number.lm2:13592](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13592) · [f16_div.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_div.c&lang=en#line-47)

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

**Call shape [`f16_eq`](../number.lm2#L13643):**

```lm2
number\float\softfloat\f16_eq(input_arg1 input_arg2)
```

**C implementation:** [f16_eq.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_eq.c&lang=en#line-44)

Source: [softfloat.h:164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-164) · [LMX adapter: number.lm2:13637](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13637) · [f16_eq.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_eq.c&lang=en#line-44)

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

**Call shape [`f16_eq_signaling`](../number.lm2#L13649):**

```lm2
number\float\softfloat\f16_eq_signaling(input_arg1 input_arg2)
```

**C implementation:** [f16_eq_signaling.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_eq_signaling.c&lang=en#line-43)

Source: [softfloat.h:167](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-167) · [LMX adapter: number.lm2:13637](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13637) · [f16_eq_signaling.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_eq_signaling.c&lang=en#line-43)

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

**Call shape [`f16_isSignalingNaN`](../number.lm2#L13718):**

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

Source: [softfloat.h:170](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-170) · [LMX adapter: number.lm2:13713](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13713) · [f16_isSignalingNaN.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_isSignalingNaN.c&lang=en#line-43)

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

**Call shape [`f16_le`](../number.lm2#L13655):**

```lm2
number\float\softfloat\f16_le(input_arg1 input_arg2)
```

**C implementation:** [f16_le.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_le.c&lang=en#line-43)

Source: [softfloat.h:165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-165) · [LMX adapter: number.lm2:13637](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13637) · [f16_le.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_le.c&lang=en#line-43)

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

**Call shape [`f16_le_quiet`](../number.lm2#L13661):**

```lm2
number\float\softfloat\f16_le_quiet(input_arg1 input_arg2)
```

**C implementation:** [f16_le_quiet.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_le_quiet.c&lang=en#line-44)

Source: [softfloat.h:168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-168) · [LMX adapter: number.lm2:13637](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13637) · [f16_le_quiet.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_le_quiet.c&lang=en#line-44)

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

**Call shape [`f16_lt`](../number.lm2#L13667):**

```lm2
number\float\softfloat\f16_lt(input_arg1 input_arg2)
```

**C implementation:** [f16_lt.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_lt.c&lang=en#line-43)

Source: [softfloat.h:166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-166) · [LMX adapter: number.lm2:13637](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13637) · [f16_lt.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_lt.c&lang=en#line-43)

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

**Call shape [`f16_lt_quiet`](../number.lm2#L13673):**

```lm2
number\float\softfloat\f16_lt_quiet(input_arg1 input_arg2)
```

**C implementation:** [f16_lt_quiet.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_lt_quiet.c&lang=en#line-44)

Source: [softfloat.h:169](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-169) · [LMX adapter: number.lm2:13637](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13637) · [f16_lt_quiet.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_lt_quiet.c&lang=en#line-44)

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

**Call shape [`f16_mul`](../number.lm2#L13610):**

```lm2
number\float\softfloat\f16_mul(input_arg1 input_arg2)
```

**C implementation:** [f16_mul.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_mul.c&lang=en#line-44)

Source: [softfloat.h:159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-159) · [LMX adapter: number.lm2:13592](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13592) · [f16_mul.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_mul.c&lang=en#line-44)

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

**Call shape [`f16_mulAdd`](../number.lm2#L13633):**

```lm2
number\float\softfloat\f16_mulAdd(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [f16_mulAdd.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_mulAdd.c&lang=en#line-42)

Source: [softfloat.h:160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-160) · [LMX adapter: number.lm2:13626](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13626) · [f16_mulAdd.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_mulAdd.c&lang=en#line-42)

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

**Call shape [`f16_rem`](../number.lm2#L13616):**

```lm2
number\float\softfloat\f16_rem(input_arg1 input_arg2)
```

**C implementation:** [f16_rem.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_rem.c&lang=en#line-44)

Source: [softfloat.h:162](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-162) · [LMX adapter: number.lm2:13592](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13592) · [f16_rem.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_rem.c&lang=en#line-44)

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

**Call shape [`f16_roundToInt`](../number.lm2#L14417):**

```lm2
number\float\softfloat\f16_roundToInt(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [f16_roundToInt.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_roundToInt.c&lang=en#line-44)

Source: [softfloat.h:156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-156) · [LMX adapter: number.lm2:14408](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14408) · [f16_roundToInt.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_roundToInt.c&lang=en#line-44) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=en#line-88)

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

**Call shape [`f16_sqrt`](../number.lm2#L13588):**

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

Source: [softfloat.h:163](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-163) · [LMX adapter: number.lm2:13583](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13583) · [f16_sqrt.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_sqrt.c&lang=en#line-47)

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

**Call shape [`f16_sub`](../number.lm2#L13622):**

```lm2
number\float\softfloat\f16_sub(input_arg1 input_arg2)
```

**C implementation:** [f16_sub.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_sub.c&lang=en#line-43)

Source: [softfloat.h:158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-158) · [LMX adapter: number.lm2:13592](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13592) · [f16_sub.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_sub.c&lang=en#line-43)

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

**Call shape [`f16_to_extF80`](../number.lm2#L13682):**

```lm2
number\float\softfloat\f16_to_extF80(input_arg1)
```

**C implementation:** [f16_to_extF80.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_extF80.c&lang=en#line-44)

Source: [softfloat.h:151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-151) · [LMX adapter: number.lm2:13677](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13677) · [f16_to_extF80.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_extF80.c&lang=en#line-44)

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

**Call shape [`f16_to_extF80M`](../number.lm2#L14392):**

```lm2
number\float\softfloat\f16_to_extF80M(input_arg1 input_arg2)
```

**C implementation — source variants:** [f16_to_extF80M.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_extF80M.c&lang=en#line-46) · [f16_to_extF80M.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_extF80M.c&lang=en#line-55)

Source: [softfloat.h:154](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-154) · [LMX adapter: number.lm2:14386](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14386) · [f16_to_extF80M.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_extF80M.c&lang=en#line-46)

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

**Call shape [`f16_to_f128`](../number.lm2#L13691):**

```lm2
number\float\softfloat\f16_to_f128(input_arg1)
```

**C implementation:** [f16_to_f128.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_f128.c&lang=en#line-44)

Source: [softfloat.h:152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-152) · [LMX adapter: number.lm2:13686](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13686) · [f16_to_f128.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_f128.c&lang=en#line-44)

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

**Call shape [`f16_to_f128M`](../number.lm2#L14403):**

```lm2
number\float\softfloat\f16_to_f128M(input_arg1 input_arg2)
```

**C implementation — source variants:** [f16_to_f128M.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_f128M.c&lang=en#line-46) · [f16_to_f128M.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_f128M.c&lang=en#line-55)

Source: [softfloat.h:155](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-155) · [LMX adapter: number.lm2:14397](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14397) · [f16_to_f128M.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_f128M.c&lang=en#line-46)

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

**Call shape [`f16_to_f32`](../number.lm2#L13700):**

```lm2
number\float\softfloat\f16_to_f32(input_arg1)
```

**C implementation:** [f16_to_f32.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_f32.c&lang=en#line-44)

Source: [softfloat.h:148](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-148) · [LMX adapter: number.lm2:13695](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13695) · [f16_to_f32.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_f32.c&lang=en#line-44)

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

**Call shape [`f16_to_f64`](../number.lm2#L13709):**

```lm2
number\float\softfloat\f16_to_f64(input_arg1)
```

**C implementation:** [f16_to_f64.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_f64.c&lang=en#line-44)

Source: [softfloat.h:149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-149) · [LMX adapter: number.lm2:13704](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13704) · [f16_to_f64.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_f64.c&lang=en#line-44)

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

**Call shape [`f16_to_i32`](../number.lm2#L14430):**

```lm2
number\float\softfloat\f16_to_i32(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [f16_to_i32.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_i32.c&lang=en#line-44)

Source: [softfloat.h:142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-142) · [LMX adapter: number.lm2:14421](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14421) · [f16_to_i32.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_i32.c&lang=en#line-44) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=en#line-88)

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

**Call shape [`f16_to_i32_r_minMag`](../number.lm2#L14348):**

```lm2
number\float\softfloat\f16_to_i32_r_minMag(input_arg1 input_arg2)
```

**C implementation:** [f16_to_i32_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_i32_r_minMag.c&lang=en#line-44)

Source: [softfloat.h:146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-146) · [LMX adapter: number.lm2:14341](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14341) · [f16_to_i32_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_i32_r_minMag.c&lang=en#line-44) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=en#line-88)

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

**Call shape [`f16_to_i64`](../number.lm2#L14443):**

```lm2
number\float\softfloat\f16_to_i64(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [f16_to_i64.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_i64.c&lang=en#line-44)

Source: [softfloat.h:143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-143) · [LMX adapter: number.lm2:14434](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14434) · [f16_to_i64.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_i64.c&lang=en#line-44) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=en#line-88)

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

**Call shape [`f16_to_i64_r_minMag`](../number.lm2#L14359):**

```lm2
number\float\softfloat\f16_to_i64_r_minMag(input_arg1 input_arg2)
```

**C implementation:** [f16_to_i64_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_i64_r_minMag.c&lang=en#line-44)

Source: [softfloat.h:147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-147) · [LMX adapter: number.lm2:14352](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14352) · [f16_to_i64_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_i64_r_minMag.c&lang=en#line-44) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=en#line-88)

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

**Call shape [`f16_to_ui32`](../number.lm2#L14456):**

```lm2
number\float\softfloat\f16_to_ui32(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [f16_to_ui32.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_ui32.c&lang=en#line-44)

Source: [softfloat.h:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-140) · [LMX adapter: number.lm2:14447](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14447) · [f16_to_ui32.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_ui32.c&lang=en#line-44) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=en#line-88)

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

**Call shape [`f16_to_ui32_r_minMag`](../number.lm2#L14370):**

```lm2
number\float\softfloat\f16_to_ui32_r_minMag(input_arg1 input_arg2)
```

**C implementation:** [f16_to_ui32_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_ui32_r_minMag.c&lang=en#line-44)

Source: [softfloat.h:144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-144) · [LMX adapter: number.lm2:14363](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14363) · [f16_to_ui32_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_ui32_r_minMag.c&lang=en#line-44) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=en#line-88)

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

**Call shape [`f16_to_ui64`](../number.lm2#L14469):**

```lm2
number\float\softfloat\f16_to_ui64(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [f16_to_ui64.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_ui64.c&lang=en#line-44)

Source: [softfloat.h:141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-141) · [LMX adapter: number.lm2:14460](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14460) · [f16_to_ui64.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_ui64.c&lang=en#line-44) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=en#line-88)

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

**Call shape [`f16_to_ui64_r_minMag`](../number.lm2#L14381):**

```lm2
number\float\softfloat\f16_to_ui64_r_minMag(input_arg1 input_arg2)
```

**C implementation:** [f16_to_ui64_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_ui64_r_minMag.c&lang=en#line-44)

Source: [softfloat.h:145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-145) · [LMX adapter: number.lm2:14374](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14374) · [f16_to_ui64_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_ui64_r_minMag.c&lang=en#line-44) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=en#line-88)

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

**Call shape [`f32_add`](../number.lm2#L13750):**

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

Source: [softfloat.h:192](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-192) · [LMX adapter: number.lm2:13744](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13744) · [f32_add.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_add.c&lang=en#line-43)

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

**Call shape [`f32_div`](../number.lm2#L13756):**

```lm2
number\float\softfloat\f32_div(input_arg1 input_arg2)
```

**C implementation:** [f32_div.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_div.c&lang=en#line-44)

Source: [softfloat.h:196](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-196) · [LMX adapter: number.lm2:13744](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13744) · [f32_div.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_div.c&lang=en#line-44)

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

**Call shape [`f32_eq`](../number.lm2#L13795):**

```lm2
number\float\softfloat\f32_eq(input_arg1 input_arg2)
```

**C implementation:** [f32_eq.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_eq.c&lang=en#line-44)

Source: [softfloat.h:199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-199) · [LMX adapter: number.lm2:13789](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13789) · [f32_eq.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_eq.c&lang=en#line-44)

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

**Call shape [`f32_eq_signaling`](../number.lm2#L13801):**

```lm2
number\float\softfloat\f32_eq_signaling(input_arg1 input_arg2)
```

**C implementation:** [f32_eq_signaling.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_eq_signaling.c&lang=en#line-43)

Source: [softfloat.h:202](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-202) · [LMX adapter: number.lm2:13789](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13789) · [f32_eq_signaling.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_eq_signaling.c&lang=en#line-43)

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

**Call shape [`f32_isSignalingNaN`](../number.lm2#L13870):**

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

Source: [softfloat.h:205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-205) · [LMX adapter: number.lm2:13865](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13865) · [f32_isSignalingNaN.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_isSignalingNaN.c&lang=en#line-43)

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

**Call shape [`f32_le`](../number.lm2#L13807):**

```lm2
number\float\softfloat\f32_le(input_arg1 input_arg2)
```

**C implementation:** [f32_le.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_le.c&lang=en#line-43)

Source: [softfloat.h:200](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-200) · [LMX adapter: number.lm2:13789](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13789) · [f32_le.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_le.c&lang=en#line-43)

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

**Call shape [`f32_le_quiet`](../number.lm2#L13813):**

```lm2
number\float\softfloat\f32_le_quiet(input_arg1 input_arg2)
```

**C implementation:** [f32_le_quiet.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_le_quiet.c&lang=en#line-44)

Source: [softfloat.h:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-203) · [LMX adapter: number.lm2:13789](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13789) · [f32_le_quiet.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_le_quiet.c&lang=en#line-44)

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

**Call shape [`f32_lt`](../number.lm2#L13819):**

```lm2
number\float\softfloat\f32_lt(input_arg1 input_arg2)
```

**C implementation:** [f32_lt.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_lt.c&lang=en#line-43)

Source: [softfloat.h:201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-201) · [LMX adapter: number.lm2:13789](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13789) · [f32_lt.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_lt.c&lang=en#line-43)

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

**Call shape [`f32_lt_quiet`](../number.lm2#L13825):**

```lm2
number\float\softfloat\f32_lt_quiet(input_arg1 input_arg2)
```

**C implementation:** [f32_lt_quiet.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_lt_quiet.c&lang=en#line-44)

Source: [softfloat.h:204](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-204) · [LMX adapter: number.lm2:13789](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13789) · [f32_lt_quiet.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_lt_quiet.c&lang=en#line-44)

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

**Call shape [`f32_mul`](../number.lm2#L13762):**

```lm2
number\float\softfloat\f32_mul(input_arg1 input_arg2)
```

**C implementation:** [f32_mul.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_mul.c&lang=en#line-44)

Source: [softfloat.h:194](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-194) · [LMX adapter: number.lm2:13744](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13744) · [f32_mul.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_mul.c&lang=en#line-44)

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

**Call shape [`f32_mulAdd`](../number.lm2#L13785):**

```lm2
number\float\softfloat\f32_mulAdd(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [f32_mulAdd.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_mulAdd.c&lang=en#line-42)

Source: [softfloat.h:195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-195) · [LMX adapter: number.lm2:13778](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13778) · [f32_mulAdd.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_mulAdd.c&lang=en#line-42)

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

**Call shape [`f32_rem`](../number.lm2#L13768):**

```lm2
number\float\softfloat\f32_rem(input_arg1 input_arg2)
```

**C implementation:** [f32_rem.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_rem.c&lang=en#line-44)

Source: [softfloat.h:197](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-197) · [LMX adapter: number.lm2:13744](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13744) · [f32_rem.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_rem.c&lang=en#line-44)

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

**Call shape [`f32_roundToInt`](../number.lm2#L14550):**

```lm2
number\float\softfloat\f32_roundToInt(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [f32_roundToInt.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_roundToInt.c&lang=en#line-44)

Source: [softfloat.h:191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-191) · [LMX adapter: number.lm2:14541](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14541) · [f32_roundToInt.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_roundToInt.c&lang=en#line-44) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=en#line-88)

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

**Call shape [`f32_sqrt`](../number.lm2#L13740):**

```lm2
number\float\softfloat\f32_sqrt(input_arg1)
```

**C implementation:** [f32_sqrt.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_sqrt.c&lang=en#line-44)

Source: [softfloat.h:198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-198) · [LMX adapter: number.lm2:13735](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13735) · [f32_sqrt.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_sqrt.c&lang=en#line-44)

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

**Call shape [`f32_sub`](../number.lm2#L13774):**

```lm2
number\float\softfloat\f32_sub(input_arg1 input_arg2)
```

**C implementation:** [f32_sub.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_sub.c&lang=en#line-43)

Source: [softfloat.h:193](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-193) · [LMX adapter: number.lm2:13744](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13744) · [f32_sub.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_sub.c&lang=en#line-43)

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

**Call shape [`f32_to_extF80`](../number.lm2#L13834):**

```lm2
number\float\softfloat\f32_to_extF80(input_arg1)
```

**C implementation:** [f32_to_extF80.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_extF80.c&lang=en#line-44)

Source: [softfloat.h:186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-186) · [LMX adapter: number.lm2:13829](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13829) · [f32_to_extF80.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_extF80.c&lang=en#line-44)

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

**Call shape [`f32_to_extF80M`](../number.lm2#L14525):**

```lm2
number\float\softfloat\f32_to_extF80M(input_arg1 input_arg2)
```

**C implementation — source variants:** [f32_to_extF80M.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_extF80M.c&lang=en#line-46) · [f32_to_extF80M.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_extF80M.c&lang=en#line-55)

Source: [softfloat.h:189](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-189) · [LMX adapter: number.lm2:14519](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14519) · [f32_to_extF80M.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_extF80M.c&lang=en#line-46)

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

**Call shape [`f32_to_f128`](../number.lm2#L13843):**

```lm2
number\float\softfloat\f32_to_f128(input_arg1)
```

**C implementation:** [f32_to_f128.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_f128.c&lang=en#line-44)

Source: [softfloat.h:187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-187) · [LMX adapter: number.lm2:13838](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13838) · [f32_to_f128.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_f128.c&lang=en#line-44)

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

**Call shape [`f32_to_f128M`](../number.lm2#L14536):**

```lm2
number\float\softfloat\f32_to_f128M(input_arg1 input_arg2)
```

**C implementation — source variants:** [f32_to_f128M.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_f128M.c&lang=en#line-46) · [f32_to_f128M.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_f128M.c&lang=en#line-55)

Source: [softfloat.h:190](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-190) · [LMX adapter: number.lm2:14530](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14530) · [f32_to_f128M.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_f128M.c&lang=en#line-46)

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

**Call shape [`f32_to_f16`](../number.lm2#L13852):**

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

Source: [softfloat.h:183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-183) · [LMX adapter: number.lm2:13847](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13847) · [f32_to_f16.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_f16.c&lang=en#line-44)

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

**Call shape [`f32_to_f64`](../number.lm2#L13861):**

```lm2
number\float\softfloat\f32_to_f64(input_arg1)
```

**C implementation:** [f32_to_f64.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_f64.c&lang=en#line-44)

Source: [softfloat.h:184](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-184) · [LMX adapter: number.lm2:13856](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13856) · [f32_to_f64.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_f64.c&lang=en#line-44)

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

**Call shape [`f32_to_i32`](../number.lm2#L14563):**

```lm2
number\float\softfloat\f32_to_i32(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [f32_to_i32.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_i32.c&lang=en#line-44)

Source: [softfloat.h:177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-177) · [LMX adapter: number.lm2:14554](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14554) · [f32_to_i32.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_i32.c&lang=en#line-44) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=en#line-88)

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

**Call shape [`f32_to_i32_r_minMag`](../number.lm2#L14481):**

```lm2
number\float\softfloat\f32_to_i32_r_minMag(input_arg1 input_arg2)
```

**C implementation:** [f32_to_i32_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_i32_r_minMag.c&lang=en#line-44)

Source: [softfloat.h:181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-181) · [LMX adapter: number.lm2:14474](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14474) · [f32_to_i32_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_i32_r_minMag.c&lang=en#line-44) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=en#line-88)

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

**Call shape [`f32_to_i64`](../number.lm2#L14576):**

```lm2
number\float\softfloat\f32_to_i64(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [f32_to_i64.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_i64.c&lang=en#line-44)

Source: [softfloat.h:178](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-178) · [LMX adapter: number.lm2:14567](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14567) · [f32_to_i64.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_i64.c&lang=en#line-44) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=en#line-88)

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

**Call shape [`f32_to_i64_r_minMag`](../number.lm2#L14492):**

```lm2
number\float\softfloat\f32_to_i64_r_minMag(input_arg1 input_arg2)
```

**C implementation:** [f32_to_i64_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_i64_r_minMag.c&lang=en#line-44)

Source: [softfloat.h:182](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-182) · [LMX adapter: number.lm2:14485](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14485) · [f32_to_i64_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_i64_r_minMag.c&lang=en#line-44) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=en#line-88)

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

**Call shape [`f32_to_ui32`](../number.lm2#L14589):**

```lm2
number\float\softfloat\f32_to_ui32(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [f32_to_ui32.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_ui32.c&lang=en#line-44)

Source: [softfloat.h:175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-175) · [LMX adapter: number.lm2:14580](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14580) · [f32_to_ui32.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_ui32.c&lang=en#line-44) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=en#line-88)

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

**Call shape [`f32_to_ui32_r_minMag`](../number.lm2#L14503):**

```lm2
number\float\softfloat\f32_to_ui32_r_minMag(input_arg1 input_arg2)
```

**C implementation:** [f32_to_ui32_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_ui32_r_minMag.c&lang=en#line-44)

Source: [softfloat.h:179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-179) · [LMX adapter: number.lm2:14496](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14496) · [f32_to_ui32_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_ui32_r_minMag.c&lang=en#line-44) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=en#line-88)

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

**Call shape [`f32_to_ui64`](../number.lm2#L14602):**

```lm2
number\float\softfloat\f32_to_ui64(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [f32_to_ui64.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_ui64.c&lang=en#line-44)

Source: [softfloat.h:176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-176) · [LMX adapter: number.lm2:14593](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14593) · [f32_to_ui64.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_ui64.c&lang=en#line-44) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=en#line-88)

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

**Call shape [`f32_to_ui64_r_minMag`](../number.lm2#L14514):**

```lm2
number\float\softfloat\f32_to_ui64_r_minMag(input_arg1 input_arg2)
```

**C implementation:** [f32_to_ui64_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_ui64_r_minMag.c&lang=en#line-44)

Source: [softfloat.h:180](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-180) · [LMX adapter: number.lm2:14507](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14507) · [f32_to_ui64_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_ui64_r_minMag.c&lang=en#line-44) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=en#line-88)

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

**Call shape [`f64_add`](../number.lm2#L13902):**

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

Source: [softfloat.h:227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-227) · [LMX adapter: number.lm2:13896](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13896) · [f64_add.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_add.c&lang=en#line-43)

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
        uint_fast8_t:
            old_mode := SoftFloatNative\roundingMode()
            old_flags := SoftFloatNative\exceptionFlags()
        SoftFloatNative\setRoundingMode(SoftFloatNative\roundToNearestEven())
        SoftFloatNative\setExceptionFlags(0)
        number\float\softfloat\float64_t: a b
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

**Call shape [`f64_div`](../number.lm2#L13908):**

```lm2
number\float\softfloat\f64_div(input_arg1 input_arg2)
```

**C implementation:** [f64_div.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_div.c&lang=en#line-44)

Source: [softfloat.h:231](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-231) · [LMX adapter: number.lm2:13896](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13896) · [f64_div.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_div.c&lang=en#line-44)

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

**Call shape [`f64_eq`](../number.lm2#L13947):**

```lm2
number\float\softfloat\f64_eq(input_arg1 input_arg2)
```

**C implementation:** [f64_eq.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_eq.c&lang=en#line-44)

Source: [softfloat.h:234](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-234) · [LMX adapter: number.lm2:13941](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13941) · [f64_eq.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_eq.c&lang=en#line-44)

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

**Call shape [`f64_eq_signaling`](../number.lm2#L13953):**

```lm2
number\float\softfloat\f64_eq_signaling(input_arg1 input_arg2)
```

**C implementation:** [f64_eq_signaling.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_eq_signaling.c&lang=en#line-43)

Source: [softfloat.h:237](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-237) · [LMX adapter: number.lm2:13941](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13941) · [f64_eq_signaling.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_eq_signaling.c&lang=en#line-43)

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

**Call shape [`f64_isSignalingNaN`](../number.lm2#L14022):**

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

Source: [softfloat.h:240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-240) · [LMX adapter: number.lm2:14017](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14017) · [f64_isSignalingNaN.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_isSignalingNaN.c&lang=en#line-43)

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

**Call shape [`f64_le`](../number.lm2#L13959):**

```lm2
number\float\softfloat\f64_le(input_arg1 input_arg2)
```

**C implementation:** [f64_le.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_le.c&lang=en#line-43)

Source: [softfloat.h:235](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-235) · [LMX adapter: number.lm2:13941](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13941) · [f64_le.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_le.c&lang=en#line-43)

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

**Call shape [`f64_le_quiet`](../number.lm2#L13965):**

```lm2
number\float\softfloat\f64_le_quiet(input_arg1 input_arg2)
```

**C implementation:** [f64_le_quiet.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_le_quiet.c&lang=en#line-44)

Source: [softfloat.h:238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-238) · [LMX adapter: number.lm2:13941](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13941) · [f64_le_quiet.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_le_quiet.c&lang=en#line-44)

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

**Call shape [`f64_lt`](../number.lm2#L13971):**

```lm2
number\float\softfloat\f64_lt(input_arg1 input_arg2)
```

**C implementation:** [f64_lt.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_lt.c&lang=en#line-43)

Source: [softfloat.h:236](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-236) · [LMX adapter: number.lm2:13941](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13941) · [f64_lt.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_lt.c&lang=en#line-43)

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

**Call shape [`f64_lt_quiet`](../number.lm2#L13977):**

```lm2
number\float\softfloat\f64_lt_quiet(input_arg1 input_arg2)
```

**C implementation:** [f64_lt_quiet.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_lt_quiet.c&lang=en#line-44)

Source: [softfloat.h:239](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-239) · [LMX adapter: number.lm2:13941](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13941) · [f64_lt_quiet.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_lt_quiet.c&lang=en#line-44)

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

**Call shape [`f64_mul`](../number.lm2#L13914):**

```lm2
number\float\softfloat\f64_mul(input_arg1 input_arg2)
```

**C implementation:** [f64_mul.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_mul.c&lang=en#line-44)

Source: [softfloat.h:229](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-229) · [LMX adapter: number.lm2:13896](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13896) · [f64_mul.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_mul.c&lang=en#line-44)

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

**Call shape [`f64_mulAdd`](../number.lm2#L13937):**

```lm2
number\float\softfloat\f64_mulAdd(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [f64_mulAdd.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_mulAdd.c&lang=en#line-42)

Source: [softfloat.h:230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-230) · [LMX adapter: number.lm2:13930](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13930) · [f64_mulAdd.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_mulAdd.c&lang=en#line-42)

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

**Call shape [`f64_rem`](../number.lm2#L13920):**

```lm2
number\float\softfloat\f64_rem(input_arg1 input_arg2)
```

**C implementation:** [f64_rem.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_rem.c&lang=en#line-44)

Source: [softfloat.h:232](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-232) · [LMX adapter: number.lm2:13896](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13896) · [f64_rem.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_rem.c&lang=en#line-44)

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

**Call shape [`f64_roundToInt`](../number.lm2#L14683):**

```lm2
number\float\softfloat\f64_roundToInt(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [f64_roundToInt.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_roundToInt.c&lang=en#line-44)

Source: [softfloat.h:226](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-226) · [LMX adapter: number.lm2:14674](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14674) · [f64_roundToInt.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_roundToInt.c&lang=en#line-44) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=en#line-88)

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

**Call shape [`f64_sqrt`](../number.lm2#L13892):**

```lm2
number\float\softfloat\f64_sqrt(input_arg1)
```

**C implementation:** [f64_sqrt.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_sqrt.c&lang=en#line-44)

Source: [softfloat.h:233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-233) · [LMX adapter: number.lm2:13887](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13887) · [f64_sqrt.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_sqrt.c&lang=en#line-44)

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

**Call shape [`f64_sub`](../number.lm2#L13926):**

```lm2
number\float\softfloat\f64_sub(input_arg1 input_arg2)
```

**C implementation:** [f64_sub.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_sub.c&lang=en#line-43)

Source: [softfloat.h:228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-228) · [LMX adapter: number.lm2:13896](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13896) · [f64_sub.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_sub.c&lang=en#line-43)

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

**Call shape [`f64_to_extF80`](../number.lm2#L13986):**

```lm2
number\float\softfloat\f64_to_extF80(input_arg1)
```

**C implementation:** [f64_to_extF80.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_extF80.c&lang=en#line-44)

Source: [softfloat.h:221](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-221) · [LMX adapter: number.lm2:13981](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13981) · [f64_to_extF80.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_extF80.c&lang=en#line-44)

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

**Call shape [`f64_to_extF80M`](../number.lm2#L14658):**

```lm2
number\float\softfloat\f64_to_extF80M(input_arg1 input_arg2)
```

**C implementation — source variants:** [f64_to_extF80M.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_extF80M.c&lang=en#line-46) · [f64_to_extF80M.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_extF80M.c&lang=en#line-55)

Source: [softfloat.h:224](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-224) · [LMX adapter: number.lm2:14652](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14652) · [f64_to_extF80M.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_extF80M.c&lang=en#line-46)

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

**Call shape [`f64_to_f128`](../number.lm2#L13995):**

```lm2
number\float\softfloat\f64_to_f128(input_arg1)
```

**C implementation:** [f64_to_f128.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_f128.c&lang=en#line-44)

Source: [softfloat.h:222](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-222) · [LMX adapter: number.lm2:13990](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13990) · [f64_to_f128.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_f128.c&lang=en#line-44)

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

**Call shape [`f64_to_f128M`](../number.lm2#L14669):**

```lm2
number\float\softfloat\f64_to_f128M(input_arg1 input_arg2)
```

**C implementation — source variants:** [f64_to_f128M.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_f128M.c&lang=en#line-46) · [f64_to_f128M.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_f128M.c&lang=en#line-55)

Source: [softfloat.h:225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-225) · [LMX adapter: number.lm2:14663](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14663) · [f64_to_f128M.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_f128M.c&lang=en#line-46)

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

**Call shape [`f64_to_f16`](../number.lm2#L14004):**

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

Source: [softfloat.h:218](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-218) · [LMX adapter: number.lm2:13999](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-13999) · [f64_to_f16.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_f16.c&lang=en#line-44)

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

**Call shape [`f64_to_f32`](../number.lm2#L14013):**

```lm2
number\float\softfloat\f64_to_f32(input_arg1)
```

**C implementation:** [f64_to_f32.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_f32.c&lang=en#line-44)

Source: [softfloat.h:219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-219) · [LMX adapter: number.lm2:14008](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14008) · [f64_to_f32.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_f32.c&lang=en#line-44)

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

**Call shape [`f64_to_i32`](../number.lm2#L14696):**

```lm2
number\float\softfloat\f64_to_i32(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [f64_to_i32.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_i32.c&lang=en#line-44)

Source: [softfloat.h:212](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-212) · [LMX adapter: number.lm2:14687](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14687) · [f64_to_i32.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_i32.c&lang=en#line-44) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=en#line-88)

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

**Call shape [`f64_to_i32_r_minMag`](../number.lm2#L14614):**

```lm2
number\float\softfloat\f64_to_i32_r_minMag(input_arg1 input_arg2)
```

**C implementation:** [f64_to_i32_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_i32_r_minMag.c&lang=en#line-44)

Source: [softfloat.h:216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-216) · [LMX adapter: number.lm2:14607](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14607) · [f64_to_i32_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_i32_r_minMag.c&lang=en#line-44) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=en#line-88)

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

**Call shape [`f64_to_i64`](../number.lm2#L14709):**

```lm2
number\float\softfloat\f64_to_i64(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [f64_to_i64.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_i64.c&lang=en#line-44)

Source: [softfloat.h:213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-213) · [LMX adapter: number.lm2:14700](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14700) · [f64_to_i64.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_i64.c&lang=en#line-44) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=en#line-88)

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

**Call shape [`f64_to_i64_r_minMag`](../number.lm2#L14625):**

```lm2
number\float\softfloat\f64_to_i64_r_minMag(input_arg1 input_arg2)
```

**C implementation:** [f64_to_i64_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_i64_r_minMag.c&lang=en#line-44)

Source: [softfloat.h:217](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-217) · [LMX adapter: number.lm2:14618](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14618) · [f64_to_i64_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_i64_r_minMag.c&lang=en#line-44) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=en#line-88)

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

**Call shape [`f64_to_ui32`](../number.lm2#L14722):**

```lm2
number\float\softfloat\f64_to_ui32(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [f64_to_ui32.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_ui32.c&lang=en#line-44)

Source: [softfloat.h:210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-210) · [LMX adapter: number.lm2:14713](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14713) · [f64_to_ui32.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_ui32.c&lang=en#line-44) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=en#line-88)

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

**Call shape [`f64_to_ui32_r_minMag`](../number.lm2#L14636):**

```lm2
number\float\softfloat\f64_to_ui32_r_minMag(input_arg1 input_arg2)
```

**C implementation:** [f64_to_ui32_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_ui32_r_minMag.c&lang=en#line-44)

Source: [softfloat.h:214](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-214) · [LMX adapter: number.lm2:14629](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14629) · [f64_to_ui32_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_ui32_r_minMag.c&lang=en#line-44) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=en#line-88)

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

**Call shape [`f64_to_ui64`](../number.lm2#L14735):**

```lm2
number\float\softfloat\f64_to_ui64(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [f64_to_ui64.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_ui64.c&lang=en#line-44)

Source: [softfloat.h:211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-211) · [LMX adapter: number.lm2:14726](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14726) · [f64_to_ui64.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_ui64.c&lang=en#line-44) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=en#line-88)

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

**Call shape [`f64_to_ui64_r_minMag`](../number.lm2#L14647):**

```lm2
number\float\softfloat\f64_to_ui64_r_minMag(input_arg1 input_arg2)
```

**C implementation:** [f64_to_ui64_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_ui64_r_minMag.c&lang=en#line-44)

Source: [softfloat.h:215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-215) · [LMX adapter: number.lm2:14640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14640) · [f64_to_ui64_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_ui64_r_minMag.c&lang=en#line-44) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=en#line-88)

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

**Call shape [`i32_to_extF80`](../number.lm2#L14032):**

```lm2
number\float\softfloat\i32_to_extF80(input_arg1)
```

**C implementation:** [i32_to_extF80.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_extF80.c&lang=en#line-43)

Source: [softfloat.h:122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-122) · [LMX adapter: number.lm2:14027](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14027) · [i32_to_extF80.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_extF80.c&lang=en#line-43)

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

**Call shape [`i32_to_extF80M`](../number.lm2#L14746):**

```lm2
number\float\softfloat\i32_to_extF80M(input_arg1 input_arg2)
```

**C implementation — source variants:** [i32_to_extF80M.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_extF80M.c&lang=en#line-44) · [i32_to_extF80M.c:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_extF80M.c&lang=en#line-53)

Source: [softfloat.h:125](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-125) · [LMX adapter: number.lm2:14740](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14740) · [i32_to_extF80M.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_extF80M.c&lang=en#line-44)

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

**Call shape [`i32_to_f128`](../number.lm2#L14041):**

```lm2
number\float\softfloat\i32_to_f128(input_arg1)
```

**C implementation:** [i32_to_f128.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_f128.c&lang=en#line-42)

Source: [softfloat.h:123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-123) · [LMX adapter: number.lm2:14036](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14036) · [i32_to_f128.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_f128.c&lang=en#line-42)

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

**Call shape [`i32_to_f128M`](../number.lm2#L14757):**

```lm2
number\float\softfloat\i32_to_f128M(input_arg1 input_arg2)
```

**C implementation — source variants:** [i32_to_f128M.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_f128M.c&lang=en#line-44) · [i32_to_f128M.c:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_f128M.c&lang=en#line-53)

Source: [softfloat.h:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-126) · [LMX adapter: number.lm2:14751](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14751) · [i32_to_f128M.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_f128M.c&lang=en#line-44)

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

**Call shape [`i32_to_f16`](../number.lm2#L14050):**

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

Source: [softfloat.h:118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-118) · [LMX adapter: number.lm2:14045](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14045) · [i32_to_f16.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_f16.c&lang=en#line-43)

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

**Call shape [`i32_to_f32`](../number.lm2#L14059):**

```lm2
number\float\softfloat\i32_to_f32(input_arg1)
```

**C implementation:** [i32_to_f32.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_f32.c&lang=en#line-43)

Source: [softfloat.h:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-119) · [LMX adapter: number.lm2:14054](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14054) · [i32_to_f32.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_f32.c&lang=en#line-43)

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

**Call shape [`i32_to_f64`](../number.lm2#L14068):**

```lm2
number\float\softfloat\i32_to_f64(input_arg1)
```

**C implementation:** [i32_to_f64.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_f64.c&lang=en#line-43)

Source: [softfloat.h:120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-120) · [LMX adapter: number.lm2:14063](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14063) · [i32_to_f64.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_f64.c&lang=en#line-43)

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

**Call shape [`i64_to_extF80`](../number.lm2#L14078):**

```lm2
number\float\softfloat\i64_to_extF80(input_arg1)
```

**C implementation:** [i64_to_extF80.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_extF80.c&lang=en#line-43)

Source: [softfloat.h:131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-131) · [LMX adapter: number.lm2:14073](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14073) · [i64_to_extF80.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_extF80.c&lang=en#line-43)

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

**Call shape [`i64_to_extF80M`](../number.lm2#L14768):**

```lm2
number\float\softfloat\i64_to_extF80M(input_arg1 input_arg2)
```

**C implementation — source variants:** [i64_to_extF80M.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_extF80M.c&lang=en#line-44) · [i64_to_extF80M.c:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_extF80M.c&lang=en#line-53)

Source: [softfloat.h:134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-134) · [LMX adapter: number.lm2:14762](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14762) · [i64_to_extF80M.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_extF80M.c&lang=en#line-44)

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

**Call shape [`i64_to_f128`](../number.lm2#L14087):**

```lm2
number\float\softfloat\i64_to_f128(input_arg1)
```

**C implementation:** [i64_to_f128.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_f128.c&lang=en#line-42)

Source: [softfloat.h:132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-132) · [LMX adapter: number.lm2:14082](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14082) · [i64_to_f128.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_f128.c&lang=en#line-42)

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

**Call shape [`i64_to_f128M`](../number.lm2#L14779):**

```lm2
number\float\softfloat\i64_to_f128M(input_arg1 input_arg2)
```

**C implementation — source variants:** [i64_to_f128M.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_f128M.c&lang=en#line-44) · [i64_to_f128M.c:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_f128M.c&lang=en#line-53)

Source: [softfloat.h:135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-135) · [LMX adapter: number.lm2:14773](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14773) · [i64_to_f128M.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_f128M.c&lang=en#line-44)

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

**Call shape [`i64_to_f16`](../number.lm2#L14096):**

```lm2
number\float\softfloat\i64_to_f16(input_arg1)
```

**C implementation:** [i64_to_f16.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_f16.c&lang=en#line-43)

Source: [softfloat.h:127](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-127) · [LMX adapter: number.lm2:14091](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14091) · [i64_to_f16.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_f16.c&lang=en#line-43)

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

**Call shape [`i64_to_f32`](../number.lm2#L14105):**

```lm2
number\float\softfloat\i64_to_f32(input_arg1)
```

**C implementation:** [i64_to_f32.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_f32.c&lang=en#line-43)

Source: [softfloat.h:128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-128) · [LMX adapter: number.lm2:14100](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14100) · [i64_to_f32.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_f32.c&lang=en#line-43)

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

**Call shape [`i64_to_f64`](../number.lm2#L14114):**

```lm2
number\float\softfloat\i64_to_f64(input_arg1)
```

**C implementation:** [i64_to_f64.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_f64.c&lang=en#line-43)

Source: [softfloat.h:129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-129) · [LMX adapter: number.lm2:14109](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-14109) · [i64_to_f64.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_f64.c&lang=en#line-43)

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

**Call shape [`softfloat_raiseFlags`](../number.lm2#L15444):**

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

Source: [softfloat_raiseFlags.c:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2F8086-SSE%2Fsoftfloat_raiseFlags.c&lang=en#line-40) · [softfloat.h:95](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-95) · [LMX adapter: number.lm2:15437](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15437) · [softfloat_raiseFlags.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2F8086-SSE%2Fsoftfloat_raiseFlags.c&lang=en#line-46)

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

**Call shape [`ui32_to_extF80`](../number.lm2#L15350):**

```lm2
number\float\softfloat\ui32_to_extF80(input_arg1)
```

**C implementation:** [ui32_to_extF80.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_extF80.c&lang=en#line-42)

Source: [softfloat.h:104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-104) · [LMX adapter: number.lm2:15345](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15345) · [ui32_to_extF80.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_extF80.c&lang=en#line-42)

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

**Call shape [`ui32_to_extF80M`](../number.lm2#L15153):**

```lm2
number\float\softfloat\ui32_to_extF80M(input_arg1 input_arg2)
```

**C implementation — source variants:** [ui32_to_extF80M.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_extF80M.c&lang=en#line-44) · [ui32_to_extF80M.c:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_extF80M.c&lang=en#line-53)

Source: [softfloat.h:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-107) · [LMX adapter: number.lm2:15147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15147) · [ui32_to_extF80M.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_extF80M.c&lang=en#line-44)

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

**Call shape [`ui32_to_f128`](../number.lm2#L15359):**

```lm2
number\float\softfloat\ui32_to_f128(input_arg1)
```

**C implementation:** [ui32_to_f128.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_f128.c&lang=en#line-42)

Source: [softfloat.h:105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-105) · [LMX adapter: number.lm2:15354](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15354) · [ui32_to_f128.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_f128.c&lang=en#line-42)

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

**Call shape [`ui32_to_f128M`](../number.lm2#L15164):**

```lm2
number\float\softfloat\ui32_to_f128M(input_arg1 input_arg2)
```

**C implementation — source variants:** [ui32_to_f128M.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_f128M.c&lang=en#line-44) · [ui32_to_f128M.c:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_f128M.c&lang=en#line-53)

Source: [softfloat.h:108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-108) · [LMX adapter: number.lm2:15158](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15158) · [ui32_to_f128M.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_f128M.c&lang=en#line-44)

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

**Call shape [`ui32_to_f16`](../number.lm2#L15368):**

```lm2
number\float\softfloat\ui32_to_f16(input_arg1)
```

**C implementation:** [ui32_to_f16.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_f16.c&lang=en#line-42)

Source: [softfloat.h:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-100) · [LMX adapter: number.lm2:15363](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15363) · [ui32_to_f16.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_f16.c&lang=en#line-42)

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

**Call shape [`ui32_to_f32`](../number.lm2#L15377):**

```lm2
number\float\softfloat\ui32_to_f32(input_arg1)
```

**C implementation:** [ui32_to_f32.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_f32.c&lang=en#line-42)

Source: [softfloat.h:101](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-101) · [LMX adapter: number.lm2:15372](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15372) · [ui32_to_f32.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_f32.c&lang=en#line-42)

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

**Call shape [`ui32_to_f64`](../number.lm2#L15386):**

```lm2
number\float\softfloat\ui32_to_f64(input_arg1)
```

**C implementation:** [ui32_to_f64.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_f64.c&lang=en#line-42)

Source: [softfloat.h:102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-102) · [LMX adapter: number.lm2:15381](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15381) · [ui32_to_f64.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_f64.c&lang=en#line-42)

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

**Call shape [`ui64_to_extF80`](../number.lm2#L15396):**

```lm2
number\float\softfloat\ui64_to_extF80(input_arg1)
```

**C implementation:** [ui64_to_extF80.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_extF80.c&lang=en#line-42)

Source: [softfloat.h:113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-113) · [LMX adapter: number.lm2:15391](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15391) · [ui64_to_extF80.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_extF80.c&lang=en#line-42)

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

**Call shape [`ui64_to_extF80M`](../number.lm2#L15175):**

```lm2
number\float\softfloat\ui64_to_extF80M(input_arg1 input_arg2)
```

**C implementation — source variants:** [ui64_to_extF80M.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_extF80M.c&lang=en#line-44) · [ui64_to_extF80M.c:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_extF80M.c&lang=en#line-53)

Source: [softfloat.h:116](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-116) · [LMX adapter: number.lm2:15169](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15169) · [ui64_to_extF80M.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_extF80M.c&lang=en#line-44)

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

**Call shape [`ui64_to_f128`](../number.lm2#L15405):**

```lm2
number\float\softfloat\ui64_to_f128(input_arg1)
```

**C implementation:** [ui64_to_f128.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_f128.c&lang=en#line-42)

Source: [softfloat.h:114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-114) · [LMX adapter: number.lm2:15400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15400) · [ui64_to_f128.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_f128.c&lang=en#line-42)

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

**Call shape [`ui64_to_f128M`](../number.lm2#L15186):**

```lm2
number\float\softfloat\ui64_to_f128M(input_arg1 input_arg2)
```

**C implementation — source variants:** [ui64_to_f128M.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_f128M.c&lang=en#line-44) · [ui64_to_f128M.c:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_f128M.c&lang=en#line-53)

Source: [softfloat.h:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-117) · [LMX adapter: number.lm2:15180](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15180) · [ui64_to_f128M.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_f128M.c&lang=en#line-44)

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

**Call shape [`ui64_to_f16`](../number.lm2#L15414):**

```lm2
number\float\softfloat\ui64_to_f16(input_arg1)
```

**C implementation:** [ui64_to_f16.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_f16.c&lang=en#line-42)

Source: [softfloat.h:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-109) · [LMX adapter: number.lm2:15409](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15409) · [ui64_to_f16.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_f16.c&lang=en#line-42)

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

**Call shape [`ui64_to_f32`](../number.lm2#L15423):**

```lm2
number\float\softfloat\ui64_to_f32(input_arg1)
```

**C implementation:** [ui64_to_f32.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_f32.c&lang=en#line-42)

Source: [softfloat.h:110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-110) · [LMX adapter: number.lm2:15418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15418) · [ui64_to_f32.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_f32.c&lang=en#line-42)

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

**Call shape [`ui64_to_f64`](../number.lm2#L15432):**

```lm2
number\float\softfloat\ui64_to_f64(input_arg1)
```

**C implementation:** [ui64_to_f64.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_f64.c&lang=en#line-42)

Source: [softfloat.h:111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=en#line-111) · [LMX adapter: number.lm2:15427](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15427) · [ui64_to_f64.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_f64.c&lang=en#line-42)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) · [Author's source: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)
