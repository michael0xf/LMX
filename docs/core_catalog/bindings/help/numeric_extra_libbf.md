# numeric_extra:libbf — method reference

Pinned source version: `2025-06-03`. License: MIT.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a reviewed interpretation from the argument name, type and function context; supporting sources appear with the function.

<a id="method-capi_d2d973366e726240"></a>
## `bf_acos`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@bf_t` | Arbitrary-precision binary floating-point value. † |
| `a` | `@const_bf_t` | Arbitrary-precision binary floating-point value. † |
| `prec` | `limb_t` | Requested arithmetic precision for the operation. † |
| `flags` | `bf_flags_t` | Rounding mode and exponent-range/representation controls encoded in bf_flags_t. † |

**LMX result type:** `int`.

```c
int bf_acos ( bf_t * r , const bf_t * a , limb_t prec , bf_flags_t flags )
```

**Native result:** `int`.

**Call shape [`bf_acos`](../number.lm2#L16439):**

```lm2
number\real\libbf\acos(input_r input_a input_prec input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [libbf.c:5298](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-5298)

Source: [libbf.h:414](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L414)

**Further reading:** [DevDocs: acos (related C operation)](https://devdocs.io/c/numeric/math/acos) · [Wikipedia: Inverse trigonometric functions](https://en.wikipedia.org/wiki/Inverse_trigonometric_functions) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_40fbf3b4bdad0bea"></a>
## `bf_add`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@bf_t` | Arbitrary-precision binary floating-point value. † |
| `a` | `@const_bf_t` | Arbitrary-precision binary floating-point value. † |
| `b` | `@const_bf_t` | Arbitrary-precision binary floating-point value. † |
| `prec` | `limb_t` | Requested arithmetic precision for the operation. † |
| `flags` | `bf_flags_t` | Rounding mode and exponent-range/representation controls encoded in bf_flags_t. † |

**LMX result type:** `int`.

```c
int bf_add ( bf_t * r , const bf_t * a , const bf_t * b , limb_t prec , bf_flags_t flags )
```

**Native result:** `int`.

**Call shape [`bf_add`](../number.lm2#L16573):**

```lm2
number\real\libbf\add(input_r input_a input_b input_prec input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [libbf.c:2225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-2225)

Source: [libbf.h:282](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L282)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_11151dd089183532"></a>
## `bf_add_si`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@bf_t` | Arbitrary-precision binary floating-point value. † |
| `a` | `@const_bf_t` | Arbitrary-precision binary floating-point value. † |
| `b1` | `int64_t` | Native integer addend or multiplier of the arbitrary-precision operand. † |
| `prec` | `limb_t` | Requested arithmetic precision for the operation. † |
| `flags` | `bf_flags_t` | Rounding mode and exponent-range/representation controls encoded in bf_flags_t. † |

**LMX result type:** `int`.

```c
int bf_add_si ( bf_t * r , const bf_t * a , int64_t b1 , limb_t prec , bf_flags_t flags )
```

**Native result:** `int`.

**Call shape [`bf_add_si`](../number.lm2#L16414):**

```lm2
number\real\libbf\add_si(input_r input_a input_b1 input_prec input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [libbf.c:2267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-2267)

Source: [libbf.h:284](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L284)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_4f5d4530d6164277"></a>
## `bf_asin`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@bf_t` | Arbitrary-precision binary floating-point value. † |
| `a` | `@const_bf_t` | Arbitrary-precision binary floating-point value. † |
| `prec` | `limb_t` | Requested arithmetic precision for the operation. † |
| `flags` | `bf_flags_t` | Rounding mode and exponent-range/representation controls encoded in bf_flags_t. † |

**LMX result type:** `int`.

```c
int bf_asin ( bf_t * r , const bf_t * a , limb_t prec , bf_flags_t flags )
```

**Native result:** `int`.

**Call shape [`bf_asin`](../number.lm2#L16447):**

```lm2
number\real\libbf\asin(input_r input_a input_prec input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [libbf.c:5257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-5257)

Source: [libbf.h:413](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L413)

**Further reading:** [DevDocs: asin (related C operation)](https://devdocs.io/c/numeric/math/asin) · [Wikipedia: Inverse trigonometric functions](https://en.wikipedia.org/wiki/Inverse_trigonometric_functions) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_222a546fd2c86a66"></a>
## `bf_atan`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@bf_t` | Arbitrary-precision binary floating-point value. † |
| `a` | `@const_bf_t` | Arbitrary-precision binary floating-point value. † |
| `prec` | `limb_t` | Requested arithmetic precision for the operation. † |
| `flags` | `bf_flags_t` | Rounding mode and exponent-range/representation controls encoded in bf_flags_t. † |

**LMX result type:** `int`.

```c
int bf_atan ( bf_t * r , const bf_t * a , limb_t prec , bf_flags_t flags )
```

**Native result:** `int`.

**Call shape [`bf_atan`](../number.lm2#L16455):**

```lm2
number\real\libbf\atan(input_r input_a input_prec input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [libbf.c:5136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-5136)

Source: [libbf.h:410](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L410)

**Further reading:** [DevDocs: atan (related C operation)](https://devdocs.io/c/numeric/math/atan) · [Wikipedia: Inverse trigonometric functions](https://en.wikipedia.org/wiki/Inverse_trigonometric_functions) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_c922f0bed533db98"></a>
## `bf_atan2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@bf_t` | Arbitrary-precision binary floating-point value. † |
| `y` | `@const_bf_t` | Arbitrary-precision binary floating-point value. † |
| `x` | `@const_bf_t` | Arbitrary-precision binary floating-point value. † |
| `prec` | `limb_t` | Requested arithmetic precision for the operation. † |
| `flags` | `bf_flags_t` | Rounding mode and exponent-range/representation controls encoded in bf_flags_t. † |

**LMX result type:** `int`.

```c
int bf_atan2 ( bf_t * r , const bf_t * y , const bf_t * x , limb_t prec , bf_flags_t flags )
```

**Native result:** `int`.

**Call shape [`bf_atan2`](../number.lm2#L16635):**

```lm2
number\real\libbf\atan2(input_r input_y input_x input_prec input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [libbf.c:5220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-5220)

Source: [libbf.h:411](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L411)

**Further reading:** [DevDocs: atan2 (related C operation)](https://devdocs.io/c/numeric/math/atan2) · [Wikipedia: Inverse trigonometric functions](https://en.wikipedia.org/wiki/Inverse_trigonometric_functions) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_9f888009c89e55f5"></a>
## `bf_atof`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@bf_t` | Arbitrary-precision binary floating-point value. † |
| `str` | `const_char_ptr` | Character data processed by this text operation. † |
| `pnext` | `const_char_ptr_ptr` | Destination for the first character not consumed while parsing the number. † |
| `radix` | `int` | Numeral-system base used for numeric conversion. † |
| `prec` | `limb_t` | Requested arithmetic precision for the operation. † |
| `flags` | `bf_flags_t` | Parsing options together with rounding and exponent-range controls; BF_ATOF options govern prefixes and special values. † |

**LMX result type:** `int`.

```c
int bf_atof ( bf_t * a , const char * str , const char * * pnext , int radix , limb_t prec , bf_flags_t flags )
```

return the exponent separately

**Native result:** `int`.

**Call shape [`bf_atof`](../number.lm2#L16217):**

```lm2
number\real\libbf\atof(input_a input_str input_pnext input_radix input_prec input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [libbf.c:3164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-3164)

Source: [libbf.h:315](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L315) · [libbf.h:318](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L318)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_9b76c8a8c91e5e13"></a>
## `bf_atof2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@bf_t` | Arbitrary-precision binary floating-point value. † |
| `pexponent` | `@slimb_t` | Destination for the radix exponent returned separately from the significand. † |
| `str` | `const_char_ptr` | Character data processed by this text operation. † |
| `pnext` | `const_char_ptr_ptr` | Destination for the first character not consumed while parsing the number. † |
| `radix` | `int` | Numeral-system base used for numeric conversion. † |
| `prec` | `limb_t` | Requested arithmetic precision for the operation. † |
| `flags` | `bf_flags_t` | Parsing options together with rounding and exponent-range controls; BF_ATOF options govern prefixes and special values. † |

**LMX result type:** `int`.

```c
int bf_atof2 ( bf_t * r , slimb_t * pexponent , const char * str , const char * * pnext , int radix , limb_t prec , bf_flags_t flags )
```

this version accepts prec = BF_PREC_INF and returns the radix exponent

Return (status, n, exp). 'status' is the floating point status. 'n'
is the parsed number.

If (flags & BF_ATOF_EXPONENT) and if the radix is not a power of
two, the parsed number is equal to r *
(*pexponent)^radix. Otherwise *pexponent = 0.

**Native result:** `int`.

**Call shape [`bf_atof2`](../number.lm2#L16713):**

```lm2
number\real\libbf\atof2(input_r input_pexponent input_str input_pnext input_radix input_prec input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [libbf.c:3156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-3156)

Source: [libbf.c:3148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L3148) · [libbf.h:320](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L320) · [libbf.h:322](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L322)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_1f94194f44ff425d"></a>
## `bf_can_round`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_bf_t` | Arbitrary-precision binary floating-point value. † |
| `prec` | `slimb_t` | Requested arithmetic precision for the operation. † |
| `rnd_mode` | `bf_rnd_t` | Rounding mode for the numeric result. † |
| `k` | `slimb_t` | Accuracy exponent bounding the unknown exact value by \|exact − a\| ≤ 2^(EXP(a) − k). † |

**LMX result type:** `int`.

```c
int bf_can_round ( const bf_t * a , slimb_t prec , bf_rnd_t rnd_mode , slimb_t k )
```

XXX: check the case where the exponent would be incremented by the rounding

**Native result:** `int`.

**Call shape [`bf_can_round`](../number.lm2#L17098):**

```lm2
number\real\libbf\can_round(input_a input_prec input_rnd_mode input_k)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [libbf.c:649](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-649)

Source: [libbf.c:647](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L647) · [libbf.h:387](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L387)

**Further reading:** [DevDocs: round (related C operation)](https://devdocs.io/c/numeric/math/round) · [Wikipedia: Rounding](https://en.wikipedia.org/wiki/Rounding) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_47bbd9dc90a56774"></a>
## `bf_clear_cache`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `@bf_context_t` | LibBF arithmetic context providing allocation and shared arithmetic state. † |

```c
void bf_clear_cache ( bf_context_t * s )
```

free memory allocated for the bf cache data

**Native result:** `void`.

**Call shape [`bf_clear_cache`](../number.lm2#L17344):**

```lm2
number\real\libbf\clear_cache(input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [libbf.c:4203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-4203)

Source: [libbf.h:197](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L197) · [libbf.h:198](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L198)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_da0b7b16007e4fd2"></a>
## `bf_cmp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_bf_t` | Arbitrary-precision binary floating-point value. † |
| `b` | `@const_bf_t` | Arbitrary-precision binary floating-point value. † |

**LMX result type:** `int`.

```c
int bf_cmp ( const bf_t * a , const bf_t * b )
```

Standard floating point comparison: return 2 if one of the operands is NaN (unordered) or -1, 0, 1 depending on the ordering assuming -0 == +0

**Native result:** `int`.

**Call shape [`bf_cmp`](../number.lm2#L17451):**

```lm2
number\real\libbf\cmp(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [libbf.c:806](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-806)

Source: [libbf.c:803](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L803) · [libbf.h:266](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L266)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_72d483ccc0f6925a"></a>
## `bf_cmp_eq`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_bf_t` | Arbitrary-precision binary floating-point value. † |
| `b` | `@const_bf_t` | Arbitrary-precision binary floating-point value. † |

**LMX result type:** `int`.

```c
static inline int bf_cmp_eq ( const bf_t * a , const bf_t * b )
```

**Native result:** `int`.

**Call shape [`bf_cmp_eq`](../number.lm2#L17457):**

```lm2
number\real\libbf\cmp_eq(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [libbf.h:267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-267)

Source: [libbf.h:267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L267)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_6e56743d98b2dc2f"></a>
## `bf_cmp_full`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_bf_t` | Arbitrary-precision binary floating-point value. † |
| `b` | `@const_bf_t` | Arbitrary-precision binary floating-point value. † |

**LMX result type:** `int`.

```c
int bf_cmp_full ( const bf_t * a , const bf_t * b )
```

Full order: -0 < 0, NaN == NaN and NaN is larger than all other numbers

**Native result:** `int`.

**Call shape [`bf_cmp_full`](../number.lm2#L17464):**

```lm2
number\real\libbf\cmp_full(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [libbf.c:782](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-782)

Source: [libbf.c:781](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L781) · [libbf.h:265](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L265)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_e0ed8d93d89cac66"></a>
## `bf_cmp_le`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_bf_t` | Arbitrary-precision binary floating-point value. † |
| `b` | `@const_bf_t` | Arbitrary-precision binary floating-point value. † |

**LMX result type:** `int`.

```c
static inline int bf_cmp_le ( const bf_t * a , const bf_t * b )
```

**Native result:** `int`.

**Call shape [`bf_cmp_le`](../number.lm2#L17470):**

```lm2
number\real\libbf\cmp_le(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [libbf.h:272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-272)

Source: [libbf.h:272](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L272)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_18388a5dd92e3c90"></a>
## `bf_cmp_lt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_bf_t` | Arbitrary-precision binary floating-point value. † |
| `b` | `@const_bf_t` | Arbitrary-precision binary floating-point value. † |

**LMX result type:** `int`.

```c
static inline int bf_cmp_lt ( const bf_t * a , const bf_t * b )
```

**Native result:** `int`.

**Call shape [`bf_cmp_lt`](../number.lm2#L17476):**

```lm2
number\real\libbf\cmp_lt(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [libbf.h:277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-277)

Source: [libbf.h:277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L277)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_d932f4d8cc7c673e"></a>
## `bf_cmpu`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_bf_t` | Arbitrary-precision binary floating-point value. † |
| `b` | `@const_bf_t` | Arbitrary-precision binary floating-point value. † |

**LMX result type:** `int`.

```c
int bf_cmpu ( const bf_t * a , const bf_t * b )
```

compare the absolute value of 'a' and 'b'. Return < 0 if a < b, 0 if a = b and > 0 otherwise.

**Native result:** `int`.

**Call shape [`bf_cmpu`](../number.lm2#L17483):**

```lm2
number\real\libbf\cmpu(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [libbf.c:756](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-756)

Source: [libbf.c:754](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L754) · [libbf.h:264](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L264)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_276b1f570ec2f057"></a>
## `bf_const_log2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `T` | `@bf_t` | Arbitrary-precision binary floating-point value. † |
| `prec` | `limb_t` | Requested arithmetic precision for the operation. † |
| `flags` | `bf_flags_t` | Rounding mode and exponent-range/representation controls encoded in bf_flags_t. † |

**LMX result type:** `int`.

```c
int bf_const_log2 ( bf_t * T , limb_t prec , bf_flags_t flags )
```

transcendental functions

**Native result:** `int`.

**Call shape [`bf_const_log2`](../number.lm2#L16299):**

```lm2
number\real\libbf\const_log2(input_T input_prec input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [libbf.c:4184](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-4184)

Source: [libbf.h:400](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L400) · [libbf.h:401](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L401)

**Further reading:** [DevDocs: log2 (related C operation)](https://devdocs.io/c/numeric/math/log2) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_2b78612ef40998b3"></a>
## `bf_const_pi`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `T` | `@bf_t` | Arbitrary-precision binary floating-point value. † |
| `prec` | `limb_t` | Requested arithmetic precision for the operation. † |
| `flags` | `bf_flags_t` | Rounding mode and exponent-range/representation controls encoded in bf_flags_t. † |

**LMX result type:** `int`.

```c
int bf_const_pi ( bf_t * T , limb_t prec , bf_flags_t flags )
```

**Native result:** `int`.

**Call shape [`bf_const_pi`](../number.lm2#L16306):**

```lm2
number\real\libbf\const_pi(input_T input_prec input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [libbf.c:4198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-4198)

Source: [libbf.h:402](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L402)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_4ed51b1f7bfdc6a8"></a>
## `bf_context_end`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `@bf_context_t` | LibBF arithmetic context providing allocation and shared arithmetic state. † |

```c
void bf_context_end ( bf_context_t * s )
```

**Native result:** `void`.

**Call shape [`bf_context_end`](../number.lm2#L17349):**

```lm2
number\real\libbf\context_end(input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [libbf.c:197](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-197)

Source: [libbf.h:196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L196)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_6ff60e60e0353b1c"></a>
## `bf_context_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `@bf_context_t` | LibBF arithmetic context providing allocation and shared arithmetic state. † |
| `realloc_func` | `@bf_realloc_func_t` | Allocation/reallocation callback used for all memory owned by this arithmetic context. † |
| `realloc_opaque` | `@` | Opaque application state supplied to the allocation callback. † |

```c
void bf_context_init ( bf_context_t * s , bf_realloc_func_t * realloc_func , void * realloc_opaque )
```

**Native result:** `void`.

**Call shape [`bf_context_init`](../number.lm2#L16104):**

```lm2
number\real\libbf\context_init(input_s input_realloc_func input_realloc_opaque)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [libbf.c:189](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-189)

Source: [libbf.h:194](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L194)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_2c50a2d45866896e"></a>
## `bf_cos`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@bf_t` | Arbitrary-precision binary floating-point value. † |
| `a` | `@const_bf_t` | Arbitrary-precision binary floating-point value. † |
| `prec` | `limb_t` | Requested arithmetic precision for the operation. † |
| `flags` | `bf_flags_t` | Rounding mode and exponent-range/representation controls encoded in bf_flags_t. † |

**LMX result type:** `int`.

```c
int bf_cos ( bf_t * r , const bf_t * a , limb_t prec , bf_flags_t flags )
```

**Native result:** `int`.

**Call shape [`bf_cos`](../number.lm2#L16463):**

```lm2
number\real\libbf\cos(input_r input_a input_prec input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [libbf.c:4940](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-4940)

Source: [libbf.h:407](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L407)

**Further reading:** [DevDocs: cos (related C operation)](https://devdocs.io/c/numeric/math/cos) · [Wikipedia: Trigonometric functions](https://en.wikipedia.org/wiki/Trigonometric_functions) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_487d280ed8a51e14"></a>
## `bf_delete`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@bf_t` | Arbitrary-precision binary floating-point value. † |

```c
static inline void bf_delete ( bf_t * r )
```

**Native result:** `void`.

**Call shape [`bf_delete`](../number.lm2#L17358):**

```lm2
number\real\libbf\delete(input_r)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [libbf.h:220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-220)

Source: [libbf.h:220](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L220)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_b8f10be2d77b158a"></a>
## `bf_div`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@bf_t` | Arbitrary-precision binary floating-point value. † |
| `a` | `@const_bf_t` | Arbitrary-precision binary floating-point value. † |
| `b` | `@const_bf_t` | Arbitrary-precision binary floating-point value. † |
| `prec` | `limb_t` | Requested arithmetic precision for the operation. † |
| `flags` | `bf_flags_t` | Rounding mode and exponent-range/representation controls encoded in bf_flags_t. † |

**LMX result type:** `int`.

```c
int bf_div ( bf_t * r , const bf_t * a , const bf_t * b , limb_t prec , bf_flags_t flags )
```

**Native result:** `int`.

**Call shape [`bf_div`](../number.lm2#L16582):**

```lm2
number\real\libbf\div(input_r input_a input_b input_prec input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [libbf.c:2237](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-2237)

Source: [libbf.h:290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L290)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_1035c68376448cbb"></a>
## `bf_divrem`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `q` | `@bf_t` | Arbitrary-precision binary floating-point value. † |
| `r` | `@bf_t` | Arbitrary-precision binary floating-point value. † |
| `a` | `@const_bf_t` | Arbitrary-precision binary floating-point value. † |
| `b` | `@const_bf_t` | Arbitrary-precision binary floating-point value. † |
| `prec` | `limb_t` | Requested arithmetic precision for the operation. † |
| `flags` | `bf_flags_t` | Rounding mode and exponent-range/representation controls encoded in bf_flags_t. † |
| `rnd_mode` | `int` | Rounding mode for the numeric result. † |

**LMX result type:** `int`.

```c
int bf_divrem ( bf_t * q , bf_t * r , const bf_t * a , const bf_t * b , limb_t prec , bf_flags_t flags , int rnd_mode )
```

division and remainder.

rnd_mode is the rounding mode for the quotient. The additional
rounding mode BF_RND_EUCLIDIAN is supported.

'q' is an integer. 'r' is rounded with prec and flags (prec can be
BF_PREC_INF).

**Native result:** `int`.

**Call shape [`bf_divrem`](../number.lm2#L16373):**

```lm2
number\real\libbf\divrem(input_q input_r input_a input_b input_prec input_flags input_rnd_mode)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [libbf.c:1751](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-1751)

Source: [libbf.c:1743](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L1743) · [libbf.h:292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L292)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_9bf952830b155e9c"></a>
## `bf_exp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@bf_t` | Arbitrary-precision binary floating-point value. † |
| `a` | `@const_bf_t` | Arbitrary-precision binary floating-point value. † |
| `prec` | `limb_t` | Requested arithmetic precision for the operation. † |
| `flags` | `bf_flags_t` | Rounding mode and exponent-range/representation controls encoded in bf_flags_t. † |

**LMX result type:** `int`.

```c
int bf_exp ( bf_t * r , const bf_t * a , limb_t prec , bf_flags_t flags )
```

**Native result:** `int`.

**Call shape [`bf_exp`](../number.lm2#L16471):**

```lm2
number\real\libbf\exp(input_r input_a input_prec input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [libbf.c:4397](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-4397)

Source: [libbf.h:403](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L403)

**Further reading:** [DevDocs: exp (related C operation)](https://devdocs.io/c/numeric/math/exp) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_a915f313b72729a0"></a>
## `bf_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `@bf_context_t` | LibBF arithmetic context providing allocation and shared arithmetic state. † |
| `ptr` | `@` | Existing context allocation to resize or release. † |

```c
static inline void bf_free ( bf_context_t * s , void * ptr )
```

**Native result:** `void`.

**Call shape [`bf_free`](../number.lm2#L16077):**

```lm2
number\real\libbf\free(input_s input_ptr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [libbf.h:211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-211)

Source: [libbf.h:211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L211)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_0572138ef2b679cb"></a>
## `bf_ftoa`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `plen` | `@size_t` | Destination for the length of the generated numeric text. † |
| `a` | `@const_bf_t` | Arbitrary-precision binary floating-point value. † |
| `radix` | `int` | Numeral-system base used for numeric conversion. † |
| `prec` | `limb_t` | Requested arithmetic precision for the operation. † |
| `flags` | `bf_flags_t` | Formatting mode and options, including rounding, fixed/fractional/free format and exponential/prefix controls. † |

**LMX result type:** `@char`.

```c
char * bf_ftoa ( size_t * plen , const bf_t * a , int radix , limb_t prec , bf_flags_t flags )
```

return "Infinity" instead of "Inf" and add a "+" for positive exponents

**Native result:** `char *`.

**Call shape [`bf_ftoa`](../number.lm2#L17207):**

```lm2
number\real\libbf\ftoa(input_plen input_a input_radix input_prec input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [libbf.c:3991](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-3991)

Source: [libbf.h:368](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L368) · [libbf.h:372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L372)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_c6f7119684b5d039"></a>
## `bf_get_exp_bits`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `flags` | `bf_flags_t` | Rounding mode and exponent-range/representation controls encoded in bf_flags_t. † |

**LMX result type:** `int`.

```c
static inline int bf_get_exp_bits ( bf_flags_t flags )
```

**Native result:** `int`.

**Call shape [`bf_get_exp_bits`](../number.lm2#L15749):**

```lm2
number\real\libbf\get_exp_bits(input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [libbf.h:152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-152)

Source: [libbf.h:152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L152)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_db382467ffe60684"></a>
## `bf_get_exp_min`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_bf_t` | Arbitrary-precision binary floating-point value. † |

**LMX result type:** `slimb_t`.

```c
slimb_t bf_get_exp_min ( const bf_t * a )
```

Return e such as a=m*2^e with m odd integer. return 0 if a is zero, Infinite or Nan.

**Native result:** `slimb_t`.

**Call shape [`bf_get_exp_min`](../number.lm2#L17438):**

```lm2
number\real\libbf\get_exp_min(input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [libbf.c:1639](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-1639)

Source: [libbf.c:1637](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L1637) · [libbf.h:303](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L303)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_191ddf7f12270312"></a>
## `bf_get_fft_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdpl` | `@int` | Receives the selected number of operand bits packed into each transform digit. † |
| `pnb_mods` | `@int` | Receives the selected number of NTT moduli used for exact convolution. † |
| `len` | `limb_t` | Total limb length used to choose the multiplication transform size. † |

**LMX result type:** `int`.

```c
int bf_get_fft_size ( int * pdpl , int * pnb_mods , limb_t len )
```

**Native result:** `int`.

**Call shape [`bf_get_fft_size`](../number.lm2#L17156):**

```lm2
number\real\libbf\get_fft_size(input_pdpl input_pnb_mods input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [libbf.c:8362](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-8362) · [libbf.c:8515](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-8515)

Source: [libbf.h:385](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L385)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_89460ca5a3853585"></a>
## `bf_get_float64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_bf_t` | Arbitrary-precision binary floating-point value. † |
| `pres` | `@double` | Destination for the converted native numeric value. † |
| `rnd_mode` | `bf_rnd_t` | Rounding mode for the numeric result. † |

**LMX result type:** `int`.

```c
int bf_get_float64 ( const bf_t * a , double * pres , bf_rnd_t rnd_mode )
```

**Native result:** `int`.

**Call shape [`bf_get_float64`](../number.lm2#L17081):**

```lm2
number\real\libbf\get_float64(input_a input_pres input_rnd_mode)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [libbf.c:2452](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-2452)

Source: [libbf.h:261](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L261)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_b9755024318ed55b"></a>
## `bf_get_int32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pres` | `@int` | Destination for the converted native numeric value. † |
| `a` | `@const_bf_t` | Arbitrary-precision binary floating-point value. † |
| `flags` | `int` | Integer conversion policy; BF_GET_INT_MOD selects modular reduction instead of saturation. † |

**LMX result type:** `int`.

```c
int bf_get_int32 ( int * pres , const bf_t * a , int flags )
```

modulo 2^n instead of saturation. NaN and infinity return 0

The rounding mode is always BF_RNDZ. Return BF_ST_INVALID_OP if there
is an overflow and 0 otherwise.

**Native result:** `int`.

**Call shape [`bf_get_int32`](../number.lm2#L17128):**

```lm2
number\real\libbf\get_int32(input_pres input_a input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [libbf.c:2552](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-2552)

Source: [libbf.c:2550](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L2550) · [libbf.h:375](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L375) · [libbf.h:377](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L377)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_26de958ce1107171"></a>
## `bf_get_int64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pres` | `@int64_t` | Destination for the converted native numeric value. † |
| `a` | `@const_bf_t` | Arbitrary-precision binary floating-point value. † |
| `flags` | `int` | Integer conversion policy; BF_GET_INT_MOD selects modular reduction instead of saturation. † |

**LMX result type:** `int`.

```c
int bf_get_int64 ( int64_t * pres , const bf_t * a , int flags )
```

The rounding mode is always BF_RNDZ. Return BF_ST_OVERFLOW if there is an overflow and 0 otherwise.

**Native result:** `int`.

**Call shape [`bf_get_int64`](../number.lm2#L17113):**

```lm2
number\real\libbf\get_int64(input_pres input_a input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [libbf.c:2596](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-2596)

Source: [libbf.c:2594](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L2594) · [libbf.h:378](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L378)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_b8dfab4e78b286c6"></a>
## `bf_get_uint64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pres` | `@uint64_t` | Destination for the converted native numeric value. † |
| `a` | `@const_bf_t` | Arbitrary-precision binary floating-point value. † |

**LMX result type:** `int`.

```c
int bf_get_uint64 ( uint64_t * pres , const bf_t * a )
```

The rounding mode is always BF_RNDZ. Return BF_ST_INVALID_OP if there is an overflow and 0 otherwise.

**Native result:** `int`.

**Call shape [`bf_get_uint64`](../number.lm2#L17258):**

```lm2
number\real\libbf\get_uint64(input_pres input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [libbf.c:2657](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-2657)

Source: [libbf.c:2655](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L2655) · [libbf.h:379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L379)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_7f930b09ea096b4e"></a>
## `bf_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `@bf_context_t` | LibBF arithmetic context providing allocation and shared arithmetic state. † |
| `r` | `@bf_t` | Arbitrary-precision binary floating-point value. † |

```c
void bf_init ( bf_context_t * s , bf_t * r )
```

**Native result:** `void`.

**Call shape [`bf_init`](../number.lm2#L16115):**

```lm2
number\real\libbf\init(input_s input_r)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [libbf.c:202](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-202)

Source: [libbf.h:218](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L218)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_858e9215d96658f9"></a>
## `bf_is_finite`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_bf_t` | Arbitrary-precision binary floating-point value. † |

**LMX result type:** `int`.

```c
static inline int bf_is_finite ( const bf_t * a )
```

**Native result:** `int`.

**Call shape [`bf_is_finite`](../number.lm2#L17418):**

```lm2
number\real\libbf\is_finite(input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [libbf.h:234](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-234)

Source: [libbf.h:234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L234)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_b7b6b7def5381422"></a>
## `bf_is_nan`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_bf_t` | Arbitrary-precision binary floating-point value. † |

**LMX result type:** `int`.

```c
static inline int bf_is_nan ( const bf_t * a )
```

**Native result:** `int`.

**Call shape [`bf_is_nan`](../number.lm2#L17423):**

```lm2
number\real\libbf\is_nan(input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [libbf.h:239](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-239)

Source: [libbf.h:239](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L239)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_68347bd44ec60f0b"></a>
## `bf_is_zero`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_bf_t` | Arbitrary-precision binary floating-point value. † |

**LMX result type:** `int`.

```c
static inline int bf_is_zero ( const bf_t * a )
```

**Native result:** `int`.

**Call shape [`bf_is_zero`](../number.lm2#L17428):**

```lm2
number\real\libbf\is_zero(input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [libbf.h:244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-244)

Source: [libbf.h:244](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L244)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_345ed07460974413"></a>
## `bf_isqrt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `limb_t` | Unsigned limb whose integer square root is computed. † |

**LMX result type:** `limb_t`.

```c
limb_t bf_isqrt ( limb_t a )
```

return floor(sqrt(a))

**Native result:** `limb_t`.

**Call shape [`bf_isqrt`](../number.lm2#L15895):**

```lm2
number\real\libbf\isqrt(input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [libbf.c:1950](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-1950)

Source: [libbf.c:1949](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L1949) · [libbf.h:398](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L398)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Nth root](https://en.wikipedia.org/wiki/Nth_root) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_4d061f477eb79022"></a>
## `bf_log`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@bf_t` | Arbitrary-precision binary floating-point value. † |
| `a` | `@const_bf_t` | Arbitrary-precision binary floating-point value. † |
| `prec` | `limb_t` | Requested arithmetic precision for the operation. † |
| `flags` | `bf_flags_t` | Rounding mode and exponent-range/representation controls encoded in bf_flags_t. † |

**LMX result type:** `int`.

```c
int bf_log ( bf_t * r , const bf_t * a , limb_t prec , bf_flags_t flags )
```

**Native result:** `int`.

**Call shape [`bf_log`](../number.lm2#L16479):**

```lm2
number\real\libbf\log(input_r input_a input_prec input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [libbf.c:4527](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-4527)

Source: [libbf.h:404](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L404)

**Further reading:** [DevDocs: log (related C operation)](https://devdocs.io/c/numeric/math/log) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_6cba8d131c3a6d77"></a>
## `bf_logic_and`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@bf_t` | Arbitrary-precision binary floating-point value. † |
| `a` | `@const_bf_t` | Arbitrary-precision binary floating-point value. † |
| `b` | `@const_bf_t` | Arbitrary-precision binary floating-point value. † |

**LMX result type:** `int`.

```c
int bf_logic_and ( bf_t * r , const bf_t * a , const bf_t * b )
```

'a' and 'b' must be integers. Return 0 or BF_ST_MEM_ERROR.

**Native result:** `int`.

**Call shape [`bf_logic_and`](../number.lm2#L16539):**

```lm2
number\real\libbf\logic_and(input_r input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [libbf.c:2440](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-2440)

Source: [libbf.c:2439](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L2439) · [libbf.h:306](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L306)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_bb593c1ff96d9cfd"></a>
## `bf_logic_or`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@bf_t` | Arbitrary-precision binary floating-point value. † |
| `a` | `@const_bf_t` | Arbitrary-precision binary floating-point value. † |
| `b` | `@const_bf_t` | Arbitrary-precision binary floating-point value. † |

**LMX result type:** `int`.

```c
int bf_logic_or ( bf_t * r , const bf_t * a , const bf_t * b )
```

'a' and 'b' must be integers. Return 0 or BF_ST_MEM_ERROR.

**Native result:** `int`.

**Call shape [`bf_logic_or`](../number.lm2#L16547):**

```lm2
number\real\libbf\logic_or(input_r input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [libbf.c:2428](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-2428)

Source: [libbf.c:2427](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L2427) · [libbf.h:304](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L304)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_a4d27fb2ccb12955"></a>
## `bf_logic_xor`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@bf_t` | Arbitrary-precision binary floating-point value. † |
| `a` | `@const_bf_t` | Arbitrary-precision binary floating-point value. † |
| `b` | `@const_bf_t` | Arbitrary-precision binary floating-point value. † |

**LMX result type:** `int`.

```c
int bf_logic_xor ( bf_t * r , const bf_t * a , const bf_t * b )
```

'a' and 'b' must be integers. Return 0 or BF_ST_MEM_ERROR.

**Native result:** `int`.

**Call shape [`bf_logic_xor`](../number.lm2#L16555):**

```lm2
number\real\libbf\logic_xor(input_r input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [libbf.c:2434](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-2434)

Source: [libbf.c:2433](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L2433) · [libbf.h:305](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L305)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_a9cb5a4804cd5372"></a>
## `bf_malloc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `@bf_context_t` | LibBF arithmetic context providing allocation and shared arithmetic state. † |
| `size` | `size_t` | Requested allocation size in bytes. † |

**LMX result type:** `@`.

```c
static inline void * bf_malloc ( bf_context_t * s , size_t size )
```

'size' must be != 0

**Native result:** `void *`.

**Call shape [`bf_malloc`](../number.lm2#L16196):**

```lm2
number\real\libbf\malloc(input_s input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [libbf.h:206](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-206)

Source: [libbf.h:205](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L205) · [libbf.h:206](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L206)

**Further reading:** [DevDocs: malloc (related C operation)](https://devdocs.io/c/memory/malloc) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_5f942455c6375ec8"></a>
## `bf_max`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `slimb_t` | Integer operand used to select the maximum or minimum. † |
| `b` | `slimb_t` | Integer operand used to select the maximum or minimum. † |

**LMX result type:** `slimb_t`.

```c
static inline slimb_t bf_max ( slimb_t a , slimb_t b )
```

**Native result:** `slimb_t`.

**Call shape [`bf_max`](../number.lm2#L17566):**

```lm2
number\real\libbf\max(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [libbf.h:178](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-178)

Source: [libbf.h:178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L178)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_016aac46c700d1ac"></a>
## `bf_memcpy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@bf_t` | Arbitrary-precision binary floating-point value. † |
| `a` | `@const_bf_t` | Arbitrary-precision binary floating-point value. † |

```c
static inline void bf_memcpy ( bf_t * r , const bf_t * a )
```

**Native result:** `void`.

**Call shape [`bf_memcpy`](../number.lm2#L16396):**

```lm2
number\real\libbf\memcpy(input_r input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [libbf.h:249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-249)

Source: [libbf.h:249](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L249)

**Further reading:** [DevDocs: memcpy (related C operation)](https://devdocs.io/c/string/byte/memcpy) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_ceea2093a7c26836"></a>
## `bf_min`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `slimb_t` | Integer operand used to select the maximum or minimum. † |
| `b` | `slimb_t` | Integer operand used to select the maximum or minimum. † |

**LMX result type:** `slimb_t`.

```c
static inline slimb_t bf_min ( slimb_t a , slimb_t b )
```

**Native result:** `slimb_t`.

**Call shape [`bf_min`](../number.lm2#L17572):**

```lm2
number\real\libbf\min(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [libbf.h:186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-186)

Source: [libbf.h:186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L186)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_adc5f17dcd68908d"></a>
## `bf_move`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@bf_t` | Arbitrary-precision binary floating-point value. † |
| `a` | `@bf_t` | Arbitrary-precision binary floating-point value. † |

```c
void bf_move ( bf_t * r , bf_t * a )
```

equivalent to bf_set(r, a); bf_delete(a)

**Native result:** `void`.

**Call shape [`bf_move`](../number.lm2#L17379):**

```lm2
number\real\libbf\move(input_r input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [libbf.c:318](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-318)

Source: [libbf.c:317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L317) · [libbf.h:260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L260)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_b8b79c72bfa05c6e"></a>
## `bf_mul`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@bf_t` | Arbitrary-precision binary floating-point value. † |
| `a` | `@const_bf_t` | Arbitrary-precision binary floating-point value. † |
| `b` | `@const_bf_t` | Arbitrary-precision binary floating-point value. † |
| `prec` | `limb_t` | Requested arithmetic precision for the operation. † |
| `flags` | `bf_flags_t` | Rounding mode and exponent-range/representation controls encoded in bf_flags_t. † |

**LMX result type:** `int`.

```c
int bf_mul ( bf_t * r , const bf_t * a , const bf_t * b , limb_t prec , bf_flags_t flags )
```

**Native result:** `int`.

**Call shape [`bf_mul`](../number.lm2#L16591):**

```lm2
number\real\libbf\mul(input_r input_a input_b input_prec input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [libbf.c:1541](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-1541)

Source: [libbf.h:285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L285)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_30083e3c852a611f"></a>
## `bf_mul_2exp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@bf_t` | Arbitrary-precision binary floating-point value. † |
| `e` | `slimb_t` | Signed binary exponent used to scale the value by 2^e. † |
| `prec` | `limb_t` | Requested arithmetic precision for the operation. † |
| `flags` | `bf_flags_t` | Rounding mode and exponent-range/representation controls encoded in bf_flags_t. † |

**LMX result type:** `int`.

```c
int bf_mul_2exp ( bf_t * r , slimb_t e , limb_t prec , bf_flags_t flags )
```

multiply 'r' by 2^e

**Native result:** `int`.

**Call shape [`bf_mul_2exp`](../number.lm2#L16730):**

```lm2
number\real\libbf\mul_2exp(input_r input_e input_prec input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [libbf.c:1625](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-1625)

Source: [libbf.c:1624](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L1624) · [libbf.h:289](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L289)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_20ae7197e6d55e04"></a>
## `bf_mul_log2_radix`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a1` | `slimb_t` | Signed integer factor multiplied by log2(radix), or its reciprocal when is_inv is set. † |
| `radix` | `uint` | Numeral-system base used for numeric conversion. † |
| `is_inv` | `int` | Selects multiplication by 1/log2(radix) instead of log2(radix). † |
| `is_ceil1` | `int` | Selects ceiling rounding of the scaled integer result; zero selects floor. † |

**LMX result type:** `slimb_t`.

```c
slimb_t bf_mul_log2_radix ( slimb_t a1 , unsigned int radix , int is_inv , int is_ceil1 )
```

compute floor(a*b) or ceil(a*b) with b = log2(radix) or b=1/log2(radix). For is_inv = 0, strict accuracy is not guaranteed when radix is not a power of two.

**Native result:** `slimb_t`.

**Call shape [`bf_mul_log2_radix`](../number.lm2#L17311):**

```lm2
number\real\libbf\mul_log2_radix(input_a1 input_radix input_is_inv input_is_ceil1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [libbf.c:3334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-3334)

Source: [libbf.c:3331](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L3331) · [libbf.h:388](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L388)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_f8d9dbe3a5deb830"></a>
## `bf_mul_pow_radix`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@bf_t` | Arbitrary-precision binary floating-point value. † |
| `T` | `@const_bf_t` | Arbitrary-precision binary floating-point value. † |
| `radix` | `limb_t` | Numeral-system base used for numeric conversion. † |
| `expn` | `slimb_t` | Signed exponent of the supplied radix multiplier. † |
| `prec` | `limb_t` | Requested arithmetic precision for the operation. † |
| `flags` | `bf_flags_t` | Rounding mode and exponent-range/representation controls encoded in bf_flags_t. † |

**LMX result type:** `int`.

```c
int bf_mul_pow_radix ( bf_t * r , const bf_t * T , limb_t radix , slimb_t expn , limb_t prec , bf_flags_t flags )
```

compute and round T * radix^expn.

**Native result:** `int`.

**Call shape [`bf_mul_pow_radix`](../number.lm2#L16524):**

```lm2
number\real\libbf\mul_pow_radix(input_r input_T input_radix input_expn input_prec input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [libbf.c:2775](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-2775)

Source: [libbf.c:2774](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L2774) · [libbf.h:325](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L325)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Exponentiation](https://en.wikipedia.org/wiki/Exponentiation) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_1c0a505e70244aa1"></a>
## `bf_mul_si`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@bf_t` | Arbitrary-precision binary floating-point value. † |
| `a` | `@const_bf_t` | Arbitrary-precision binary floating-point value. † |
| `b1` | `int64_t` | Native integer addend or multiplier of the arbitrary-precision operand. † |
| `prec` | `limb_t` | Requested arithmetic precision for the operation. † |
| `flags` | `bf_flags_t` | Rounding mode and exponent-range/representation controls encoded in bf_flags_t. † |

**LMX result type:** `int`.

```c
int bf_mul_si ( bf_t * r , const bf_t * a , int64_t b1 , limb_t prec , bf_flags_t flags )
```

**Native result:** `int`.

**Call shape [`bf_mul_si`](../number.lm2#L16423):**

```lm2
number\real\libbf\mul_si(input_r input_a input_b1 input_prec input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [libbf.c:2255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-2255)

Source: [libbf.h:287](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L287)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_692e7d836ebc10c9"></a>
## `bf_mul_ui`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@bf_t` | Arbitrary-precision binary floating-point value. † |
| `a` | `@const_bf_t` | Arbitrary-precision binary floating-point value. † |
| `b1` | `uint64_t` | Native integer addend or multiplier of the arbitrary-precision operand. † |
| `prec` | `limb_t` | Requested arithmetic precision for the operation. † |
| `flags` | `bf_flags_t` | Rounding mode and exponent-range/representation controls encoded in bf_flags_t. † |

**LMX result type:** `int`.

```c
int bf_mul_ui ( bf_t * r , const bf_t * a , uint64_t b1 , limb_t prec , bf_flags_t flags )
```

**Native result:** `int`.

**Call shape [`bf_mul_ui`](../number.lm2#L16673):**

```lm2
number\real\libbf\mul_ui(input_r input_a input_b1 input_prec input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [libbf.c:2243](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-2243)

Source: [libbf.h:286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L286)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_3757aac35f030522"></a>
## `bf_neg`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@bf_t` | Arbitrary-precision binary floating-point value. † |

```c
static inline void bf_neg ( bf_t * r )
```

**Native result:** `void`.

**Call shape [`bf_neg`](../number.lm2#L17363):**

```lm2
number\real\libbf\neg(input_r)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [libbf.h:229](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-229)

Source: [libbf.h:229](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L229)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_af2ec6c129d47d06"></a>
## `bf_normalize_and_round`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@bf_t` | Arbitrary-precision binary floating-point value. † |
| `prec1` | `limb_t` | Target significand precision for normalization and rounding. † |
| `flags` | `bf_flags_t` | Rounding mode and exponent-range/representation controls encoded in bf_flags_t. † |

**LMX result type:** `int`.

```c
int bf_normalize_and_round ( bf_t * r , limb_t prec1 , bf_flags_t flags )
```

'r' must be a finite number.

**Native result:** `int`.

**Call shape [`bf_normalize_and_round`](../number.lm2#L16320):**

```lm2
number\real\libbf\normalize_and_round(input_r input_prec1 input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [libbf.c:610](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-610)

Source: [libbf.c:609](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L609) · [libbf.h:386](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L386)

**Further reading:** [DevDocs: round (related C operation)](https://devdocs.io/c/numeric/math/round) · [Wikipedia: Rounding](https://en.wikipedia.org/wiki/Rounding) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_0182f6ab12e9f336"></a>
## `bf_pow`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@bf_t` | Arbitrary-precision binary floating-point value. † |
| `x` | `@const_bf_t` | Arbitrary-precision binary floating-point value. † |
| `y` | `@const_bf_t` | Arbitrary-precision binary floating-point value. † |
| `prec` | `limb_t` | Requested arithmetic precision for the operation. † |
| `flags` | `bf_flags_t` | Rounding mode and exponent-range/representation controls encoded in bf_flags_t. † |

**LMX result type:** `int`.

```c
int bf_pow ( bf_t * r , const bf_t * x , const bf_t * y , limb_t prec , bf_flags_t flags )
```

prec = BF_PREC_INF is accepted for x and y integers and y >= 0

**Native result:** `int`.

**Call shape [`bf_pow`](../number.lm2#L16618):**

```lm2
number\real\libbf\pow(input_r input_x input_y input_prec input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [libbf.c:4653](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-4653)

Source: [libbf.c:4652](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L4652) · [libbf.h:406](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L406)

**Further reading:** [DevDocs: pow (related C operation)](https://devdocs.io/c/numeric/math/pow) · [Wikipedia: Exponentiation](https://en.wikipedia.org/wiki/Exponentiation) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_e0f2b0069ed0f28b"></a>
## `bf_print_str`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `const_char_ptr` | Character data processed by this text operation. † |
| `a` | `@const_bf_t` | Arbitrary-precision binary floating-point value. † |

```c
void bf_print_str ( const char * str , const bf_t * a )
```

for debugging

**Native result:** `void`.

**Call shape [`bf_print_str`](../number.lm2#L15921):**

```lm2
number\real\libbf\print_str(input_str input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [libbf.c:730](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-730)

Source: [libbf.c:729](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L729) · [libbf.h:383](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L383)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_de97c4bb9a40f8dc"></a>
## `bf_realloc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `@bf_context_t` | LibBF arithmetic context providing allocation and shared arithmetic state. † |
| `ptr` | `@` | Existing context allocation to resize or release. † |
| `size` | `size_t` | Requested allocation size in bytes. † |

**LMX result type:** `@`.

```c
static inline void * bf_realloc ( bf_context_t * s , void * ptr , size_t size )
```

**Native result:** `void *`.

**Call shape [`bf_realloc`](../number.lm2#L16091):**

```lm2
number\real\libbf\realloc(input_s input_ptr input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [libbf.h:200](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-200)

Source: [libbf.h:200](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L200)

**Further reading:** [DevDocs: realloc (related C operation)](https://devdocs.io/c/memory/realloc) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_2f8afe2a7c6198aa"></a>
## `bf_rem`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@bf_t` | Arbitrary-precision binary floating-point value. † |
| `a` | `@const_bf_t` | Arbitrary-precision binary floating-point value. † |
| `b` | `@const_bf_t` | Arbitrary-precision binary floating-point value. † |
| `prec` | `limb_t` | Requested arithmetic precision for the operation. † |
| `flags` | `bf_flags_t` | Rounding mode and exponent-range/representation controls encoded in bf_flags_t. † |
| `rnd_mode` | `int` | Rounding mode for the numeric result. † |

**LMX result type:** `int`.

```c
int bf_rem ( bf_t * r , const bf_t * a , const bf_t * b , limb_t prec , bf_flags_t flags , int rnd_mode )
```

**Native result:** `int`.

**Call shape [`bf_rem`](../number.lm2#L16655):**

```lm2
number\real\libbf\rem(input_r input_a input_b input_prec input_flags input_rnd_mode)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [libbf.c:1845](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-1845)

Source: [libbf.h:294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L294)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_8a660ec350654cc7"></a>
## `bf_remquo`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pq` | `@slimb_t` | Destination for the integer quotient information accompanying the remainder. † |
| `r` | `@bf_t` | Arbitrary-precision binary floating-point value. † |
| `a` | `@const_bf_t` | Arbitrary-precision binary floating-point value. † |
| `b` | `@const_bf_t` | Arbitrary-precision binary floating-point value. † |
| `prec` | `limb_t` | Requested arithmetic precision for the operation. † |
| `flags` | `bf_flags_t` | Rounding mode and exponent-range/representation controls encoded in bf_flags_t. † |
| `rnd_mode` | `int` | Rounding mode for the numeric result. † |

**LMX result type:** `int`.

```c
int bf_remquo ( slimb_t * pq , bf_t * r , const bf_t * a , const bf_t * b , limb_t prec , bf_flags_t flags , int rnd_mode )
```

**Native result:** `int`.

**Call shape [`bf_remquo`](../number.lm2#L17245):**

```lm2
number\real\libbf\remquo(input_pq input_r input_a input_b input_prec input_flags input_rnd_mode)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [libbf.c:1866](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-1866)

Source: [libbf.h:296](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L296)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_0817dbcfc406c738"></a>
## `bf_resize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@bf_t` | Arbitrary-precision binary floating-point value. † |
| `len` | `limb_t` | Requested significand-storage length in internal limb_t words. † |

**LMX result type:** `int`.

```c
int bf_resize ( bf_t * r , limb_t len )
```

return 0 if OK, -1 if alloc error

**Native result:** `int`.

**Call shape [`bf_resize`](../number.lm2#L16284):**

```lm2
number\real\libbf\resize(input_r input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [libbf.c:212](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-212)

Source: [libbf.c:211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L211) · [libbf.h:384](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L384)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_75fbac45f1fa7937"></a>
## `bf_rint`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@bf_t` | Arbitrary-precision binary floating-point value. † |
| `rnd_mode` | `int` | Rounding mode for the numeric result. † |

**LMX result type:** `int`.

```c
int bf_rint ( bf_t * r , int rnd_mode )
```

round to integer with infinite precision

convert to integer (infinite precision)

**Native result:** `int`.

**Call shape [`bf_rint`](../number.lm2#L16258):**

```lm2
number\real\libbf\rint(input_r input_rnd_mode)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [libbf.c:2318](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-2318)

Source: [libbf.c:2317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L2317) · [libbf.h:298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L298) · [libbf.h:299](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L299)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_91408160fff3fef6"></a>
## `bf_round`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@bf_t` | Arbitrary-precision binary floating-point value. † |
| `prec` | `limb_t` | Requested arithmetic precision for the operation. † |
| `flags` | `bf_flags_t` | Rounding mode and exponent-range/representation controls encoded in bf_flags_t. † |

**LMX result type:** `int`.

```c
int bf_round ( bf_t * r , limb_t prec , bf_flags_t flags )
```

Cannot fail with BF_ST_MEM_ERROR.

**Native result:** `int`.

**Call shape [`bf_round`](../number.lm2#L16334):**

```lm2
number\real\libbf\round(input_r input_prec input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [libbf.c:685](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-685)

Source: [libbf.c:684](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L684) · [libbf.h:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L300)

**Further reading:** [DevDocs: round (related C operation)](https://devdocs.io/c/numeric/math/round) · [Wikipedia: Rounding](https://en.wikipedia.org/wiki/Rounding) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_543d821aaf9341eb"></a>
## `bf_set`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@bf_t` | Arbitrary-precision binary floating-point value. † |
| `a` | `@const_bf_t` | Arbitrary-precision binary floating-point value. † |

**LMX result type:** `int`.

```c
int bf_set ( bf_t * r , const bf_t * a )
```

return 0 or BF_ST_MEM_ERROR

**Native result:** `int`.

**Call shape [`bf_set`](../number.lm2#L16386):**

```lm2
number\real\libbf\set(input_r input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [libbf.c:303](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-303)

Source: [libbf.c:302](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L302) · [libbf.h:259](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L259)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_0ea20f78ba9de14b"></a>
## `bf_set_exp_bits`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | Number of exponent bits to encode in a bf_flags_t value. † |

**LMX result type:** `bf_flags_t`.

```c
static inline bf_flags_t bf_set_exp_bits ( int n )
```

**Native result:** `bf_flags_t`.

**Call shape [`bf_set_exp_bits`](../number.lm2#L15861):**

```lm2
number\real\libbf\set_exp_bits(input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [libbf.h:162](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-162)

Source: [libbf.h:162](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L162)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_0542aec3f2a72265"></a>
## `bf_set_float64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@bf_t` | Arbitrary-precision binary floating-point value. † |
| `d` | `double` | Native integer or binary64 value assigned to the arbitrary-precision destination. † |

**LMX result type:** `int`.

```c
int bf_set_float64 ( bf_t * a , double d )
```

**Native result:** `int`.

**Call shape [`bf_set_float64`](../number.lm2#L16229):**

```lm2
number\real\libbf\set_float64(input_a input_d)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [libbf.c:2501](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-2501)

Source: [libbf.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L262)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_81af920de0f98e69"></a>
## `bf_set_inf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@bf_t` | Arbitrary-precision binary floating-point value. † |
| `is_neg` | `int` | Nonzero sets a negative sign on the infinity or zero. † |

```c
void bf_set_inf ( bf_t * r , int is_neg )
```

**Native result:** `void`.

**Call shape [`bf_set_inf`](../number.lm2#L16240):**

```lm2
number\real\libbf\set_inf(input_r input_is_neg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [libbf.c:295](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-295)

Source: [libbf.h:258](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L258)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_5dc00a71ef0d0230"></a>
## `bf_set_nan`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@bf_t` | Arbitrary-precision binary floating-point value. † |

```c
void bf_set_nan ( bf_t * r )
```

**Native result:** `void`.

**Call shape [`bf_set_nan`](../number.lm2#L17368):**

```lm2
number\real\libbf\set_nan(input_r)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [libbf.c:281](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-281)

Source: [libbf.h:256](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L256)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_ebccf2b4e5b03801"></a>
## `bf_set_si`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@bf_t` | Arbitrary-precision binary floating-point value. † |
| `a` | `int64_t` | Native integer or binary64 value assigned to the arbitrary-precision destination. † |

**LMX result type:** `int`.

```c
int bf_set_si ( bf_t * r , int64_t a )
```

return 0 or BF_ST_MEM_ERROR

**Native result:** `int`.

**Call shape [`bf_set_si`](../number.lm2#L16271):**

```lm2
number\real\libbf\set_si(input_r input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [libbf.c:268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-268)

Source: [libbf.c:267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L267) · [libbf.h:255](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L255)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_e05ec20c7410f2ac"></a>
## `bf_set_ui`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@bf_t` | Arbitrary-precision binary floating-point value. † |
| `a` | `uint64_t` | Native integer or binary64 value assigned to the arbitrary-precision destination. † |

**LMX result type:** `int`.

```c
int bf_set_ui ( bf_t * r , uint64_t a )
```

return 0 or BF_ST_MEM_ERROR

**Native result:** `int`.

**Call shape [`bf_set_ui`](../number.lm2#L16743):**

```lm2
number\real\libbf\set_ui(input_r input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [libbf.c:227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-227)

Source: [libbf.c:226](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L226) · [libbf.h:254](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L254)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_efc90be011d59ffa"></a>
## `bf_set_zero`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@bf_t` | Arbitrary-precision binary floating-point value. † |
| `is_neg` | `int` | Nonzero sets a negative sign on the infinity or zero. † |

```c
void bf_set_zero ( bf_t * r , int is_neg )
```

**Native result:** `void`.

**Call shape [`bf_set_zero`](../number.lm2#L16246):**

```lm2
number\real\libbf\set_zero(input_r input_is_neg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [libbf.c:288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-288)

Source: [libbf.h:257](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L257)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_9bb0678881715dc8"></a>
## `bf_sin`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@bf_t` | Arbitrary-precision binary floating-point value. † |
| `a` | `@const_bf_t` | Arbitrary-precision binary floating-point value. † |
| `prec` | `limb_t` | Requested arithmetic precision for the operation. † |
| `flags` | `bf_flags_t` | Rounding mode and exponent-range/representation controls encoded in bf_flags_t. † |

**LMX result type:** `int`.

```c
int bf_sin ( bf_t * r , const bf_t * a , limb_t prec , bf_flags_t flags )
```

**Native result:** `int`.

**Call shape [`bf_sin`](../number.lm2#L16487):**

```lm2
number\real\libbf\sin(input_r input_a input_prec input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [libbf.c:4974](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-4974)

Source: [libbf.h:408](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L408)

**Further reading:** [DevDocs: sin (related C operation)](https://devdocs.io/c/numeric/math/sin) · [Wikipedia: Trigonometric functions](https://en.wikipedia.org/wiki/Trigonometric_functions) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_44c211ab62339d27"></a>
## `bf_sqrt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@bf_t` | Arbitrary-precision binary floating-point value. † |
| `a` | `@const_bf_t` | Arbitrary-precision binary floating-point value. † |
| `prec` | `limb_t` | Requested arithmetic precision for the operation. † |
| `flags` | `bf_flags_t` | Rounding mode and exponent-range/representation controls encoded in bf_flags_t. † |

**LMX result type:** `int`.

```c
int bf_sqrt ( bf_t * r , const bf_t * a , limb_t prec , bf_flags_t flags )
```

**Native result:** `int`.

**Call shape [`bf_sqrt`](../number.lm2#L16495):**

```lm2
number\real\libbf\sqrt(input_r input_a input_prec input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [libbf.c:2145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-2145)

Source: [libbf.h:302](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L302)

**Further reading:** [DevDocs: sqrt (related C operation)](https://devdocs.io/c/numeric/math/sqrt) · [Wikipedia: Nth root](https://en.wikipedia.org/wiki/Nth_root) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_959def0550091688"></a>
## `bf_sqrtrem`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@bf_t` | Arbitrary-precision binary floating-point value. † |
| `rem1` | `@bf_t` | Arbitrary-precision binary floating-point value. † |
| `a` | `@const_bf_t` | Arbitrary-precision binary floating-point value. † |

**LMX result type:** `int`.

```c
int bf_sqrtrem ( bf_t * r , bf_t * rem1 , const bf_t * a )
```

Integer square root with remainder. 'a' must be an integer. r = floor(sqrt(a)) and rem = a - r^2. BF_ST_INEXACT is set if the result is inexact. 'rem' can be NULL if the remainder is not needed.

**Native result:** `int`.

**Call shape [`bf_sqrtrem`](../number.lm2#L16350):**

```lm2
number\real\libbf\sqrtrem(input_r input_rem1 input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [libbf.c:2092](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-2092)

Source: [libbf.c:2089](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L2089) · [libbf.h:301](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L301)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Nth root](https://en.wikipedia.org/wiki/Nth_root) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_a57b85c5788a183e"></a>
## `bf_sub`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@bf_t` | Arbitrary-precision binary floating-point value. † |
| `a` | `@const_bf_t` | Arbitrary-precision binary floating-point value. † |
| `b` | `@const_bf_t` | Arbitrary-precision binary floating-point value. † |
| `prec` | `limb_t` | Requested arithmetic precision for the operation. † |
| `flags` | `bf_flags_t` | Rounding mode and exponent-range/representation controls encoded in bf_flags_t. † |

**LMX result type:** `int`.

```c
int bf_sub ( bf_t * r , const bf_t * a , const bf_t * b , limb_t prec , bf_flags_t flags )
```

**Native result:** `int`.

**Call shape [`bf_sub`](../number.lm2#L16600):**

```lm2
number\real\libbf\sub(input_r input_a input_b input_prec input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [libbf.c:2231](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-2231)

Source: [libbf.h:283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L283)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_09b1affb58faf55d"></a>
## `bf_tan`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@bf_t` | Arbitrary-precision binary floating-point value. † |
| `a` | `@const_bf_t` | Arbitrary-precision binary floating-point value. † |
| `prec` | `limb_t` | Requested arithmetic precision for the operation. † |
| `flags` | `bf_flags_t` | Rounding mode and exponent-range/representation controls encoded in bf_flags_t. † |

**LMX result type:** `int`.

```c
int bf_tan ( bf_t * r , const bf_t * a , limb_t prec , bf_flags_t flags )
```

**Native result:** `int`.

**Call shape [`bf_tan`](../number.lm2#L16503):**

```lm2
number\real\libbf\tan(input_r input_a input_prec input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [libbf.c:5018](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-5018)

Source: [libbf.h:409](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L409)

**Further reading:** [DevDocs: tan (related C operation)](https://devdocs.io/c/numeric/math/tan) · [Wikipedia: Trigonometric functions](https://en.wikipedia.org/wiki/Trigonometric_functions) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_b935cc3e8bb22c57"></a>
## `bfdec_add`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@bfdec_t` | Arbitrary-precision decimal floating-point value. † |
| `a` | `@const_bfdec_t` | Arbitrary-precision decimal floating-point value. † |
| `b` | `@const_bfdec_t` | Arbitrary-precision decimal floating-point value. † |
| `prec` | `limb_t` | Requested arithmetic precision for the operation. † |
| `flags` | `bf_flags_t` | Rounding mode and exponent-range/representation controls encoded in bf_flags_t. † |

**LMX result type:** `int`.

```c
int bfdec_add ( bfdec_t * r , const bfdec_t * a , const bfdec_t * b , limb_t prec , bf_flags_t flags )
```

**Native result:** `int`.

**Call shape [`bfdec_add`](../number.lm2#L16981):**

```lm2
number\real\libbf\bfdec_add(input_r input_a input_b input_prec input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [libbf.c:6709](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-6709)

Source: [libbf.h:500](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L500)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_4f2f6e001edf7d6d"></a>
## `bfdec_add_si`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@bfdec_t` | Arbitrary-precision decimal floating-point value. † |
| `a` | `@const_bfdec_t` | Arbitrary-precision decimal floating-point value. † |
| `b1` | `int64_t` | Native integer addend or multiplier of the arbitrary-precision operand. † |
| `prec` | `limb_t` | Requested arithmetic precision for the operation. † |
| `flags` | `bf_flags_t` | Rounding mode and exponent-range/representation controls encoded in bf_flags_t. † |

**LMX result type:** `int`.

```c
int bfdec_add_si ( bfdec_t * r , const bfdec_t * a , int64_t b1 , limb_t prec , bf_flags_t flags )
```

**Native result:** `int`.

**Call shape [`bfdec_add_si`](../number.lm2#L16923):**

```lm2
number\real\libbf\bfdec_add_si(input_r input_a input_b1 input_prec input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [libbf.c:6795](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-6795)

Source: [libbf.h:504](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L504)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_0a9fc8a04ca610a5"></a>
## `bfdec_atof`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@bfdec_t` | Arbitrary-precision decimal floating-point value. † |
| `str` | `const_char_ptr` | Character data processed by this text operation. † |
| `pnext` | `const_char_ptr_ptr` | Destination for the first character not consumed while parsing the number. † |
| `prec` | `limb_t` | Requested arithmetic precision for the operation. † |
| `flags` | `bf_flags_t` | Parsing options together with rounding and exponent-range controls; BF_ATOF options govern prefixes and special values. † |

**LMX result type:** `int`.

```c
int bfdec_atof ( bfdec_t * r , const char * str , const char * * pnext , limb_t prec , bf_flags_t flags )
```

**Native result:** `int`.

**Call shape [`bfdec_atof`](../number.lm2#L16761):**

```lm2
number\real\libbf\bfdec_atof(input_r input_str input_pnext input_prec input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [libbf.c:7208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-7208)

Source: [libbf.h:523](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L523)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_68748a2e4fed1df8"></a>
## `bfdec_cmp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_bfdec_t` | Arbitrary-precision decimal floating-point value. † |
| `b` | `@const_bfdec_t` | Arbitrary-precision decimal floating-point value. † |

**LMX result type:** `int`.

```c
static inline int bfdec_cmp ( const bfdec_t * a , const bfdec_t * b )
```

**Native result:** `int`.

**Call shape [`bfdec_cmp`](../number.lm2#L17514):**

```lm2
number\real\libbf\bfdec_cmp(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [libbf.h:483](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-483)

Source: [libbf.h:483](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L483)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_daef5b9c45617055"></a>
## `bfdec_cmp_eq`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_bfdec_t` | Arbitrary-precision decimal floating-point value. † |
| `b` | `@const_bfdec_t` | Arbitrary-precision decimal floating-point value. † |

**LMX result type:** `int`.

```c
static inline int bfdec_cmp_eq ( const bfdec_t * a , const bfdec_t * b )
```

**Native result:** `int`.

**Call shape [`bfdec_cmp_eq`](../number.lm2#L17520):**

```lm2
number\real\libbf\bfdec_cmp_eq(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [libbf.h:487](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-487)

Source: [libbf.h:487](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L487)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_c96fa220e2ed13c5"></a>
## `bfdec_cmp_full`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_bfdec_t` | Arbitrary-precision decimal floating-point value. † |
| `b` | `@const_bfdec_t` | Arbitrary-precision decimal floating-point value. † |

**LMX result type:** `int`.

```c
static inline int bfdec_cmp_full ( const bfdec_t * a , const bfdec_t * b )
```

**Native result:** `int`.

**Call shape [`bfdec_cmp_full`](../number.lm2#L17526):**

```lm2
number\real\libbf\bfdec_cmp_full(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [libbf.h:479](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-479)

Source: [libbf.h:479](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L479)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_9ff606d07da55da3"></a>
## `bfdec_cmp_le`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_bfdec_t` | Arbitrary-precision decimal floating-point value. † |
| `b` | `@const_bfdec_t` | Arbitrary-precision decimal floating-point value. † |

**LMX result type:** `int`.

```c
static inline int bfdec_cmp_le ( const bfdec_t * a , const bfdec_t * b )
```

**Native result:** `int`.

**Call shape [`bfdec_cmp_le`](../number.lm2#L17532):**

```lm2
number\real\libbf\bfdec_cmp_le(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [libbf.h:491](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-491)

Source: [libbf.h:491](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L491)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_7c021c27ea610efb"></a>
## `bfdec_cmp_lt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_bfdec_t` | Arbitrary-precision decimal floating-point value. † |
| `b` | `@const_bfdec_t` | Arbitrary-precision decimal floating-point value. † |

**LMX result type:** `int`.

```c
static inline int bfdec_cmp_lt ( const bfdec_t * a , const bfdec_t * b )
```

**Native result:** `int`.

**Call shape [`bfdec_cmp_lt`](../number.lm2#L17538):**

```lm2
number\real\libbf\bfdec_cmp_lt(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [libbf.h:495](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-495)

Source: [libbf.h:495](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L495)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_0eee2c75869d4b56"></a>
## `bfdec_cmpu`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_bfdec_t` | Arbitrary-precision decimal floating-point value. † |
| `b` | `@const_bfdec_t` | Arbitrary-precision decimal floating-point value. † |

**LMX result type:** `int`.

```c
static inline int bfdec_cmpu ( const bfdec_t * a , const bfdec_t * b )
```

**Native result:** `int`.

**Call shape [`bfdec_cmpu`](../number.lm2#L17544):**

```lm2
number\real\libbf\bfdec_cmpu(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [libbf.h:475](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-475)

Source: [libbf.h:475](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L475)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_cf1e4849947b38bf"></a>
## `bfdec_delete`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@bfdec_t` | Arbitrary-precision decimal floating-point value. † |

```c
static inline void bfdec_delete ( bfdec_t * r )
```

**Native result:** `void`.

**Call shape [`bfdec_delete`](../number.lm2#L17388):**

```lm2
number\real\libbf\bfdec_delete(input_r)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [libbf.h:422](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-422)

Source: [libbf.h:422](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L422)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_6dd19e96cf628012"></a>
## `bfdec_div`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@bfdec_t` | Arbitrary-precision decimal floating-point value. † |
| `a` | `@const_bfdec_t` | Arbitrary-precision decimal floating-point value. † |
| `b` | `@const_bfdec_t` | Arbitrary-precision decimal floating-point value. † |
| `prec` | `limb_t` | Requested arithmetic precision for the operation. † |
| `flags` | `bf_flags_t` | Rounding mode and exponent-range/representation controls encoded in bf_flags_t. † |

**LMX result type:** `int`.

```c
int bfdec_div ( bfdec_t * r , const bfdec_t * a , const bfdec_t * b , limb_t prec , bf_flags_t flags )
```

**Native result:** `int`.

**Call shape [`bfdec_div`](../number.lm2#L16990):**

```lm2
number\real\libbf\bfdec_div(input_r input_a input_b input_prec input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [libbf.c:6901](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-6901)

Source: [libbf.h:510](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L510)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_edd2de0aa5e8c2c8"></a>
## `bfdec_divrem`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `q` | `@bfdec_t` | Arbitrary-precision decimal floating-point value. † |
| `r` | `@bfdec_t` | Arbitrary-precision decimal floating-point value. † |
| `a` | `@const_bfdec_t` | Arbitrary-precision decimal floating-point value. † |
| `b` | `@const_bfdec_t` | Arbitrary-precision decimal floating-point value. † |
| `prec` | `limb_t` | Requested arithmetic precision for the operation. † |
| `flags` | `bf_flags_t` | Rounding mode and exponent-range/representation controls encoded in bf_flags_t. † |
| `rnd_mode` | `int` | Rounding mode for the numeric result. † |

**LMX result type:** `int`.

```c
int bfdec_divrem ( bfdec_t * q , bfdec_t * r , const bfdec_t * a , const bfdec_t * b , limb_t prec , bf_flags_t flags , int rnd_mode )
```

division and remainder.

rnd_mode is the rounding mode for the quotient. The additional
rounding mode BF_RND_EUCLIDIAN is supported.

'q' is an integer. 'r' is rounded with prec and flags (prec can be
BF_PREC_INF).

**Native result:** `int`.

**Call shape [`bfdec_divrem`](../number.lm2#L16866):**

```lm2
number\real\libbf\bfdec_divrem(input_q input_r input_a input_b input_prec input_flags input_rnd_mode)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [libbf.c:6931](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-6931)

Source: [libbf.c:6923](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L6923) · [libbf.h:512](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L512)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_8cde6e90baae9fd4"></a>
## `bfdec_from_f`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@bfdec_t` | Arbitrary-precision decimal floating-point value. † |
| `a` | `@const_bf_t` | Arbitrary-precision binary floating-point value. † |
| `prec` | `limb_t` | Requested arithmetic precision for the operation. † |
| `flags` | `bf_flags_t` | Rounding mode and exponent-range/representation controls encoded in bf_flags_t. † |

**LMX result type:** `int`.

```c
int bfdec_from_f ( bfdec_t * r , const bf_t * a , limb_t prec , bf_flags_t flags )
```

convert a binary float to decimal float.

**Native result:** `int`.

**Call shape [`bfdec_from_f`](../number.lm2#L16883):**

```lm2
number\real\libbf\bfdec_from_f(input_r input_a input_prec input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [libbf.c:7243](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-7243)

Source: [libbf.c:7242](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L7242) · [libbf.h:526](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L526)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_5e8f3d6fcfbc7438"></a>
## `bfdec_ftoa`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `plen` | `@size_t` | Destination for the length of the generated numeric text. † |
| `a` | `@const_bfdec_t` | Arbitrary-precision decimal floating-point value. † |
| `prec` | `limb_t` | Requested arithmetic precision for the operation. † |
| `flags` | `bf_flags_t` | Formatting mode and options, including rounding, fixed/fractional/free format and exponential/prefix controls. † |

**LMX result type:** `@char`.

```c
char * bfdec_ftoa ( size_t * plen , const bfdec_t * a , limb_t prec , bf_flags_t flags )
```

**Native result:** `char *`.

**Call shape [`bfdec_ftoa`](../number.lm2#L17223):**

```lm2
number\real\libbf\bfdec_ftoa(input_plen input_a input_prec input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [libbf.c:7203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-7203)

Source: [libbf.h:522](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L522)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_bbefd6dc01cb1250"></a>
## `bfdec_get_int32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pres` | `@int` | Destination for the converted native numeric value. † |
| `a` | `@const_bfdec_t` | Arbitrary-precision decimal floating-point value. † |

**LMX result type:** `int`.

```c
int bfdec_get_int32 ( int * pres , const bfdec_t * a )
```

The rounding mode is always BF_RNDZ. Return BF_ST_OVERFLOW if there is an overflow and 0 otherwise. No memory error is possible.

**Native result:** `int`.

**Call shape [`bfdec_get_int32`](../number.lm2#L17142):**

```lm2
number\real\libbf\bfdec_get_int32(input_pres input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [libbf.c:7138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-7138)

Source: [libbf.c:7136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L7136) · [libbf.h:519](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L519)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_260405adae2be8c3"></a>
## `bfdec_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `@bf_context_t` | LibBF arithmetic context providing allocation and shared arithmetic state. † |
| `r` | `@bfdec_t` | Arbitrary-precision decimal floating-point value. † |

```c
static inline void bfdec_init ( bf_context_t * s , bfdec_t * r )
```

decimal floating point

**Native result:** `void`.

**Call shape [`bfdec_init`](../number.lm2#L16127):**

```lm2
number\real\libbf\bfdec_init(input_s input_r)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [libbf.h:418](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-418)

Source: [libbf.h:416](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L416) · [libbf.h:418](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L418)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_1c24b4caa6fbd56d"></a>
## `bfdec_is_finite`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_bfdec_t` | Arbitrary-precision decimal floating-point value. † |

**LMX result type:** `int`.

```c
static inline int bfdec_is_finite ( const bfdec_t * a )
```

**Native result:** `int`.

**Call shape [`bfdec_is_finite`](../number.lm2#L17493):**

```lm2
number\real\libbf\bfdec_is_finite(input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [libbf.h:432](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-432)

Source: [libbf.h:432](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L432)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_99e98c85bda73cb1"></a>
## `bfdec_is_nan`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_bfdec_t` | Arbitrary-precision decimal floating-point value. † |

**LMX result type:** `int`.

```c
static inline int bfdec_is_nan ( const bfdec_t * a )
```

**Native result:** `int`.

**Call shape [`bfdec_is_nan`](../number.lm2#L17498):**

```lm2
number\real\libbf\bfdec_is_nan(input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [libbf.h:437](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-437)

Source: [libbf.h:437](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L437)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_63cae543134b0467"></a>
## `bfdec_is_zero`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_bfdec_t` | Arbitrary-precision decimal floating-point value. † |

**LMX result type:** `int`.

```c
static inline int bfdec_is_zero ( const bfdec_t * a )
```

**Native result:** `int`.

**Call shape [`bfdec_is_zero`](../number.lm2#L17503):**

```lm2
number\real\libbf\bfdec_is_zero(input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [libbf.h:442](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-442)

Source: [libbf.h:442](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L442)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_cc9862ef86beeb78"></a>
## `bfdec_memcpy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@bfdec_t` | Arbitrary-precision decimal floating-point value. † |
| `a` | `@const_bfdec_t` | Arbitrary-precision decimal floating-point value. † |

```c
static inline void bfdec_memcpy ( bfdec_t * r , const bfdec_t * a )
```

**Native result:** `void`.

**Call shape [`bfdec_memcpy`](../number.lm2#L16905):**

```lm2
number\real\libbf\bfdec_memcpy(input_r input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [libbf.h:447](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-447)

Source: [libbf.h:447](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L447)

**Further reading:** [DevDocs: memcpy (related C operation)](https://devdocs.io/c/string/byte/memcpy) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_479c50cc8742a857"></a>
## `bfdec_move`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@bfdec_t` | Arbitrary-precision decimal floating-point value. † |
| `a` | `@bfdec_t` | Arbitrary-precision decimal floating-point value. † |

```c
static inline void bfdec_move ( bfdec_t * r , bfdec_t * a )
```

**Native result:** `void`.

**Call shape [`bfdec_move`](../number.lm2#L17408):**

```lm2
number\real\libbf\bfdec_move(input_r input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [libbf.h:471](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-471)

Source: [libbf.h:471](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L471)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_f0bdfa54c8acb96c"></a>
## `bfdec_mul`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@bfdec_t` | Arbitrary-precision decimal floating-point value. † |
| `a` | `@const_bfdec_t` | Arbitrary-precision decimal floating-point value. † |
| `b` | `@const_bfdec_t` | Arbitrary-precision decimal floating-point value. † |
| `prec` | `limb_t` | Requested arithmetic precision for the operation. † |
| `flags` | `bf_flags_t` | Rounding mode and exponent-range/representation controls encoded in bf_flags_t. † |

**LMX result type:** `int`.

```c
int bfdec_mul ( bfdec_t * r , const bfdec_t * a , const bfdec_t * b , limb_t prec , bf_flags_t flags )
```

**Native result:** `int`.

**Call shape [`bfdec_mul`](../number.lm2#L16999):**

```lm2
number\real\libbf\bfdec_mul(input_r input_a input_b input_prec input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [libbf.c:6723](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-6723)

Source: [libbf.h:506](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L506)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_8d9f06075530acf5"></a>
## `bfdec_mul_si`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@bfdec_t` | Arbitrary-precision decimal floating-point value. † |
| `a` | `@const_bfdec_t` | Arbitrary-precision decimal floating-point value. † |
| `b1` | `int64_t` | Native integer addend or multiplier of the arbitrary-precision operand. † |
| `prec` | `limb_t` | Requested arithmetic precision for the operation. † |
| `flags` | `bf_flags_t` | Rounding mode and exponent-range/representation controls encoded in bf_flags_t. † |

**LMX result type:** `int`.

```c
int bfdec_mul_si ( bfdec_t * r , const bfdec_t * a , int64_t b1 , limb_t prec , bf_flags_t flags )
```

**Native result:** `int`.

**Call shape [`bfdec_mul_si`](../number.lm2#L16932):**

```lm2
number\real\libbf\bfdec_mul_si(input_r input_a input_b1 input_prec input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [libbf.c:6783](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-6783)

Source: [libbf.h:508](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L508)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_ec0d3338f87c168e"></a>
## `bfdec_neg`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@bfdec_t` | Arbitrary-precision decimal floating-point value. † |

```c
static inline void bfdec_neg ( bfdec_t * r )
```

**Native result:** `void`.

**Call shape [`bfdec_neg`](../number.lm2#L17393):**

```lm2
number\real\libbf\bfdec_neg(input_r)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [libbf.h:427](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-427)

Source: [libbf.h:427](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L427)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_2b573dc88d5868fd"></a>
## `bfdec_normalize_and_round`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@bfdec_t` | Arbitrary-precision decimal floating-point value. † |
| `prec1` | `limb_t` | Target significand precision for normalization and rounding. † |
| `flags` | `bf_flags_t` | Rounding mode and exponent-range/representation controls encoded in bf_flags_t. † |

**LMX result type:** `int`.

```c
int bfdec_normalize_and_round ( bfdec_t * r , limb_t prec1 , bf_flags_t flags )
```

'r' must be a finite number. Cannot fail with BF_ST_MEM_ERROR.

**Native result:** `int`.

**Call shape [`bfdec_normalize_and_round`](../number.lm2#L16829):**

```lm2
number\real\libbf\bfdec_normalize_and_round(input_r input_prec1 input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [libbf.c:6509](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-6509)

Source: [libbf.c:6508](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L6508) · [libbf.h:535](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L535)

**Further reading:** [DevDocs: round (related C operation)](https://devdocs.io/c/numeric/math/round) · [Wikipedia: Rounding](https://en.wikipedia.org/wiki/Rounding) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_e451b242b811ff66"></a>
## `bfdec_pow_ui`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@bfdec_t` | Arbitrary-precision decimal floating-point value. † |
| `a` | `@const_bfdec_t` | Arbitrary-precision decimal floating-point value. † |
| `b` | `limb_t` | Unsigned integer exponent of the decimal value. † |

**LMX result type:** `int`.

```c
int bfdec_pow_ui ( bfdec_t * r , const bfdec_t * a , limb_t b )
```

power to an integer with infinite precision

**Native result:** `int`.

**Call shape [`bfdec_pow_ui`](../number.lm2#L16947):**

```lm2
number\real\libbf\bfdec_pow_ui(input_r input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [libbf.c:7186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-7186)

Source: [libbf.c:7185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L7185) · [libbf.h:520](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L520)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Exponentiation](https://en.wikipedia.org/wiki/Exponentiation) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_d518c77c391450a3"></a>
## `bfdec_print_str`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `const_char_ptr` | Character data processed by this text operation. † |
| `a` | `@const_bfdec_t` | Arbitrary-precision decimal floating-point value. † |

```c
void bfdec_print_str ( const char * str , const bfdec_t * a )
```

for debugging

**Native result:** `void`.

**Call shape [`bfdec_print_str`](../number.lm2#L15933):**

```lm2
number\real\libbf\bfdec_print_str(input_str input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [libbf.c:6252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-6252)

Source: [libbf.c:6251](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L6251) · [libbf.h:530](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L530)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_5db9bb540f23fe41"></a>
## `bfdec_rem`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@bfdec_t` | Arbitrary-precision decimal floating-point value. † |
| `a` | `@const_bfdec_t` | Arbitrary-precision decimal floating-point value. † |
| `b` | `@const_bfdec_t` | Arbitrary-precision decimal floating-point value. † |
| `prec` | `limb_t` | Requested arithmetic precision for the operation. † |
| `flags` | `bf_flags_t` | Rounding mode and exponent-range/representation controls encoded in bf_flags_t. † |
| `rnd_mode` | `int` | Rounding mode for the numeric result. † |

**LMX result type:** `int`.

```c
int bfdec_rem ( bfdec_t * r , const bfdec_t * a , const bfdec_t * b , limb_t prec , bf_flags_t flags , int rnd_mode )
```

**Native result:** `int`.

**Call shape [`bfdec_rem`](../number.lm2#L17028):**

```lm2
number\real\libbf\bfdec_rem(input_r input_a input_b input_prec input_flags input_rnd_mode)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [libbf.c:7036](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-7036)

Source: [libbf.h:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L514)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_420dd0ba183f77a4"></a>
## `bfdec_resize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@bfdec_t` | Arbitrary-precision decimal floating-point value. † |
| `len` | `limb_t` | Requested significand-storage length in internal limb_t words. † |

**LMX result type:** `int`.

```c
static inline int bfdec_resize ( bfdec_t * r , limb_t len )
```

**Native result:** `int`.

**Call shape [`bfdec_resize`](../number.lm2#L16814):**

```lm2
number\real\libbf\bfdec_resize(input_r input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [libbf.h:531](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-531)

Source: [libbf.h:531](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L531)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_a50ce035e8b8625f"></a>
## `bfdec_rint`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@bfdec_t` | Arbitrary-precision decimal floating-point value. † |
| `rnd_mode` | `int` | Rounding mode for the numeric result. † |

**LMX result type:** `int`.

```c
int bfdec_rint ( bfdec_t * r , int rnd_mode )
```

convert to integer (infinite precision)

**Native result:** `int`.

**Call shape [`bfdec_rint`](../number.lm2#L16790):**

```lm2
number\real\libbf\bfdec_rint(input_r input_rnd_mode)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [libbf.c:7049](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-7049)

Source: [libbf.c:7048](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L7048) · [libbf.h:516](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L516)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_4e67051435674471"></a>
## `bfdec_round`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@bfdec_t` | Arbitrary-precision decimal floating-point value. † |
| `prec` | `limb_t` | Requested arithmetic precision for the operation. † |
| `flags` | `bf_flags_t` | Rounding mode and exponent-range/representation controls encoded in bf_flags_t. † |

**LMX result type:** `int`.

```c
int bfdec_round ( bfdec_t * r , limb_t prec , bf_flags_t flags )
```

Cannot fail with BF_ST_MEM_ERROR.

**Native result:** `int`.

**Call shape [`bfdec_round`](../number.lm2#L16843):**

```lm2
number\real\libbf\bfdec_round(input_r input_prec input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [libbf.c:6501](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-6501)

Source: [libbf.c:6500](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L6500) · [libbf.h:518](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L518)

**Further reading:** [DevDocs: round (related C operation)](https://devdocs.io/c/numeric/math/round) · [Wikipedia: Rounding](https://en.wikipedia.org/wiki/Rounding) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_3e68d59ab265b450"></a>
## `bfdec_set`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@bfdec_t` | Arbitrary-precision decimal floating-point value. † |
| `a` | `@const_bfdec_t` | Arbitrary-precision decimal floating-point value. † |

**LMX result type:** `int`.

```c
static inline int bfdec_set ( bfdec_t * r , const bfdec_t * a )
```

**Native result:** `int`.

**Call shape [`bfdec_set`](../number.lm2#L16895):**

```lm2
number\real\libbf\bfdec_set(input_r input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [libbf.h:467](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-467)

Source: [libbf.h:467](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L467)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_d223ca9914128778"></a>
## `bfdec_set_inf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@bfdec_t` | Arbitrary-precision decimal floating-point value. † |
| `is_neg` | `int` | Nonzero sets a negative sign on the infinity or zero. † |

```c
static inline void bfdec_set_inf ( bfdec_t * r , int is_neg )
```

**Native result:** `void`.

**Call shape [`bfdec_set_inf`](../number.lm2#L16772):**

```lm2
number\real\libbf\bfdec_set_inf(input_r input_is_neg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [libbf.h:463](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-463)

Source: [libbf.h:463](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L463)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_9dac58158323e931"></a>
## `bfdec_set_nan`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@bfdec_t` | Arbitrary-precision decimal floating-point value. † |

```c
static inline void bfdec_set_nan ( bfdec_t * r )
```

**Native result:** `void`.

**Call shape [`bfdec_set_nan`](../number.lm2#L17398):**

```lm2
number\real\libbf\bfdec_set_nan(input_r)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [libbf.h:455](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-455)

Source: [libbf.h:455](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L455)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_7991ddc3b763cefa"></a>
## `bfdec_set_si`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@bfdec_t` | Arbitrary-precision decimal floating-point value. † |
| `a` | `int64_t` | Native integer or binary64 value assigned to the arbitrary-precision destination. † |

**LMX result type:** `int`.

```c
int bfdec_set_si ( bfdec_t * r , int64_t a )
```

**Native result:** `int`.

**Call shape [`bfdec_set_si`](../number.lm2#L16802):**

```lm2
number\real\libbf\bfdec_set_si(input_r input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [libbf.c:6570](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-6570)

Source: [libbf.h:453](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L453)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_cf16cf534f9875f5"></a>
## `bfdec_set_ui`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@bfdec_t` | Arbitrary-precision decimal floating-point value. † |
| `a` | `uint64_t` | Native integer or binary64 value assigned to the arbitrary-precision destination. † |

**LMX result type:** `int`.

```c
int bfdec_set_ui ( bfdec_t * r , uint64_t a )
```

**Native result:** `int`.

**Call shape [`bfdec_set_ui`](../number.lm2#L17040):**

```lm2
number\real\libbf\bfdec_set_ui(input_r input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [libbf.c:6538](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-6538)

Source: [libbf.h:452](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L452)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_84db3940ff82e735"></a>
## `bfdec_set_zero`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@bfdec_t` | Arbitrary-precision decimal floating-point value. † |
| `is_neg` | `int` | Nonzero sets a negative sign on the infinity or zero. † |

```c
static inline void bfdec_set_zero ( bfdec_t * r , int is_neg )
```

**Native result:** `void`.

**Call shape [`bfdec_set_zero`](../number.lm2#L16778):**

```lm2
number\real\libbf\bfdec_set_zero(input_r input_is_neg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [libbf.h:459](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-459)

Source: [libbf.h:459](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L459)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_a9964ff9e4118428"></a>
## `bfdec_sqrt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@bfdec_t` | Arbitrary-precision decimal floating-point value. † |
| `a` | `@const_bfdec_t` | Arbitrary-precision decimal floating-point value. † |
| `prec` | `limb_t` | Requested arithmetic precision for the operation. † |
| `flags` | `bf_flags_t` | Rounding mode and exponent-range/representation controls encoded in bf_flags_t. † |

**LMX result type:** `int`.

```c
int bfdec_sqrt ( bfdec_t * r , const bfdec_t * a , limb_t prec , bf_flags_t flags )
```

**Native result:** `int`.

**Call shape [`bfdec_sqrt`](../number.lm2#L16963):**

```lm2
number\real\libbf\bfdec_sqrt(input_r input_a input_prec input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [libbf.c:7054](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-7054)

Source: [libbf.h:517](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L517)

**Further reading:** [DevDocs: sqrt (related C operation)](https://devdocs.io/c/numeric/math/sqrt) · [Wikipedia: Nth root](https://en.wikipedia.org/wiki/Nth_root) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_4d2a7af96201d181"></a>
## `bfdec_sub`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@bfdec_t` | Arbitrary-precision decimal floating-point value. † |
| `a` | `@const_bfdec_t` | Arbitrary-precision decimal floating-point value. † |
| `b` | `@const_bfdec_t` | Arbitrary-precision decimal floating-point value. † |
| `prec` | `limb_t` | Requested arithmetic precision for the operation. † |
| `flags` | `bf_flags_t` | Rounding mode and exponent-range/representation controls encoded in bf_flags_t. † |

**LMX result type:** `int`.

```c
int bfdec_sub ( bfdec_t * r , const bfdec_t * a , const bfdec_t * b , limb_t prec , bf_flags_t flags )
```

**Native result:** `int`.

**Call shape [`bfdec_sub`](../number.lm2#L17008):**

```lm2
number\real\libbf\bfdec_sub(input_r input_a input_b input_prec input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [libbf.c:6716](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-6716)

Source: [libbf.h:502](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L502)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_4fba6d3872f296b5"></a>
## `bfdec_to_f`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@bf_t` | Arbitrary-precision binary floating-point value. † |
| `a` | `@const_bfdec_t` | Arbitrary-precision decimal floating-point value. † |
| `prec` | `limb_t` | Requested arithmetic precision for the operation. † |
| `flags` | `bf_flags_t` | Rounding mode and exponent-range/representation controls encoded in bf_flags_t. † |

**LMX result type:** `int`.

```c
int bfdec_to_f ( bf_t * r , const bfdec_t * a , limb_t prec , bf_flags_t flags )
```

convert a decimal float to binary float.

**Native result:** `int`.

**Call shape [`bfdec_to_f`](../number.lm2#L16690):**

```lm2
number\real\libbf\bfdec_to_f(input_r input_a input_prec input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [libbf.c:7217](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-7217)

Source: [libbf.c:7216](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L7216) · [libbf.h:525](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L525)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_50ad8168b6ceb3ba"></a>
## `clamp_int`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `val` | `int` | Integer clamped to the interval from min_val to max_val. † |
| `min_val` | `int` | Lower or upper bound of the integer clamping interval. † |
| `max_val` | `int` | Lower or upper bound of the integer clamping interval. † |

**LMX result type:** `int`.

```c
static inline int clamp_int ( int val , int min_val , int max_val )
```

**Native result:** `int`.

**Call shape [`clamp_int`](../number.lm2#L15874):**

```lm2
number\real\libbf\clamp_int(input_val input_min_val input_max_val)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cutils.h:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=en#line-77)

Source: [cutils.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L77)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_a78e57fb2a55e230"></a>
## `clz32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `uint` | Unsigned word whose leading or trailing zero bits are counted. † |

**LMX result type:** `int`.

```c
static inline int clz32 ( unsigned int a )
```

WARNING: undefined if a = 0

**Native result:** `int`.

**Call shape [`clz32`](../number.lm2#L17583):**

```lm2
number\real\libbf\clz32(input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cutils.h:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=en#line-88)

Source: [cutils.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L87) · [cutils.h:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L88)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_94c0b73bb37c7b47"></a>
## `clz64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `uint64_t` | Unsigned word whose leading or trailing zero bits are counted. † |

**LMX result type:** `int`.

```c
static inline int clz64 ( uint64_t a )
```

WARNING: undefined if a = 0

**Native result:** `int`.

**Call shape [`clz64`](../number.lm2#L17600):**

```lm2
number\real\libbf\clz64(input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cutils.h:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=en#line-94)

Source: [cutils.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L93) · [cutils.h:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L94)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_aa932435fa2a5e51"></a>
## `ctz32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `uint` | Unsigned word whose leading or trailing zero bits are counted. † |

**LMX result type:** `int`.

```c
static inline int ctz32 ( unsigned int a )
```

WARNING: undefined if a = 0

**Native result:** `int`.

**Call shape [`ctz32`](../number.lm2#L17589):**

```lm2
number\real\libbf\ctz32(input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cutils.h:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=en#line-100)

Source: [cutils.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L99) · [cutils.h:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L100)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_94c5bffbfa030b78"></a>
## `ctz64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `uint64_t` | Unsigned word whose leading or trailing zero bits are counted. † |

**LMX result type:** `int`.

```c
static inline int ctz64 ( uint64_t a )
```

WARNING: undefined if a = 0

**Native result:** `int`.

**Call shape [`ctz64`](../number.lm2#L17606):**

```lm2
number\real\libbf\ctz64(input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cutils.h:106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=en#line-106)

Source: [cutils.h:105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L105) · [cutils.h:106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L106)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_daeafcb0e886021c"></a>
## `dbuf_error`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `@DynBuf` | Growable byte buffer and its allocation state. † |

**LMX result type:** `BOOL`.

```c
static inline BOOL dbuf_error ( DynBuf * s )
```

**Native result:** `BOOL`.

**Call shape [`dbuf_error`](../number.lm2#L17321):**

```lm2
number\real\libbf\dbuf_error(input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cutils.h:168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=en#line-168)

Source: [cutils.h:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L168)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_24734d37f4d63c22"></a>
## `dbuf_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `@DynBuf` | Growable byte buffer and its allocation state. † |

```c
void dbuf_free ( DynBuf * s )
```

**Native result:** `void`.

**Call shape [`dbuf_free`](../number.lm2#L17329):**

```lm2
number\real\libbf\dbuf_free(input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cutils.c:240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.c&lang=en#line-240)

Source: [cutils.h:167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L167)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_b6e8d4bacefbee34"></a>
## `dbuf_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `@DynBuf` | Growable byte buffer and its allocation state. † |

```c
void dbuf_init ( DynBuf * s )
```

**Native result:** `void`.

**Call shape [`dbuf_init`](../number.lm2#L17334):**

```lm2
number\real\libbf\dbuf_init(input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cutils.c:155](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.c&lang=en#line-155)

Source: [cutils.h:150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L150)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_37d4e8eb69b291fe"></a>
## `dbuf_init2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `@DynBuf` | Growable byte buffer and its allocation state. † |
| `opaque` | `@` | Application-defined context associated with this operation or object. † |
| `realloc_func` | `@DynBufReallocFunc` | Callback used to grow or release the dynamic byte buffer. † |

```c
void dbuf_init2 ( DynBuf * s , void * opaque , DynBufReallocFunc * realloc_func )
```

**Native result:** `void`.

**Call shape [`dbuf_init2`](../number.lm2#L16001):**

```lm2
number\real\libbf\dbuf_init2(input_s input_opaque input_realloc_func)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cutils.c:143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.c&lang=en#line-143)

Source: [cutils.h:151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L151)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_cc04122f1d3d5c9e"></a>
## `dbuf_printf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `@DynBuf` | Growable byte buffer and its allocation state. † |
| `fmt` | `const_char_ptr` | Format string describing the conversion of values to or from text. † |
| `varargs` | `[]lmx` | Array containing the additional typed arguments for this native call. † |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

```c
int __attribute__ ( ( format ( printf , 2 , 3 ) ) ) dbuf_printf ( DynBuf * s , const char * fmt , ... )
```

**Native result:** `int )`.

**Call form `dbuf_printf`:** variadic arguments require a finite typed specialization; result: unbalanced C declarator

**C implementation:** [cutils.c:215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.c&lang=en#line-215)

Source: [cutils.h:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L165)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_db5f88b4de481195"></a>
## `dbuf_put`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `@DynBuf` | Growable byte buffer and its allocation state. † |
| `data` | `const_uint8_t_ptr` | Source bytes appended to or written into the dynamic buffer. † |
| `len` | `size_t` | Number of source bytes to copy into the dynamic buffer. † |

**LMX result type:** `int`.

```c
int dbuf_put ( DynBuf * s , const uint8_t * data , size_t len )
```

**Native result:** `int`.

**Call shape [`dbuf_put`](../number.lm2#L15988):**

```lm2
number\real\libbf\dbuf_put(input_s input_data input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cutils.c:194](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.c&lang=en#line-194)

Source: [cutils.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L154)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_d587c69df2190991"></a>
## `dbuf_put_u16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `@DynBuf` | Growable byte buffer and its allocation state. † |
| `val` | `uint16_t` | Native integer or byte appended to the dynamic buffer. † |

**LMX result type:** `int`.

```c
static inline int dbuf_put_u16 ( DynBuf * s , uint16_t val )
```

**Native result:** `int`.

**Call shape [`dbuf_put_u16`](../number.lm2#L16042):**

```lm2
number\real\libbf\dbuf_put_u16(input_s input_val)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cutils.h:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=en#line-161)

Source: [cutils.h:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L161)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_9d21cf271e0c05b3"></a>
## `dbuf_put_u32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `@DynBuf` | Growable byte buffer and its allocation state. † |
| `val` | `uint32_t` | Native integer or byte appended to the dynamic buffer. † |

**LMX result type:** `int`.

```c
static inline int dbuf_put_u32 ( DynBuf * s , uint32_t val )
```

**Native result:** `int`.

**Call shape [`dbuf_put_u32`](../number.lm2#L16054):**

```lm2
number\real\libbf\dbuf_put_u32(input_s input_val)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cutils.h:157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=en#line-157)

Source: [cutils.h:157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L157)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_4db99230635cbedd"></a>
## `dbuf_putc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `@DynBuf` | Growable byte buffer and its allocation state. † |
| `c` | `uint8_t` | Native integer or byte appended to the dynamic buffer. † |

**LMX result type:** `int`.

```c
int dbuf_putc ( DynBuf * s , uint8_t c )
```

**Native result:** `int`.

**Call shape [`dbuf_putc`](../number.lm2#L16066):**

```lm2
number\real\libbf\dbuf_putc(input_s input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cutils.c:205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.c&lang=en#line-205)

Source: [cutils.h:155](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L155)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_f5a681b15b72a573"></a>
## `dbuf_putstr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `@DynBuf` | Growable byte buffer and its allocation state. † |
| `str` | `const_char_ptr` | Character data processed by this text operation. † |

**LMX result type:** `int`.

```c
int dbuf_putstr ( DynBuf * s , const char * str )
```

**Native result:** `int`.

**Call shape [`dbuf_putstr`](../number.lm2#L15974):**

```lm2
number\real\libbf\dbuf_putstr(input_s input_str)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cutils.c:210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.c&lang=en#line-210)

Source: [cutils.h:156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L156)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_ba894702a7d1b1cf"></a>
## `dbuf_realloc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `@DynBuf` | Growable byte buffer and its allocation state. † |
| `new_size` | `size_t` | Required dynamic-buffer capacity in bytes. † |

**LMX result type:** `int`.

```c
int dbuf_realloc ( DynBuf * s , size_t new_size )
```

return < 0 if error

**Native result:** `int`.

**Call shape [`dbuf_realloc`](../number.lm2#L16014):**

```lm2
number\real\libbf\dbuf_realloc(input_s input_new_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cutils.c:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.c&lang=en#line-161)

Source: [cutils.c:160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.c#L160) · [cutils.h:152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L152)

**Further reading:** [DevDocs: realloc (related C operation)](https://devdocs.io/c/memory/realloc) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_089d2c3ccf35cb00"></a>
## `dbuf_write`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `@DynBuf` | Growable byte buffer and its allocation state. † |
| `offset` | `size_t` | Byte offset in the destination dynamic buffer. † |
| `data` | `const_uint8_t_ptr` | Source bytes appended to or written into the dynamic buffer. † |
| `len` | `size_t` | Number of source bytes to copy into the dynamic buffer. † |

**LMX result type:** `int`.

```c
int dbuf_write ( DynBuf * s , size_t offset , const uint8_t * data , size_t len )
```

**Native result:** `int`.

**Call shape [`dbuf_write`](../number.lm2#L16030):**

```lm2
number\real\libbf\dbuf_write(input_s input_offset input_data input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cutils.c:182](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.c&lang=en#line-182)

Source: [cutils.h:153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L153)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_b2b9719a77e881b7"></a>
## `get_u16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tab` | `const_uint8_t_ptr` | Input byte storage from which the native-width integer is loaded. † |

**LMX result type:** `uint32_t`.

```c
static inline uint32_t get_u16 ( const uint8_t * tab )
```

**Native result:** `uint32_t`.

**Call shape [`get_u16`](../number.lm2#L15829):**

```lm2
number\real\libbf\get_u16(input_tab)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cutils.h:129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=en#line-129)

Source: [cutils.h:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L129)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_a1bf1a3f0c71b441"></a>
## `get_u32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tab` | `const_uint8_t_ptr` | Input byte storage from which the native-width integer is loaded. † |

**LMX result type:** `uint32_t`.

```c
static inline uint32_t get_u32 ( const uint8_t * tab )
```

**Native result:** `uint32_t`.

**Call shape [`get_u32`](../number.lm2#L15834):**

```lm2
number\real\libbf\get_u32(input_tab)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cutils.h:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=en#line-119)

Source: [cutils.h:119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L119)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_e2197016912d4fff"></a>
## `max_int`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `int` | Integer operand used to select the maximum or minimum. † |
| `b` | `int` | Integer operand used to select the maximum or minimum. † |

**LMX result type:** `int`.

```c
static inline int max_int ( int a , int b )
```

**Native result:** `int`.

**Call shape [`max_int`](../number.lm2#L15846):**

```lm2
number\real\libbf\max_int(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cutils.h:61](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=en#line-61)

Source: [cutils.h:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L61)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_5b4d32ac5267f622"></a>
## `min_int`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `int` | Integer operand used to select the maximum or minimum. † |
| `b` | `int` | Integer operand used to select the maximum or minimum. † |

**LMX result type:** `int`.

```c
static inline int min_int ( int a , int b )
```

**Native result:** `int`.

**Call shape [`min_int`](../number.lm2#L15852):**

```lm2
number\real\libbf\min_int(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cutils.h:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=en#line-69)

Source: [cutils.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L69)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_8312182933c41b88"></a>
## `mp_add`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `res` | `@limb_t` | Output n-limb sum of op1, op2 and the incoming carry; the final carry is returned separately. † |
| `op1` | `@const_limb_t` | Input n-limb unsigned addend, stored from the least significant limb upwards. † |
| `op2` | `@const_limb_t` | Input n-limb unsigned addend, stored from the least significant limb upwards. † |
| `n` | `limb_t` | Number of machine-word limbs in the operand array. † |
| `carry` | `limb_t` | Incoming carry added to the least significant limb of the sum. † |

**LMX result type:** `limb_t`.

```c
limb_t mp_add ( limb_t * res , const limb_t * op1 , const limb_t * op2 , limb_t n , limb_t carry )
```

**Native result:** `limb_t`.

**Call shape [`mp_add`](../number.lm2#L17188):**

```lm2
number\real\libbf\mp_add(input_res input_op1 input_op2 input_n input_carry)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [libbf.c:1042](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-1042)

Source: [libbf.h:393](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L393)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_f6eec8629a9d1111"></a>
## `mp_add_ui`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tab` | `@limb_t` | Multi-limb integer updated in place by adding the single-word value b. † |
| `b` | `limb_t` | Single-word unsigned addend propagated through the limb array. † |
| `n` | `size_t` | Number of machine-word limbs in the operand array. † |

**LMX result type:** `limb_t`.

```c
limb_t mp_add_ui ( limb_t * tab , limb_t b , size_t n )
```

**Native result:** `limb_t`.

**Call shape [`mp_add_ui`](../number.lm2#L17170):**

```lm2
number\real\libbf\mp_add_ui(input_tab input_b input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [libbf.c:1060](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-1060)

Source: [libbf.h:395](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L395)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_cdfa10d0667a4a68"></a>
## `mp_mul`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `@bf_context_t` | LibBF arithmetic context providing allocation and shared arithmetic state. † |
| `result` | `@limb_t` | Output product storage for op1_size + op2_size machine-word limbs. † |
| `op1` | `@const_limb_t` | Input multi-limb unsigned factor, with its length supplied by the corresponding op1_size or op2_size. † |
| `op1_size` | `limb_t` | Length or extent of the data referenced by `op1`. † |
| `op2` | `@const_limb_t` | Input multi-limb unsigned factor, with its length supplied by the corresponding op1_size or op2_size. † |
| `op2_size` | `limb_t` | Length or extent of the data referenced by `op2`. † |

**LMX result type:** `int`.

```c
int mp_mul ( bf_context_t * s , limb_t * result , const limb_t * op1 , limb_t op1_size , const limb_t * op2 , limb_t op2_size )
```

XXX: change API so that result can be allocated

**Native result:** `int`.

**Call shape [`mp_mul`](../number.lm2#L16166):**

```lm2
number\real\libbf\mp_mul(input_s input_result input_op1 input_op1_size input_op2 input_op2_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [libbf.c:1194](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-1194)

Source: [libbf.c:1193](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L1193) · [libbf.h:390](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L390)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_5bbfe1a319d1ffab"></a>
## `mp_print_str`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `const_char_ptr` | Character data processed by this text operation. † |
| `tab` | `@const_limb_t` | Input multi-limb integer to print in hexadecimal, with low-order limbs first in memory. † |
| `n` | `limb_t` | Number of machine-word limbs in the operand array. † |

```c
void mp_print_str ( const char * str , const limb_t * tab , limb_t n )
```

the following functions are exported for testing only.

**Native result:** `void`.

**Call shape [`mp_print_str`](../number.lm2#L15947):**

```lm2
number\real\libbf\mp_print_str(input_str input_tab input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [libbf.c:703](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-703)

Source: [libbf.h:381](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L381) · [libbf.h:382](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L382)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_e648f88c0ca0576a"></a>
## `mp_recip`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `@bf_context_t` | LibBF arithmetic context providing allocation and shared arithmetic state. † |
| `tabr` | `@limb_t` | Output n+1-limb scaled reciprocal approximation used by the multi-precision division algorithm. † |
| `taba` | `@const_limb_t` | Normalized n-limb divisor whose most significant limb is at least half the limb radix. † |
| `n` | `limb_t` | Number of machine-word limbs in the operand array. † |

**LMX result type:** `int`.

```c
int mp_recip ( bf_context_t * s , limb_t * tabr , const limb_t * taba , limb_t n )
```

compute r=B^(2*n)/a such as a*r < B^(2*n) < a*r + 2 with n >= 1. 'a' has n limbs with a[n-1] >= B/2 and 'r' has n+1 limbs with r[n] = 1.

See Modern Computer Arithmetic by Richard P. Brent and Paul
Zimmermann, algorithm 3.5

**Native result:** `int`.

**Call shape [`mp_recip`](../number.lm2#L16145):**

```lm2
number\real\libbf\mp_recip(input_s input_tabr input_taba input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [libbf.c:1367](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-1367)

Source: [libbf.c:1362](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L1362) · [libbf.h:397](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L397)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_f9f1ec93d6bc034e"></a>
## `mp_sqrtrem`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `@bf_context_t` | LibBF arithmetic context providing allocation and shared arithmetic state. † |
| `tabs` | `@limb_t` | Output n-limb integer square root, floor(sqrt(a)). † |
| `taba` | `@limb_t` | Normalized 2n-limb input integer, overwritten with workspace and the low n limbs of the remainder a − floor(sqrt(a))². † |
| `n` | `limb_t` | Number of root limbs; the input contains twice this many limbs and n must be at least one. † |

**LMX result type:** `int`.

```c
int mp_sqrtrem ( bf_context_t * s , limb_t * tabs , limb_t * taba , limb_t n )
```

Algorithm from the article "Karatsuba Square Root" by Paul Zimmermann and inspirated from its GMP implementation

**Native result:** `int`.

**Call shape [`mp_sqrtrem`](../number.lm2#L16183):**

```lm2
number\real\libbf\mp_sqrtrem(input_s input_tabs input_taba input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [libbf.c:2069](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-2069)

Source: [libbf.c:2067](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L2067) · [libbf.h:396](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L396)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Nth root](https://en.wikipedia.org/wiki/Nth_root) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_4700be90f5073a78"></a>
## `pstrcat`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buf` | `@char` | Destination string buffer for bounded copy or concatenation. † |
| `buf_size` | `int` | Length or extent of the data referenced by `buf`. † |
| `s` | `const_char_ptr` | Zero-terminated string appended to the destination. † |

**LMX result type:** `@char`.

```c
char * pstrcat ( char * buf , int buf_size , const char * s )
```

strcat and truncate.

**Native result:** `char *`.

**Call shape [`pstrcat`](../number.lm2#L17055):**

```lm2
number\real\libbf\pstrcat(input_buf input_buf_size input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cutils.c:48](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.c&lang=en#line-48)

Source: [cutils.c:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.c#L47) · [cutils.h:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L58)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_4b70cc672378faa6"></a>
## `pstrcpy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buf` | `@char` | Destination string buffer for bounded copy or concatenation. † |
| `buf_size` | `int` | Length or extent of the data referenced by `buf`. † |
| `str` | `const_char_ptr` | Character data processed by this text operation. † |

```c
void pstrcpy ( char * buf , int buf_size , const char * str )
```

**Native result:** `void`.

**Call shape [`pstrcpy`](../number.lm2#L17067):**

```lm2
number\real\libbf\pstrcpy(input_buf input_buf_size input_str)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cutils.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.c&lang=en#line-30)

Source: [cutils.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L57)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_1de74354ee1a02fa"></a>
## `put_u16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tab` | `@uint8_t` | Output byte storage for the native-width integer. † |
| `val` | `uint16_t` | Integer value written into the byte storage. † |

```c
static inline void put_u16 ( uint8_t * tab , uint16_t val )
```

**Native result:** `void`.

**Call shape [`put_u16`](../number.lm2#L17282):**

```lm2
number\real\libbf\put_u16(input_tab input_val)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cutils.h:134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=en#line-134)

Source: [cutils.h:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L134)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_f06e09c4c96a910f"></a>
## `put_u32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tab` | `@uint8_t` | Output byte storage for the native-width integer. † |
| `val` | `uint32_t` | Integer value written into the byte storage. † |

```c
static inline void put_u32 ( uint8_t * tab , uint32_t val )
```

**Native result:** `void`.

**Call shape [`put_u32`](../number.lm2#L17293):**

```lm2
number\real\libbf\put_u32(input_tab input_val)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [cutils.h:124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=en#line-124)

Source: [cutils.h:124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L124)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_e4216f6ad082ba4b"></a>
## `strstart`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `const_char_ptr` | Character data processed by this text operation. † |
| `val` | `const_char_ptr` | Prefix string to test against the input string. † |
| `ptr` | `const_char_ptr_ptr` | Destination for a pointer just past the matched prefix. † |

**LMX result type:** `int`.

```c
int strstart ( const char * str , const char * val , const char * * ptr )
```

**Native result:** `int`.

**Call shape [`strstart`](../number.lm2#L15909):**

```lm2
number\real\libbf\strstart(input_str input_val input_ptr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cutils.c:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.c&lang=en#line-57)

Source: [cutils.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L59)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_d828f607eb066697"></a>
## `unicode_from_utf8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `const_uint8_t_ptr` | Input UTF-8 byte sequence containing the next code point. † |
| `max_len` | `int` | Maximum readable input byte count. † |
| `pp` | `const_uint8_t_ptr_ptr` | Destination for the input pointer advanced past the decoded code point. † |

**LMX result type:** `int`.

```c
int unicode_from_utf8 ( const uint8_t * p , int max_len , const uint8_t * * pp )
```

return -1 if error. *pp is not updated in this case. max_len must be >= 1.

**Native result:** `int`.

**Call shape [`unicode_from_utf8`](../number.lm2#L15962):**

```lm2
number\real\libbf\unicode_from_utf8(input_p input_max_len input_pp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cutils.c:104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.c&lang=en#line-104)

Source: [cutils.c:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.c#L102) · [cutils.h:176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L176)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_d7e23a9e8940c7b4"></a>
## `unicode_to_utf8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buf` | `@uint8_t` | Output bytes for the encoded Unicode code point. † |
| `c` | `uint` | Unicode code point to encode as UTF-8. † |

**LMX result type:** `int`.

```c
int unicode_to_utf8 ( uint8_t * buf , unsigned int c )
```

Note: at most 21 bits are encoded. At most UTF8_CHAR_LEN_MAX bytes are output.

**Native result:** `int`.

**Call shape [`unicode_to_utf8`](../number.lm2#L17271):**

```lm2
number\real\libbf\unicode_to_utf8(input_buf input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [cutils.c:75](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.c&lang=en#line-75)

Source: [cutils.c:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.c#L73) · [cutils.h:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L175)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)
