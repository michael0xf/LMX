# numeric_extra:libbf — method reference

Pinned source version: `2025-06-03`. License: MIT.

<a id="example"></a>
## LMX example · `bf_cmp`

Create two values in the same LibBF context and set them to 2 and 3. Are they in increasing order?

```lm2
AscendingPair:
    const: @number\real\libbf\bf_t: first
    const: @number\real\libbf\bf_t: second
    return: int
    run:
        int: order := number\real\libbf\cmp(first second)
        return: order < 0
```

The comparison returns −1, so the first value is smaller.

[`bf_cmp`](#method-capi_da0b7b16007e4fd2)

## Practical examples

- [Preserving a tiny increment](#scenario-more_science_retain_tiny_increment)

## Function examples

[`bf_get_fft_size`](#worked-capi_191ddf7f12270312) · [`bf_is_nan`](#worked-capi_b7b6b7def5381422) · [`bf_resize`](#worked-capi_0817dbcfc406c738) · [`bfdec_get_int32`](#worked-capi_bbefd6dc01cb1250)

[`bfdec_neg`](#worked-capi_ec0d3338f87c168e) · [`clz32`](#worked-capi_a78e57fb2a55e230)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_d2d973366e726240"></a>
## `bf_acos`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@bf_t` | Arbitrary-precision binary floating-point value. † |
| `a` | `const: @bf_t` | Arbitrary-precision binary floating-point value. † |
| `prec` | `limb_t` | Requested arithmetic precision for the operation. † |
| `flags` | `bf_flags_t` | Rounding mode and exponent-range/representation controls encoded in bf_flags_t. † |

**LMX result type:** `int`.

```c
int bf_acos ( bf_t * r , const bf_t * a , limb_t prec , bf_flags_t flags )
```

**Native result:** `int`.

**Call shape [`bf_acos`](../number.lm2#L16654):**

```lm2
number\real\libbf\acos(input_r input_a input_prec input_flags)
```

**C implementation:** [libbf.c:5298](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-5298)

Source: [libbf.h:414](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-414) · [LMX adapter: number.lm2:16643](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16643)

**Further reading:** [DevDocs: acos (related C operation)](https://devdocs.io/c/numeric/math/acos) · [Wikipedia: Inverse trigonometric functions](https://en.wikipedia.org/wiki/Inverse_trigonometric_functions) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_40fbf3b4bdad0bea"></a>
## `bf_add`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@bf_t` | Arbitrary-precision binary floating-point value. † |
| `a` | `const: @bf_t` | Arbitrary-precision binary floating-point value. † |
| `b` | `const: @bf_t` | Arbitrary-precision binary floating-point value. † |
| `prec` | `limb_t` | Requested arithmetic precision for the operation. † |
| `flags` | `bf_flags_t` | Rounding mode and exponent-range/representation controls encoded in bf_flags_t. † |

**LMX result type:** `int`.

```c
int bf_add ( bf_t * r , const bf_t * a , const bf_t * b , limb_t prec , bf_flags_t flags )
```

**Native result:** `int`.

**Call shape [`bf_add`](../number.lm2#L16788):**

```lm2
number\real\libbf\add(input_r input_a input_b input_prec input_flags)
```

**C implementation:** [libbf.c:2225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-2225)

Source: [libbf.h:282](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-282) · [LMX adapter: number.lm2:16775](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16775)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

<a id="scenario-more_science_retain_tiny_increment"></a>
**Preserving a tiny increment**

At 256-bit precision, compute (1+2⁻¹⁰⁰)−1. The increment is too small to survive addition to 1 in ordinary binary64.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/extensions/numeric_extra_libbf.lm2"

RetainTinyIncrement:
    return: int
    run:
        number\real\libbf\bf_context_t: context
        number\real\libbf\bf_t: one
        number\real\libbf\bf_t: epsilon
        number\real\libbf\bf_t: sum
        number\real\libbf\bf_t: difference
        number\real\context_init(@context LibBfNative\reallocator() 0)
        number\real\init(@context @one)
        number\real\init(@context @epsilon)
        number\real\init(@context @sum)
        number\real\init(@context @difference)
        Standard\assert(number\real\set_ui(@one 1) = 0 && number\real\set_ui(@epsilon 1) = 0)
        Standard\assert(number\real\mul_2exp(@epsilon, -100, 256, LibBfNative\roundToNearest()) = 0)
        Standard\assert(number\real\add(@sum @one @epsilon 256 LibBfNative\roundToNearest()) = 0)
        Standard\assert(number\real\sub(@difference @sum @one 256 LibBfNative\roundToNearest()) = 0)
        Standard\assert(! number\real\is_zero(@difference) && number\real\cmp_eq(@difference @epsilon))
        number\real\delete(@difference)
        number\real\delete(@sum)
        number\real\delete(@epsilon)
        number\real\delete(@one)
        number\real\context_end(@context)
        Standard\puts("256-bit real: (1 + 2^-100) - 1 = 2^-100")
        return: 0
```

LibBF returns a nonzero value exactly equal to 2⁻¹⁰⁰. Check operation statuses, then delete the numbers and their allocation context.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_retain_tiny_increment.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_retain_tiny_increment.lm3&lang=en&ref=main#line-1)


<a id="method-capi_11151dd089183532"></a>
## `bf_add_si`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@bf_t` | Arbitrary-precision binary floating-point value. † |
| `a` | `const: @bf_t` | Arbitrary-precision binary floating-point value. † |
| `b1` | `int64_t` | Native integer addend or multiplier of the arbitrary-precision operand. † |
| `prec` | `limb_t` | Requested arithmetic precision for the operation. † |
| `flags` | `bf_flags_t` | Rounding mode and exponent-range/representation controls encoded in bf_flags_t. † |

**LMX result type:** `int`.

```c
int bf_add_si ( bf_t * r , const bf_t * a , int64_t b1 , limb_t prec , bf_flags_t flags )
```

**Native result:** `int`.

**Call shape [`bf_add_si`](../number.lm2#L16629):**

```lm2
number\real\libbf\add_si(input_r input_a input_b1 input_prec input_flags)
```

**C implementation:** [libbf.c:2267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-2267)

Source: [libbf.h:284](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-284) · [LMX adapter: number.lm2:16616](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16616)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_4f5d4530d6164277"></a>
## `bf_asin`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@bf_t` | Arbitrary-precision binary floating-point value. † |
| `a` | `const: @bf_t` | Arbitrary-precision binary floating-point value. † |
| `prec` | `limb_t` | Requested arithmetic precision for the operation. † |
| `flags` | `bf_flags_t` | Rounding mode and exponent-range/representation controls encoded in bf_flags_t. † |

**LMX result type:** `int`.

```c
int bf_asin ( bf_t * r , const bf_t * a , limb_t prec , bf_flags_t flags )
```

**Native result:** `int`.

**Call shape [`bf_asin`](../number.lm2#L16662):**

```lm2
number\real\libbf\asin(input_r input_a input_prec input_flags)
```

**C implementation:** [libbf.c:5257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-5257)

Source: [libbf.h:413](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-413) · [LMX adapter: number.lm2:16643](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16643)

**Further reading:** [DevDocs: asin (related C operation)](https://devdocs.io/c/numeric/math/asin) · [Wikipedia: Inverse trigonometric functions](https://en.wikipedia.org/wiki/Inverse_trigonometric_functions) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_222a546fd2c86a66"></a>
## `bf_atan`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@bf_t` | Arbitrary-precision binary floating-point value. † |
| `a` | `const: @bf_t` | Arbitrary-precision binary floating-point value. † |
| `prec` | `limb_t` | Requested arithmetic precision for the operation. † |
| `flags` | `bf_flags_t` | Rounding mode and exponent-range/representation controls encoded in bf_flags_t. † |

**LMX result type:** `int`.

```c
int bf_atan ( bf_t * r , const bf_t * a , limb_t prec , bf_flags_t flags )
```

**Native result:** `int`.

**Call shape [`bf_atan`](../number.lm2#L16670):**

```lm2
number\real\libbf\atan(input_r input_a input_prec input_flags)
```

**C implementation:** [libbf.c:5136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-5136)

Source: [libbf.h:410](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-410) · [LMX adapter: number.lm2:16643](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16643)

**Further reading:** [DevDocs: atan (related C operation)](https://devdocs.io/c/numeric/math/atan) · [Wikipedia: Inverse trigonometric functions](https://en.wikipedia.org/wiki/Inverse_trigonometric_functions) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_c922f0bed533db98"></a>
## `bf_atan2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@bf_t` | Arbitrary-precision binary floating-point value. † |
| `y` | `const: @bf_t` | Arbitrary-precision binary floating-point value. † |
| `x` | `const: @bf_t` | Arbitrary-precision binary floating-point value. † |
| `prec` | `limb_t` | Requested arithmetic precision for the operation. † |
| `flags` | `bf_flags_t` | Rounding mode and exponent-range/representation controls encoded in bf_flags_t. † |

**LMX result type:** `int`.

```c
int bf_atan2 ( bf_t * r , const bf_t * y , const bf_t * x , limb_t prec , bf_flags_t flags )
```

**Native result:** `int`.

**Call shape [`bf_atan2`](../number.lm2#L16850):**

```lm2
number\real\libbf\atan2(input_r input_y input_x input_prec input_flags)
```

**C implementation:** [libbf.c:5220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-5220)

Source: [libbf.h:411](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-411) · [LMX adapter: number.lm2:16837](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16837)

**Further reading:** [DevDocs: atan2 (related C operation)](https://devdocs.io/c/numeric/math/atan2) · [Wikipedia: Inverse trigonometric functions](https://en.wikipedia.org/wiki/Inverse_trigonometric_functions) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_9f888009c89e55f5"></a>
## `bf_atof`

return the exponent separately

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@bf_t` | Arbitrary-precision binary floating-point value. † |
| `str` | `const: @char` | Character data processed by this text operation. † |
| `pnext` | `const: @@char` | Destination for the first character not consumed while parsing the number. † |
| `radix` | `int` | Numeral-system base used for numeric conversion. † |
| `prec` | `limb_t` | Requested arithmetic precision for the operation. † |
| `flags` | `bf_flags_t` | Parsing options together with rounding and exponent-range controls; BF_ATOF options govern prefixes and special values. † |

**LMX result type:** `int`.

```c
int bf_atof ( bf_t * a , const char * str , const char * * pnext , int radix , limb_t prec , bf_flags_t flags )
```

**Native result:** `int`.

**Call shape [`bf_atof`](../number.lm2#L16432):**

```lm2
number\real\libbf\atof(input_a input_str input_pnext input_radix input_prec input_flags)
```

**C implementation:** [libbf.c:3164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-3164)

Source: [libbf.h:315](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-315) · [LMX adapter: number.lm2:16415](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16415) · [libbf.h:318](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-318) · [LMX adapter: number.lm2:16415](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16415)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_9b76c8a8c91e5e13"></a>
## `bf_atof2`

this version accepts prec = BF_PREC_INF and returns the radix exponent

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@bf_t` | Arbitrary-precision binary floating-point value. † |
| `pexponent` | `@slimb_t` | Destination for the radix exponent returned separately from the significand. † |
| `str` | `const: @char` | Character data processed by this text operation. † |
| `pnext` | `const: @@char` | Destination for the first character not consumed while parsing the number. † |
| `radix` | `int` | Numeral-system base used for numeric conversion. † |
| `prec` | `limb_t` | Requested arithmetic precision for the operation. † |
| `flags` | `bf_flags_t` | Parsing options together with rounding and exponent-range controls; BF_ATOF options govern prefixes and special values. † |

**LMX result type:** `int`.

```c
int bf_atof2 ( bf_t * r , slimb_t * pexponent , const char * str , const char * * pnext , int radix , limb_t prec , bf_flags_t flags )
```

**Native result:** `int`.

**Call shape [`bf_atof2`](../number.lm2#L16929):**

```lm2
number\real\libbf\atof2(input_r input_pexponent input_str input_pnext input_radix input_prec input_flags)
```

<details>
<summary>Details from the library documentation</summary>

Return (status, n, exp). 'status' is the floating point status. 'n'
is the parsed number.

If (flags & BF_ATOF_EXPONENT) and if the radix is not a power of
two, the parsed number is equal to r *
(*pexponent)^radix. Otherwise *pexponent = 0.

</details>

**C implementation:** [libbf.c:3156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-3156)

Source: [libbf.c:3148](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-3148) · [libbf.h:320](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-320) · [LMX adapter: number.lm2:16910](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16910) · [libbf.h:322](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-322) · [LMX adapter: number.lm2:16910](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16910)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_1f94194f44ff425d"></a>
## `bf_can_round`

XXX: check the case where the exponent would be incremented by the rounding

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @bf_t` | Arbitrary-precision binary floating-point value. † |
| `prec` | `slimb_t` | Requested arithmetic precision for the operation. † |
| `rnd_mode` | `bf_rnd_t` | Rounding mode for the numeric result. † |
| `k` | `slimb_t` | Accuracy exponent bounding the unknown exact value by \|exact − a\| ≤ 2^(EXP(a) − k). † |

**LMX result type:** `int`.

```c
int bf_can_round ( const bf_t * a , slimb_t prec , bf_rnd_t rnd_mode , slimb_t k )
```

**Native result:** `int`.

**Call shape [`bf_can_round`](../number.lm2#L17315):**

```lm2
number\real\libbf\can_round(input_a input_prec input_rnd_mode input_k)
```

**C implementation:** [libbf.c:649](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-649)

Source: [libbf.c:647](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-647) · [libbf.h:387](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-387) · [LMX adapter: number.lm2:17303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17303)

**Further reading:** [DevDocs: round (related C operation)](https://devdocs.io/c/numeric/math/round) · [Wikipedia: Rounding](https://en.wikipedia.org/wiki/Rounding) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_47bbd9dc90a56774"></a>
## `bf_clear_cache`

free memory allocated for the bf cache data

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `@bf_context_t` | LibBF arithmetic context providing allocation and shared arithmetic state. † |

```c
void bf_clear_cache ( bf_context_t * s )
```

**Native result:** `void`.

**Call shape [`bf_clear_cache`](../number.lm2#L17563):**

```lm2
number\real\libbf\clear_cache(input_s)
```

**C implementation:** [libbf.c:4203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-4203)

Source: [libbf.h:197](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-197) · [LMX adapter: number.lm2:17558](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17558) · [libbf.h:198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-198) · [LMX adapter: number.lm2:17558](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17558)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_da0b7b16007e4fd2"></a>
## `bf_cmp`

Standard floating point comparison: return 2 if one of the operands is NaN (unordered) or -1, 0, 1 depending on the ordering assuming -0 == +0

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @bf_t` | Arbitrary-precision binary floating-point value. † |
| `b` | `const: @bf_t` | Arbitrary-precision binary floating-point value. † |

**LMX result type:** `int`.

```c
int bf_cmp ( const bf_t * a , const bf_t * b )
```

**Native result:** `int`.

**Call shape [`bf_cmp`](../number.lm2#L17670):**

```lm2
number\real\libbf\cmp(input_a input_b)
```

**C implementation:** [libbf.c:806](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-806)

Source: [libbf.c:803](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-803) · [libbf.h:266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-266) · [LMX adapter: number.lm2:17661](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17661)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_72d483ccc0f6925a"></a>
## `bf_cmp_eq`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @bf_t` | Arbitrary-precision binary floating-point value. † |
| `b` | `const: @bf_t` | Arbitrary-precision binary floating-point value. † |

**LMX result type:** `int`.

```c
static inline int bf_cmp_eq ( const bf_t * a , const bf_t * b )
```

**Native result:** `int`.

**Call shape [`bf_cmp_eq`](../number.lm2#L17676):**

```lm2
number\real\libbf\cmp_eq(input_a input_b)
```

**Implementation in header:** [libbf.h:267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-267) · [LMX adapter: number.lm2:17661](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17661)

Source: [libbf.h:267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-267) · [LMX adapter: number.lm2:17661](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17661)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_6e56743d98b2dc2f"></a>
## `bf_cmp_full`

Full order: -0 < 0, NaN == NaN and NaN is larger than all other numbers

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @bf_t` | Arbitrary-precision binary floating-point value. † |
| `b` | `const: @bf_t` | Arbitrary-precision binary floating-point value. † |

**LMX result type:** `int`.

```c
int bf_cmp_full ( const bf_t * a , const bf_t * b )
```

**Native result:** `int`.

**Call shape [`bf_cmp_full`](../number.lm2#L17683):**

```lm2
number\real\libbf\cmp_full(input_a input_b)
```

**C implementation:** [libbf.c:782](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-782)

Source: [libbf.c:781](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-781) · [libbf.h:265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-265) · [LMX adapter: number.lm2:17661](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17661)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_e0ed8d93d89cac66"></a>
## `bf_cmp_le`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @bf_t` | Arbitrary-precision binary floating-point value. † |
| `b` | `const: @bf_t` | Arbitrary-precision binary floating-point value. † |

**LMX result type:** `int`.

```c
static inline int bf_cmp_le ( const bf_t * a , const bf_t * b )
```

**Native result:** `int`.

**Call shape [`bf_cmp_le`](../number.lm2#L17689):**

```lm2
number\real\libbf\cmp_le(input_a input_b)
```

**Implementation in header:** [libbf.h:272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-272) · [LMX adapter: number.lm2:17661](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17661)

Source: [libbf.h:272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-272) · [LMX adapter: number.lm2:17661](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17661)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_18388a5dd92e3c90"></a>
## `bf_cmp_lt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @bf_t` | Arbitrary-precision binary floating-point value. † |
| `b` | `const: @bf_t` | Arbitrary-precision binary floating-point value. † |

**LMX result type:** `int`.

```c
static inline int bf_cmp_lt ( const bf_t * a , const bf_t * b )
```

**Native result:** `int`.

**Call shape [`bf_cmp_lt`](../number.lm2#L17695):**

```lm2
number\real\libbf\cmp_lt(input_a input_b)
```

**Implementation in header:** [libbf.h:277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-277) · [LMX adapter: number.lm2:17661](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17661)

Source: [libbf.h:277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-277) · [LMX adapter: number.lm2:17661](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17661)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_d932f4d8cc7c673e"></a>
## `bf_cmpu`

compare the absolute value of 'a' and 'b'. Return < 0 if a < b, 0 if a = b and > 0 otherwise.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @bf_t` | Arbitrary-precision binary floating-point value. † |
| `b` | `const: @bf_t` | Arbitrary-precision binary floating-point value. † |

**LMX result type:** `int`.

```c
int bf_cmpu ( const bf_t * a , const bf_t * b )
```

**Native result:** `int`.

**Call shape [`bf_cmpu`](../number.lm2#L17702):**

```lm2
number\real\libbf\cmpu(input_a input_b)
```

**C implementation:** [libbf.c:756](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-756)

Source: [libbf.c:754](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-754) · [libbf.h:264](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-264) · [LMX adapter: number.lm2:17661](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17661)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_276b1f570ec2f057"></a>
## `bf_const_log2`

transcendental functions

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

**Native result:** `int`.

**Call shape [`bf_const_log2`](../number.lm2#L16514):**

```lm2
number\real\libbf\const_log2(input_T input_prec input_flags)
```

**C implementation:** [libbf.c:4184](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-4184)

Source: [libbf.h:400](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-400) · [LMX adapter: number.lm2:16504](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16504) · [libbf.h:401](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-401) · [LMX adapter: number.lm2:16504](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16504)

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

**Call shape [`bf_const_pi`](../number.lm2#L16521):**

```lm2
number\real\libbf\const_pi(input_T input_prec input_flags)
```

**C implementation:** [libbf.c:4198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-4198)

Source: [libbf.h:402](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-402) · [LMX adapter: number.lm2:16504](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16504)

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

**Call shape [`bf_context_end`](../number.lm2#L17568):**

```lm2
number\real\libbf\context_end(input_s)
```

**C implementation:** [libbf.c:197](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-197)

Source: [libbf.h:196](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-196) · [LMX adapter: number.lm2:17558](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17558)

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

**Call shape [`bf_context_init`](../number.lm2#L16314):**

```lm2
number\real\libbf\context_init(input_s input_realloc_func input_realloc_opaque)
```

**C implementation:** [libbf.c:189](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-189)

Source: [libbf.h:194](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-194) · [LMX adapter: number.lm2:16305](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16305)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_2c50a2d45866896e"></a>
## `bf_cos`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@bf_t` | Arbitrary-precision binary floating-point value. † |
| `a` | `const: @bf_t` | Arbitrary-precision binary floating-point value. † |
| `prec` | `limb_t` | Requested arithmetic precision for the operation. † |
| `flags` | `bf_flags_t` | Rounding mode and exponent-range/representation controls encoded in bf_flags_t. † |

**LMX result type:** `int`.

```c
int bf_cos ( bf_t * r , const bf_t * a , limb_t prec , bf_flags_t flags )
```

**Native result:** `int`.

**Call shape [`bf_cos`](../number.lm2#L16678):**

```lm2
number\real\libbf\cos(input_r input_a input_prec input_flags)
```

**C implementation:** [libbf.c:4940](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-4940)

Source: [libbf.h:407](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-407) · [LMX adapter: number.lm2:16643](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16643)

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

**Call shape [`bf_delete`](../number.lm2#L17577):**

```lm2
number\real\libbf\delete(input_r)
```

**Implementation in header:** [libbf.h:220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-220) · [LMX adapter: number.lm2:17573](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17573)

Source: [libbf.h:220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-220) · [LMX adapter: number.lm2:17573](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17573)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_b8f10be2d77b158a"></a>
## `bf_div`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@bf_t` | Arbitrary-precision binary floating-point value. † |
| `a` | `const: @bf_t` | Arbitrary-precision binary floating-point value. † |
| `b` | `const: @bf_t` | Arbitrary-precision binary floating-point value. † |
| `prec` | `limb_t` | Requested arithmetic precision for the operation. † |
| `flags` | `bf_flags_t` | Rounding mode and exponent-range/representation controls encoded in bf_flags_t. † |

**LMX result type:** `int`.

```c
int bf_div ( bf_t * r , const bf_t * a , const bf_t * b , limb_t prec , bf_flags_t flags )
```

**Native result:** `int`.

**Call shape [`bf_div`](../number.lm2#L16797):**

```lm2
number\real\libbf\div(input_r input_a input_b input_prec input_flags)
```

**C implementation:** [libbf.c:2237](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-2237)

Source: [libbf.h:290](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-290) · [LMX adapter: number.lm2:16775](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16775)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_1035c68376448cbb"></a>
## `bf_divrem`

division and remainder.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `q` | `@bf_t` | Arbitrary-precision binary floating-point value. † |
| `r` | `@bf_t` | Arbitrary-precision binary floating-point value. † |
| `a` | `const: @bf_t` | Arbitrary-precision binary floating-point value. † |
| `b` | `const: @bf_t` | Arbitrary-precision binary floating-point value. † |
| `prec` | `limb_t` | Requested arithmetic precision for the operation. † |
| `flags` | `bf_flags_t` | Rounding mode and exponent-range/representation controls encoded in bf_flags_t. † |
| `rnd_mode` | `int` | Rounding mode for the numeric result. † |

**LMX result type:** `int`.

```c
int bf_divrem ( bf_t * q , bf_t * r , const bf_t * a , const bf_t * b , limb_t prec , bf_flags_t flags , int rnd_mode )
```

**Native result:** `int`.

**Call shape [`bf_divrem`](../number.lm2#L16588):**

```lm2
number\real\libbf\divrem(input_q input_r input_a input_b input_prec input_flags input_rnd_mode)
```

<details>
<summary>Details from the library documentation</summary>

rnd_mode is the rounding mode for the quotient. The additional
rounding mode BF_RND_EUCLIDIAN is supported.

'q' is an integer. 'r' is rounded with prec and flags (prec can be
BF_PREC_INF).

</details>

**C implementation:** [libbf.c:1751](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-1751)

Source: [libbf.c:1743](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-1743) · [libbf.h:292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-292) · [LMX adapter: number.lm2:16570](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16570)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_9bf952830b155e9c"></a>
## `bf_exp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@bf_t` | Arbitrary-precision binary floating-point value. † |
| `a` | `const: @bf_t` | Arbitrary-precision binary floating-point value. † |
| `prec` | `limb_t` | Requested arithmetic precision for the operation. † |
| `flags` | `bf_flags_t` | Rounding mode and exponent-range/representation controls encoded in bf_flags_t. † |

**LMX result type:** `int`.

```c
int bf_exp ( bf_t * r , const bf_t * a , limb_t prec , bf_flags_t flags )
```

**Native result:** `int`.

**Call shape [`bf_exp`](../number.lm2#L16686):**

```lm2
number\real\libbf\exp(input_r input_a input_prec input_flags)
```

**C implementation:** [libbf.c:4397](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-4397)

Source: [libbf.h:403](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-403) · [LMX adapter: number.lm2:16643](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16643)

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

**Call shape [`bf_free`](../number.lm2#L16286):**

```lm2
number\real\libbf\free(input_s input_ptr)
```

**Implementation in header:** [libbf.h:211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-211) · [LMX adapter: number.lm2:16280](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16280)

Source: [libbf.h:211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-211) · [LMX adapter: number.lm2:16280](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16280)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_0572138ef2b679cb"></a>
## `bf_ftoa`

return "Infinity" instead of "Inf" and add a "+" for positive exponents

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `plen` | `@size_t` | Destination for the length of the generated numeric text. † |
| `a` | `const: @bf_t` | Arbitrary-precision binary floating-point value. † |
| `radix` | `int` | Numeral-system base used for numeric conversion. † |
| `prec` | `limb_t` | Requested arithmetic precision for the operation. † |
| `flags` | `bf_flags_t` | Formatting mode and options, including rounding, fixed/fractional/free format and exponential/prefix controls. † |

**LMX result type:** `@char`.

```c
char * bf_ftoa ( size_t * plen , const bf_t * a , int radix , limb_t prec , bf_flags_t flags )
```

**Native result:** `char *`.

**Call shape [`bf_ftoa`](../number.lm2#L17425):**

```lm2
number\real\libbf\ftoa(input_plen input_a input_radix input_prec input_flags)
```

**C implementation:** [libbf.c:3991](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-3991)

Source: [libbf.h:368](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-368) · [LMX adapter: number.lm2:17410](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17410) · [libbf.h:372](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-372) · [LMX adapter: number.lm2:17410](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17410)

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

**Call shape [`bf_get_exp_bits`](../number.lm2#L15988):**

```lm2
number\real\libbf\get_exp_bits(input_flags)
```

**Implementation in header:** [libbf.h:152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-152) · [LMX adapter: number.lm2:15983](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15983)

Source: [libbf.h:152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-152) · [LMX adapter: number.lm2:15983](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15983)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_db382467ffe60684"></a>
## `bf_get_exp_min`

Return e such as a=m*2^e with m odd integer. return 0 if a is zero, Infinite or Nan.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @bf_t` | Arbitrary-precision binary floating-point value. † |

**LMX result type:** `slimb_t`.

```c
slimb_t bf_get_exp_min ( const bf_t * a )
```

**Native result:** `slimb_t`.

**Call shape [`bf_get_exp_min`](../number.lm2#L17657):**

```lm2
number\real\libbf\get_exp_min(input_a)
```

**C implementation:** [libbf.c:1639](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-1639)

Source: [libbf.c:1637](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-1637) · [libbf.h:303](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-303) · [LMX adapter: number.lm2:17651](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17651)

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

**Call shape [`bf_get_fft_size`](../number.lm2#L17373):**

```lm2
number\real\libbf\get_fft_size(input_pdpl input_pnb_mods input_len)
```

<a id="worked-capi_191ddf7f12270312"></a>
**LMX example · `bf_get_fft_size`**

Compare the result of `get_fft_size` with a threshold of 16, including the boundary.

```lm2
int: measured := number\real\libbf\get_fft_size(pdpl pnb_mods len)
int: atLeast16 := measured >= 16
```

The test is false for 15 and true for 16. The measured value remains available.

**C implementation — source variants:** [libbf.c:8362](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-8362) · [libbf.c:8515](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-8515)

Source: [libbf.h:385](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-385) · [LMX adapter: number.lm2:17364](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17364)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_89460ca5a3853585"></a>
## `bf_get_float64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @bf_t` | Arbitrary-precision binary floating-point value. † |
| `pres` | `@double` | Destination for the converted native numeric value. † |
| `rnd_mode` | `bf_rnd_t` | Rounding mode for the numeric result. † |

**LMX result type:** `int`.

```c
int bf_get_float64 ( const bf_t * a , double * pres , bf_rnd_t rnd_mode )
```

**Native result:** `int`.

**Call shape [`bf_get_float64`](../number.lm2#L17298):**

```lm2
number\real\libbf\get_float64(input_a input_pres input_rnd_mode)
```

**C implementation:** [libbf.c:2452](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-2452)

Source: [libbf.h:261](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-261) · [LMX adapter: number.lm2:17289](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17289)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_b9755024318ed55b"></a>
## `bf_get_int32`

modulo 2^n instead of saturation. NaN and infinity return 0

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pres` | `@int` | Destination for the converted native numeric value. † |
| `a` | `const: @bf_t` | Arbitrary-precision binary floating-point value. † |
| `flags` | `int` | Integer conversion policy; BF_GET_INT_MOD selects modular reduction instead of saturation. † |

**LMX result type:** `int`.

```c
int bf_get_int32 ( int * pres , const bf_t * a , int flags )
```

**Native result:** `int`.

**Call shape [`bf_get_int32`](../number.lm2#L17345):**

```lm2
number\real\libbf\get_int32(input_pres input_a input_flags)
```

<details>
<summary>Details from the library documentation</summary>

The rounding mode is always BF_RNDZ. Return BF_ST_INVALID_OP if there
is an overflow and 0 otherwise.

</details>

**C implementation:** [libbf.c:2552](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-2552)

Source: [libbf.c:2550](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-2550) · [libbf.h:375](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-375) · [LMX adapter: number.lm2:17335](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17335) · [libbf.h:377](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-377) · [LMX adapter: number.lm2:17335](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17335)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_26de958ce1107171"></a>
## `bf_get_int64`

The rounding mode is always BF_RNDZ. Return BF_ST_OVERFLOW if there is an overflow and 0 otherwise.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pres` | `@int64_t` | Destination for the converted native numeric value. † |
| `a` | `const: @bf_t` | Arbitrary-precision binary floating-point value. † |
| `flags` | `int` | Integer conversion policy; BF_GET_INT_MOD selects modular reduction instead of saturation. † |

**LMX result type:** `int`.

```c
int bf_get_int64 ( int64_t * pres , const bf_t * a , int flags )
```

**Native result:** `int`.

**Call shape [`bf_get_int64`](../number.lm2#L17330):**

```lm2
number\real\libbf\get_int64(input_pres input_a input_flags)
```

**C implementation:** [libbf.c:2596](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-2596)

Source: [libbf.c:2594](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-2594) · [libbf.h:378](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-378) · [LMX adapter: number.lm2:17320](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17320)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_b8dfab4e78b286c6"></a>
## `bf_get_uint64`

The rounding mode is always BF_RNDZ. Return BF_ST_INVALID_OP if there is an overflow and 0 otherwise.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pres` | `@uint64_t` | Destination for the converted native numeric value. † |
| `a` | `const: @bf_t` | Arbitrary-precision binary floating-point value. † |

**LMX result type:** `int`.

```c
int bf_get_uint64 ( uint64_t * pres , const bf_t * a )
```

**Native result:** `int`.

**Call shape [`bf_get_uint64`](../number.lm2#L17477):**

```lm2
number\real\libbf\get_uint64(input_pres input_a)
```

**C implementation:** [libbf.c:2657](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-2657)

Source: [libbf.c:2655](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-2655) · [libbf.h:379](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-379) · [LMX adapter: number.lm2:17469](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17469)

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

**Call shape [`bf_init`](../number.lm2#L16325):**

```lm2
number\real\libbf\init(input_s input_r)
```

**C implementation:** [libbf.c:202](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-202)

Source: [libbf.h:218](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-218) · [LMX adapter: number.lm2:16319](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16319)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_858e9215d96658f9"></a>
## `bf_is_finite`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @bf_t` | Arbitrary-precision binary floating-point value. † |

**LMX result type:** `int`.

```c
static inline int bf_is_finite ( const bf_t * a )
```

**Native result:** `int`.

**Call shape [`bf_is_finite`](../number.lm2#L17637):**

```lm2
number\real\libbf\is_finite(input_a)
```

**Implementation in header:** [libbf.h:234](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-234) · [LMX adapter: number.lm2:17632](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17632)

Source: [libbf.h:234](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-234) · [LMX adapter: number.lm2:17632](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17632)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_b7b6b7def5381422"></a>
## `bf_is_nan`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @bf_t` | Arbitrary-precision binary floating-point value. † |

**LMX result type:** `int`.

```c
static inline int bf_is_nan ( const bf_t * a )
```

**Native result:** `int`.

**Call shape [`bf_is_nan`](../number.lm2#L17642):**

```lm2
number\real\libbf\is_nan(input_a)
```

<a id="worked-capi_b7b6b7def5381422"></a>
**LMX example · `bf_is_nan`**

Compare the result of `is_nan` with a reference value `expected` of the same type.

```lm2
int: observed := number\real\libbf\is_nan(a)
int: matches := observed = expected
```

The call runs once. On a mismatch both the actual and expected values remain available.

**Implementation in header:** [libbf.h:239](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-239) · [LMX adapter: number.lm2:17632](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17632)

Source: [libbf.h:239](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-239) · [LMX adapter: number.lm2:17632](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17632)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_68347bd44ec60f0b"></a>
## `bf_is_zero`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @bf_t` | Arbitrary-precision binary floating-point value. † |

**LMX result type:** `int`.

```c
static inline int bf_is_zero ( const bf_t * a )
```

**Native result:** `int`.

**Call shape [`bf_is_zero`](../number.lm2#L17647):**

```lm2
number\real\libbf\is_zero(input_a)
```

**Implementation in header:** [libbf.h:244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-244) · [LMX adapter: number.lm2:17632](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17632)

Source: [libbf.h:244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-244) · [LMX adapter: number.lm2:17632](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17632)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_345ed07460974413"></a>
## `bf_isqrt`

return floor(sqrt(a))

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `limb_t` | Unsigned limb whose integer square root is computed. † |

**LMX result type:** `limb_t`.

```c
limb_t bf_isqrt ( limb_t a )
```

**Native result:** `limb_t`.

**Call shape [`bf_isqrt`](../number.lm2#L16104):**

```lm2
number\real\libbf\isqrt(input_a)
```

**C implementation:** [libbf.c:1950](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-1950)

Source: [libbf.c:1949](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-1949) · [libbf.h:398](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-398) · [LMX adapter: number.lm2:16098](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16098)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Nth root](https://en.wikipedia.org/wiki/Nth_root) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_4d061f477eb79022"></a>
## `bf_log`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@bf_t` | Arbitrary-precision binary floating-point value. † |
| `a` | `const: @bf_t` | Arbitrary-precision binary floating-point value. † |
| `prec` | `limb_t` | Requested arithmetic precision for the operation. † |
| `flags` | `bf_flags_t` | Rounding mode and exponent-range/representation controls encoded in bf_flags_t. † |

**LMX result type:** `int`.

```c
int bf_log ( bf_t * r , const bf_t * a , limb_t prec , bf_flags_t flags )
```

**Native result:** `int`.

**Call shape [`bf_log`](../number.lm2#L16694):**

```lm2
number\real\libbf\log(input_r input_a input_prec input_flags)
```

**C implementation:** [libbf.c:4527](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-4527)

Source: [libbf.h:404](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-404) · [LMX adapter: number.lm2:16643](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16643)

**Further reading:** [DevDocs: log (related C operation)](https://devdocs.io/c/numeric/math/log) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_6cba8d131c3a6d77"></a>
## `bf_logic_and`

'a' and 'b' must be integers. Return 0 or BF_ST_MEM_ERROR.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@bf_t` | Arbitrary-precision binary floating-point value. † |
| `a` | `const: @bf_t` | Arbitrary-precision binary floating-point value. † |
| `b` | `const: @bf_t` | Arbitrary-precision binary floating-point value. † |

**LMX result type:** `int`.

```c
int bf_logic_and ( bf_t * r , const bf_t * a , const bf_t * b )
```

**Native result:** `int`.

**Call shape [`bf_logic_and`](../number.lm2#L16754):**

```lm2
number\real\libbf\logic_and(input_r input_a input_b)
```

**C implementation:** [libbf.c:2440](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-2440)

Source: [libbf.c:2439](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-2439) · [libbf.h:306](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-306) · [LMX adapter: number.lm2:16744](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16744)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_bb593c1ff96d9cfd"></a>
## `bf_logic_or`

'a' and 'b' must be integers. Return 0 or BF_ST_MEM_ERROR.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@bf_t` | Arbitrary-precision binary floating-point value. † |
| `a` | `const: @bf_t` | Arbitrary-precision binary floating-point value. † |
| `b` | `const: @bf_t` | Arbitrary-precision binary floating-point value. † |

**LMX result type:** `int`.

```c
int bf_logic_or ( bf_t * r , const bf_t * a , const bf_t * b )
```

**Native result:** `int`.

**Call shape [`bf_logic_or`](../number.lm2#L16762):**

```lm2
number\real\libbf\logic_or(input_r input_a input_b)
```

**C implementation:** [libbf.c:2428](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-2428)

Source: [libbf.c:2427](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-2427) · [libbf.h:304](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-304) · [LMX adapter: number.lm2:16744](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16744)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_a4d27fb2ccb12955"></a>
## `bf_logic_xor`

'a' and 'b' must be integers. Return 0 or BF_ST_MEM_ERROR.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@bf_t` | Arbitrary-precision binary floating-point value. † |
| `a` | `const: @bf_t` | Arbitrary-precision binary floating-point value. † |
| `b` | `const: @bf_t` | Arbitrary-precision binary floating-point value. † |

**LMX result type:** `int`.

```c
int bf_logic_xor ( bf_t * r , const bf_t * a , const bf_t * b )
```

**Native result:** `int`.

**Call shape [`bf_logic_xor`](../number.lm2#L16770):**

```lm2
number\real\libbf\logic_xor(input_r input_a input_b)
```

**C implementation:** [libbf.c:2434](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-2434)

Source: [libbf.c:2433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-2433) · [libbf.h:305](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-305) · [LMX adapter: number.lm2:16744](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16744)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_a9cb5a4804cd5372"></a>
## `bf_malloc`

'size' must be != 0

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `@bf_context_t` | LibBF arithmetic context providing allocation and shared arithmetic state. † |
| `size` | `size_t` | Requested allocation size in bytes. † |

**LMX result type:** `@`.

```c
static inline void * bf_malloc ( bf_context_t * s , size_t size )
```

**Native result:** `void *`.

**Call shape [`bf_malloc`](../number.lm2#L16410):**

```lm2
number\real\libbf\malloc(input_s input_size)
```

**Implementation in header:** [libbf.h:206](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-206) · [LMX adapter: number.lm2:16402](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16402)

Source: [libbf.h:205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-205) · [LMX adapter: number.lm2:16402](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16402) · [libbf.h:206](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-206) · [LMX adapter: number.lm2:16402](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16402)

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

**Call shape [`bf_max`](../number.lm2#L17785):**

```lm2
number\real\libbf\max(input_a input_b)
```

**Implementation in header:** [libbf.h:178](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-178) · [LMX adapter: number.lm2:17778](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17778)

Source: [libbf.h:178](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-178) · [LMX adapter: number.lm2:17778](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17778)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_016aac46c700d1ac"></a>
## `bf_memcpy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@bf_t` | Arbitrary-precision binary floating-point value. † |
| `a` | `const: @bf_t` | Arbitrary-precision binary floating-point value. † |

```c
static inline void bf_memcpy ( bf_t * r , const bf_t * a )
```

**Native result:** `void`.

**Call shape [`bf_memcpy`](../number.lm2#L16611):**

```lm2
number\real\libbf\memcpy(input_r input_a)
```

**Implementation in header:** [libbf.h:249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-249) · [LMX adapter: number.lm2:16605](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16605)

Source: [libbf.h:249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-249) · [LMX adapter: number.lm2:16605](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16605)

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

**Call shape [`bf_min`](../number.lm2#L17791):**

```lm2
number\real\libbf\min(input_a input_b)
```

**Implementation in header:** [libbf.h:186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-186) · [LMX adapter: number.lm2:17778](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17778)

Source: [libbf.h:186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-186) · [LMX adapter: number.lm2:17778](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17778)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_adc5f17dcd68908d"></a>
## `bf_move`

equivalent to bf_set(r, a); bf_delete(a)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@bf_t` | Arbitrary-precision binary floating-point value. † |
| `a` | `@bf_t` | Arbitrary-precision binary floating-point value. † |

```c
void bf_move ( bf_t * r , bf_t * a )
```

**Native result:** `void`.

**Call shape [`bf_move`](../number.lm2#L17598):**

```lm2
number\real\libbf\move(input_r input_a)
```

**C implementation:** [libbf.c:318](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-318)

Source: [libbf.c:317](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-317) · [libbf.h:260](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-260) · [LMX adapter: number.lm2:17591](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17591)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_b8b79c72bfa05c6e"></a>
## `bf_mul`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@bf_t` | Arbitrary-precision binary floating-point value. † |
| `a` | `const: @bf_t` | Arbitrary-precision binary floating-point value. † |
| `b` | `const: @bf_t` | Arbitrary-precision binary floating-point value. † |
| `prec` | `limb_t` | Requested arithmetic precision for the operation. † |
| `flags` | `bf_flags_t` | Rounding mode and exponent-range/representation controls encoded in bf_flags_t. † |

**LMX result type:** `int`.

```c
int bf_mul ( bf_t * r , const bf_t * a , const bf_t * b , limb_t prec , bf_flags_t flags )
```

**Native result:** `int`.

**Call shape [`bf_mul`](../number.lm2#L16806):**

```lm2
number\real\libbf\mul(input_r input_a input_b input_prec input_flags)
```

**C implementation:** [libbf.c:1541](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-1541)

Source: [libbf.h:285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-285) · [LMX adapter: number.lm2:16775](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16775)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_30083e3c852a611f"></a>
## `bf_mul_2exp`

multiply 'r' by 2^e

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

**Native result:** `int`.

**Call shape [`bf_mul_2exp`](../number.lm2#L16946):**

```lm2
number\real\libbf\mul_2exp(input_r input_e input_prec input_flags)
```

**C implementation:** [libbf.c:1625](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-1625)

Source: [libbf.c:1624](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-1624) · [libbf.h:289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-289) · [LMX adapter: number.lm2:16934](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16934)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_20ae7197e6d55e04"></a>
## `bf_mul_log2_radix`

compute floor(a*b) or ceil(a*b) with b = log2(radix) or b=1/log2(radix). For is_inv = 0, strict accuracy is not guaranteed when radix is not a power of two.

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

**Native result:** `slimb_t`.

**Call shape [`bf_mul_log2_radix`](../number.lm2#L17530):**

```lm2
number\real\libbf\mul_log2_radix(input_a1 input_radix input_is_inv input_is_ceil1)
```

**C implementation:** [libbf.c:3334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-3334)

Source: [libbf.c:3331](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-3331) · [libbf.h:388](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-388) · [LMX adapter: number.lm2:17517](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17517)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_f8d9dbe3a5deb830"></a>
## `bf_mul_pow_radix`

compute and round T * radix^expn.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@bf_t` | Arbitrary-precision binary floating-point value. † |
| `T` | `const: @bf_t` | Arbitrary-precision binary floating-point value. † |
| `radix` | `limb_t` | Numeral-system base used for numeric conversion. † |
| `expn` | `slimb_t` | Signed exponent of the supplied radix multiplier. † |
| `prec` | `limb_t` | Requested arithmetic precision for the operation. † |
| `flags` | `bf_flags_t` | Rounding mode and exponent-range/representation controls encoded in bf_flags_t. † |

**LMX result type:** `int`.

```c
int bf_mul_pow_radix ( bf_t * r , const bf_t * T , limb_t radix , slimb_t expn , limb_t prec , bf_flags_t flags )
```

**Native result:** `int`.

**Call shape [`bf_mul_pow_radix`](../number.lm2#L16739):**

```lm2
number\real\libbf\mul_pow_radix(input_r input_T input_radix input_expn input_prec input_flags)
```

**C implementation:** [libbf.c:2775](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-2775)

Source: [libbf.c:2774](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-2774) · [libbf.h:325](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-325) · [LMX adapter: number.lm2:16723](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16723)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Exponentiation](https://en.wikipedia.org/wiki/Exponentiation) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_1c0a505e70244aa1"></a>
## `bf_mul_si`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@bf_t` | Arbitrary-precision binary floating-point value. † |
| `a` | `const: @bf_t` | Arbitrary-precision binary floating-point value. † |
| `b1` | `int64_t` | Native integer addend or multiplier of the arbitrary-precision operand. † |
| `prec` | `limb_t` | Requested arithmetic precision for the operation. † |
| `flags` | `bf_flags_t` | Rounding mode and exponent-range/representation controls encoded in bf_flags_t. † |

**LMX result type:** `int`.

```c
int bf_mul_si ( bf_t * r , const bf_t * a , int64_t b1 , limb_t prec , bf_flags_t flags )
```

**Native result:** `int`.

**Call shape [`bf_mul_si`](../number.lm2#L16638):**

```lm2
number\real\libbf\mul_si(input_r input_a input_b1 input_prec input_flags)
```

**C implementation:** [libbf.c:2255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-2255)

Source: [libbf.h:287](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-287) · [LMX adapter: number.lm2:16616](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16616)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_692e7d836ebc10c9"></a>
## `bf_mul_ui`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@bf_t` | Arbitrary-precision binary floating-point value. † |
| `a` | `const: @bf_t` | Arbitrary-precision binary floating-point value. † |
| `b1` | `uint64_t` | Native integer addend or multiplier of the arbitrary-precision operand. † |
| `prec` | `limb_t` | Requested arithmetic precision for the operation. † |
| `flags` | `bf_flags_t` | Rounding mode and exponent-range/representation controls encoded in bf_flags_t. † |

**LMX result type:** `int`.

```c
int bf_mul_ui ( bf_t * r , const bf_t * a , uint64_t b1 , limb_t prec , bf_flags_t flags )
```

**Native result:** `int`.

**Call shape [`bf_mul_ui`](../number.lm2#L16888):**

```lm2
number\real\libbf\mul_ui(input_r input_a input_b1 input_prec input_flags)
```

**C implementation:** [libbf.c:2243](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-2243)

Source: [libbf.h:286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-286) · [LMX adapter: number.lm2:16875](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16875)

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

**Call shape [`bf_neg`](../number.lm2#L17582):**

```lm2
number\real\libbf\neg(input_r)
```

**Implementation in header:** [libbf.h:229](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-229) · [LMX adapter: number.lm2:17573](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17573)

Source: [libbf.h:229](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-229) · [LMX adapter: number.lm2:17573](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17573)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_af2ec6c129d47d06"></a>
## `bf_normalize_and_round`

'r' must be a finite number.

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

**Native result:** `int`.

**Call shape [`bf_normalize_and_round`](../number.lm2#L16535):**

```lm2
number\real\libbf\normalize_and_round(input_r input_prec1 input_flags)
```

**C implementation:** [libbf.c:610](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-610)

Source: [libbf.c:609](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-609) · [libbf.h:386](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-386) · [LMX adapter: number.lm2:16525](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16525)

**Further reading:** [DevDocs: round (related C operation)](https://devdocs.io/c/numeric/math/round) · [Wikipedia: Rounding](https://en.wikipedia.org/wiki/Rounding) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_0182f6ab12e9f336"></a>
## `bf_pow`

prec = BF_PREC_INF is accepted for x and y integers and y >= 0

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@bf_t` | Arbitrary-precision binary floating-point value. † |
| `x` | `const: @bf_t` | Arbitrary-precision binary floating-point value. † |
| `y` | `const: @bf_t` | Arbitrary-precision binary floating-point value. † |
| `prec` | `limb_t` | Requested arithmetic precision for the operation. † |
| `flags` | `bf_flags_t` | Rounding mode and exponent-range/representation controls encoded in bf_flags_t. † |

**LMX result type:** `int`.

```c
int bf_pow ( bf_t * r , const bf_t * x , const bf_t * y , limb_t prec , bf_flags_t flags )
```

**Native result:** `int`.

**Call shape [`bf_pow`](../number.lm2#L16833):**

```lm2
number\real\libbf\pow(input_r input_x input_y input_prec input_flags)
```

**C implementation:** [libbf.c:4653](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-4653)

Source: [libbf.c:4652](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-4652) · [libbf.h:406](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-406) · [LMX adapter: number.lm2:16819](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16819)

**Further reading:** [DevDocs: pow (related C operation)](https://devdocs.io/c/numeric/math/pow) · [Wikipedia: Exponentiation](https://en.wikipedia.org/wiki/Exponentiation) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_e0f2b0069ed0f28b"></a>
## `bf_print_str`

for debugging

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `const: @char` | Character data processed by this text operation. † |
| `a` | `const: @bf_t` | Arbitrary-precision binary floating-point value. † |

```c
void bf_print_str ( const char * str , const bf_t * a )
```

**Native result:** `void`.

**Call shape [`bf_print_str`](../number.lm2#L16130):**

```lm2
number\real\libbf\print_str(input_str input_a)
```

**C implementation:** [libbf.c:730](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-730)

Source: [libbf.c:729](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-729) · [libbf.h:383](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-383) · [LMX adapter: number.lm2:16123](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16123)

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

**Call shape [`bf_realloc`](../number.lm2#L16300):**

```lm2
number\real\libbf\realloc(input_s input_ptr input_size)
```

**Implementation in header:** [libbf.h:200](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-200) · [LMX adapter: number.lm2:16291](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16291)

Source: [libbf.h:200](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-200) · [LMX adapter: number.lm2:16291](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16291)

**Further reading:** [DevDocs: realloc (related C operation)](https://devdocs.io/c/memory/realloc) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_2f8afe2a7c6198aa"></a>
## `bf_rem`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@bf_t` | Arbitrary-precision binary floating-point value. † |
| `a` | `const: @bf_t` | Arbitrary-precision binary floating-point value. † |
| `b` | `const: @bf_t` | Arbitrary-precision binary floating-point value. † |
| `prec` | `limb_t` | Requested arithmetic precision for the operation. † |
| `flags` | `bf_flags_t` | Rounding mode and exponent-range/representation controls encoded in bf_flags_t. † |
| `rnd_mode` | `int` | Rounding mode for the numeric result. † |

**LMX result type:** `int`.

```c
int bf_rem ( bf_t * r , const bf_t * a , const bf_t * b , limb_t prec , bf_flags_t flags , int rnd_mode )
```

**Native result:** `int`.

**Call shape [`bf_rem`](../number.lm2#L16870):**

```lm2
number\real\libbf\rem(input_r input_a input_b input_prec input_flags input_rnd_mode)
```

**C implementation:** [libbf.c:1845](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-1845)

Source: [libbf.h:294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-294) · [LMX adapter: number.lm2:16855](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16855)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_8a660ec350654cc7"></a>
## `bf_remquo`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pq` | `@slimb_t` | Destination for the integer quotient information accompanying the remainder. † |
| `r` | `@bf_t` | Arbitrary-precision binary floating-point value. † |
| `a` | `const: @bf_t` | Arbitrary-precision binary floating-point value. † |
| `b` | `const: @bf_t` | Arbitrary-precision binary floating-point value. † |
| `prec` | `limb_t` | Requested arithmetic precision for the operation. † |
| `flags` | `bf_flags_t` | Rounding mode and exponent-range/representation controls encoded in bf_flags_t. † |
| `rnd_mode` | `int` | Rounding mode for the numeric result. † |

**LMX result type:** `int`.

```c
int bf_remquo ( slimb_t * pq , bf_t * r , const bf_t * a , const bf_t * b , limb_t prec , bf_flags_t flags , int rnd_mode )
```

**Native result:** `int`.

**Call shape [`bf_remquo`](../number.lm2#L17464):**

```lm2
number\real\libbf\remquo(input_pq input_r input_a input_b input_prec input_flags input_rnd_mode)
```

**C implementation:** [libbf.c:1866](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-1866)

Source: [libbf.h:296](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-296) · [LMX adapter: number.lm2:17447](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17447)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_0817dbcfc406c738"></a>
## `bf_resize`

return 0 if OK, -1 if alloc error

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@bf_t` | Arbitrary-precision binary floating-point value. † |
| `len` | `limb_t` | Requested significand-storage length in internal limb_t words. † |

**LMX result type:** `int`.

```c
int bf_resize ( bf_t * r , limb_t len )
```

**Native result:** `int`.

**Call shape [`bf_resize`](../number.lm2#L16499):**

```lm2
number\real\libbf\resize(input_r input_len)
```

<a id="worked-capi_0817dbcfc406c738"></a>
**LMX example · `bf_resize`**

Compare the result of `resize` with a reference value `expected` of the same type.

```lm2
int: observed := number\real\libbf\resize(r len)
int: matches := observed = expected
```

The call runs once. On a mismatch both the actual and expected values remain available.

**C implementation:** [libbf.c:212](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-212)

Source: [libbf.c:211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-211) · [libbf.h:384](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-384) · [LMX adapter: number.lm2:16491](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16491)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_75fbac45f1fa7937"></a>
## `bf_rint`

round to integer with infinite precision

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@bf_t` | Arbitrary-precision binary floating-point value. † |
| `rnd_mode` | `int` | Rounding mode for the numeric result. † |

**LMX result type:** `int`.

```c
int bf_rint ( bf_t * r , int rnd_mode )
```

**Native result:** `int`.

**Call shape [`bf_rint`](../number.lm2#L16473):**

```lm2
number\real\libbf\rint(input_r input_rnd_mode)
```

<details>
<summary>Details from the library documentation</summary>

convert to integer (infinite precision)

</details>

**C implementation:** [libbf.c:2318](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-2318)

Source: [libbf.c:2317](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-2317) · [libbf.h:298](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-298) · [LMX adapter: number.lm2:16465](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16465) · [libbf.h:299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-299) · [LMX adapter: number.lm2:16465](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16465)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_91408160fff3fef6"></a>
## `bf_round`

Cannot fail with BF_ST_MEM_ERROR.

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

**Native result:** `int`.

**Call shape [`bf_round`](../number.lm2#L16549):**

```lm2
number\real\libbf\round(input_r input_prec input_flags)
```

**C implementation:** [libbf.c:685](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-685)

Source: [libbf.c:684](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-684) · [libbf.h:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-300) · [LMX adapter: number.lm2:16539](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16539)

**Further reading:** [DevDocs: round (related C operation)](https://devdocs.io/c/numeric/math/round) · [Wikipedia: Rounding](https://en.wikipedia.org/wiki/Rounding) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_543d821aaf9341eb"></a>
## `bf_set`

return 0 or BF_ST_MEM_ERROR

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@bf_t` | Arbitrary-precision binary floating-point value. † |
| `a` | `const: @bf_t` | Arbitrary-precision binary floating-point value. † |

**LMX result type:** `int`.

```c
int bf_set ( bf_t * r , const bf_t * a )
```

**Native result:** `int`.

**Call shape [`bf_set`](../number.lm2#L16601):**

```lm2
number\real\libbf\set(input_r input_a)
```

**C implementation:** [libbf.c:303](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-303)

Source: [libbf.c:302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-302) · [libbf.h:259](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-259) · [LMX adapter: number.lm2:16593](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16593)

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

**Call shape [`bf_set_exp_bits`](../number.lm2#L16070):**

```lm2
number\real\libbf\set_exp_bits(input_n)
```

**Implementation in header:** [libbf.h:162](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-162) · [LMX adapter: number.lm2:16065](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16065)

Source: [libbf.h:162](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-162) · [LMX adapter: number.lm2:16065](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16065)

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

**Call shape [`bf_set_float64`](../number.lm2#L16444):**

```lm2
number\real\libbf\set_float64(input_a input_d)
```

**C implementation:** [libbf.c:2501](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-2501)

Source: [libbf.h:262](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-262) · [LMX adapter: number.lm2:16437](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16437)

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

**Call shape [`bf_set_inf`](../number.lm2#L16455):**

```lm2
number\real\libbf\set_inf(input_r input_is_neg)
```

**C implementation:** [libbf.c:295](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-295)

Source: [libbf.h:258](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-258) · [LMX adapter: number.lm2:16449](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16449)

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

**Call shape [`bf_set_nan`](../number.lm2#L17587):**

```lm2
number\real\libbf\set_nan(input_r)
```

**C implementation:** [libbf.c:281](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-281)

Source: [libbf.h:256](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-256) · [LMX adapter: number.lm2:17573](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17573)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_ebccf2b4e5b03801"></a>
## `bf_set_si`

return 0 or BF_ST_MEM_ERROR

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@bf_t` | Arbitrary-precision binary floating-point value. † |
| `a` | `int64_t` | Native integer or binary64 value assigned to the arbitrary-precision destination. † |

**LMX result type:** `int`.

```c
int bf_set_si ( bf_t * r , int64_t a )
```

**Native result:** `int`.

**Call shape [`bf_set_si`](../number.lm2#L16486):**

```lm2
number\real\libbf\set_si(input_r input_a)
```

**C implementation:** [libbf.c:268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-268)

Source: [libbf.c:267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-267) · [libbf.h:255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-255) · [LMX adapter: number.lm2:16478](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16478)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_e05ec20c7410f2ac"></a>
## `bf_set_ui`

return 0 or BF_ST_MEM_ERROR

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@bf_t` | Arbitrary-precision binary floating-point value. † |
| `a` | `uint64_t` | Native integer or binary64 value assigned to the arbitrary-precision destination. † |

**LMX result type:** `int`.

```c
int bf_set_ui ( bf_t * r , uint64_t a )
```

**Native result:** `int`.

**Call shape [`bf_set_ui`](../number.lm2#L16959):**

```lm2
number\real\libbf\set_ui(input_r input_a)
```

**C implementation:** [libbf.c:227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-227)

Source: [libbf.c:226](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-226) · [libbf.h:254](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-254) · [LMX adapter: number.lm2:16951](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16951)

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

**Call shape [`bf_set_zero`](../number.lm2#L16461):**

```lm2
number\real\libbf\set_zero(input_r input_is_neg)
```

**C implementation:** [libbf.c:288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-288)

Source: [libbf.h:257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-257) · [LMX adapter: number.lm2:16449](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16449)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_9bb0678881715dc8"></a>
## `bf_sin`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@bf_t` | Arbitrary-precision binary floating-point value. † |
| `a` | `const: @bf_t` | Arbitrary-precision binary floating-point value. † |
| `prec` | `limb_t` | Requested arithmetic precision for the operation. † |
| `flags` | `bf_flags_t` | Rounding mode and exponent-range/representation controls encoded in bf_flags_t. † |

**LMX result type:** `int`.

```c
int bf_sin ( bf_t * r , const bf_t * a , limb_t prec , bf_flags_t flags )
```

**Native result:** `int`.

**Call shape [`bf_sin`](../number.lm2#L16702):**

```lm2
number\real\libbf\sin(input_r input_a input_prec input_flags)
```

**C implementation:** [libbf.c:4974](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-4974)

Source: [libbf.h:408](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-408) · [LMX adapter: number.lm2:16643](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16643)

**Further reading:** [DevDocs: sin (related C operation)](https://devdocs.io/c/numeric/math/sin) · [Wikipedia: Trigonometric functions](https://en.wikipedia.org/wiki/Trigonometric_functions) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_44c211ab62339d27"></a>
## `bf_sqrt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@bf_t` | Arbitrary-precision binary floating-point value. † |
| `a` | `const: @bf_t` | Arbitrary-precision binary floating-point value. † |
| `prec` | `limb_t` | Requested arithmetic precision for the operation. † |
| `flags` | `bf_flags_t` | Rounding mode and exponent-range/representation controls encoded in bf_flags_t. † |

**LMX result type:** `int`.

```c
int bf_sqrt ( bf_t * r , const bf_t * a , limb_t prec , bf_flags_t flags )
```

**Native result:** `int`.

**Call shape [`bf_sqrt`](../number.lm2#L16710):**

```lm2
number\real\libbf\sqrt(input_r input_a input_prec input_flags)
```

**C implementation:** [libbf.c:2145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-2145)

Source: [libbf.h:302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-302) · [LMX adapter: number.lm2:16643](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16643)

**Further reading:** [DevDocs: sqrt (related C operation)](https://devdocs.io/c/numeric/math/sqrt) · [Wikipedia: Nth root](https://en.wikipedia.org/wiki/Nth_root) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_959def0550091688"></a>
## `bf_sqrtrem`

Integer square root with remainder. 'a' must be an integer. r = floor(sqrt(a)) and rem = a - r^2. BF_ST_INEXACT is set if the result is inexact. 'rem' can be NULL if the remainder is not needed.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@bf_t` | Arbitrary-precision binary floating-point value. † |
| `rem1` | `@bf_t` | Arbitrary-precision binary floating-point value. † |
| `a` | `const: @bf_t` | Arbitrary-precision binary floating-point value. † |

**LMX result type:** `int`.

```c
int bf_sqrtrem ( bf_t * r , bf_t * rem1 , const bf_t * a )
```

**Native result:** `int`.

**Call shape [`bf_sqrtrem`](../number.lm2#L16565):**

```lm2
number\real\libbf\sqrtrem(input_r input_rem1 input_a)
```

**C implementation:** [libbf.c:2092](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-2092)

Source: [libbf.c:2089](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-2089) · [libbf.h:301](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-301) · [LMX adapter: number.lm2:16554](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16554)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Nth root](https://en.wikipedia.org/wiki/Nth_root) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_a57b85c5788a183e"></a>
## `bf_sub`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@bf_t` | Arbitrary-precision binary floating-point value. † |
| `a` | `const: @bf_t` | Arbitrary-precision binary floating-point value. † |
| `b` | `const: @bf_t` | Arbitrary-precision binary floating-point value. † |
| `prec` | `limb_t` | Requested arithmetic precision for the operation. † |
| `flags` | `bf_flags_t` | Rounding mode and exponent-range/representation controls encoded in bf_flags_t. † |

**LMX result type:** `int`.

```c
int bf_sub ( bf_t * r , const bf_t * a , const bf_t * b , limb_t prec , bf_flags_t flags )
```

**Native result:** `int`.

**Call shape [`bf_sub`](../number.lm2#L16815):**

```lm2
number\real\libbf\sub(input_r input_a input_b input_prec input_flags)
```

**C implementation:** [libbf.c:2231](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-2231)

Source: [libbf.h:283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-283) · [LMX adapter: number.lm2:16775](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16775)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_09b1affb58faf55d"></a>
## `bf_tan`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@bf_t` | Arbitrary-precision binary floating-point value. † |
| `a` | `const: @bf_t` | Arbitrary-precision binary floating-point value. † |
| `prec` | `limb_t` | Requested arithmetic precision for the operation. † |
| `flags` | `bf_flags_t` | Rounding mode and exponent-range/representation controls encoded in bf_flags_t. † |

**LMX result type:** `int`.

```c
int bf_tan ( bf_t * r , const bf_t * a , limb_t prec , bf_flags_t flags )
```

**Native result:** `int`.

**Call shape [`bf_tan`](../number.lm2#L16718):**

```lm2
number\real\libbf\tan(input_r input_a input_prec input_flags)
```

**C implementation:** [libbf.c:5018](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-5018)

Source: [libbf.h:409](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-409) · [LMX adapter: number.lm2:16643](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16643)

**Further reading:** [DevDocs: tan (related C operation)](https://devdocs.io/c/numeric/math/tan) · [Wikipedia: Trigonometric functions](https://en.wikipedia.org/wiki/Trigonometric_functions) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_b935cc3e8bb22c57"></a>
## `bfdec_add`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@bfdec_t` | Arbitrary-precision decimal floating-point value. † |
| `a` | `const: @bfdec_t` | Arbitrary-precision decimal floating-point value. † |
| `b` | `const: @bfdec_t` | Arbitrary-precision decimal floating-point value. † |
| `prec` | `limb_t` | Requested arithmetic precision for the operation. † |
| `flags` | `bf_flags_t` | Rounding mode and exponent-range/representation controls encoded in bf_flags_t. † |

**LMX result type:** `int`.

```c
int bfdec_add ( bfdec_t * r , const bfdec_t * a , const bfdec_t * b , limb_t prec , bf_flags_t flags )
```

**Native result:** `int`.

**Call shape [`bfdec_add`](../number.lm2#L17198):**

```lm2
number\real\libbf\bfdec_add(input_r input_a input_b input_prec input_flags)
```

**C implementation:** [libbf.c:6709](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-6709)

Source: [libbf.h:500](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-500) · [LMX adapter: number.lm2:17185](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17185)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_4f2f6e001edf7d6d"></a>
## `bfdec_add_si`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@bfdec_t` | Arbitrary-precision decimal floating-point value. † |
| `a` | `const: @bfdec_t` | Arbitrary-precision decimal floating-point value. † |
| `b1` | `int64_t` | Native integer addend or multiplier of the arbitrary-precision operand. † |
| `prec` | `limb_t` | Requested arithmetic precision for the operation. † |
| `flags` | `bf_flags_t` | Rounding mode and exponent-range/representation controls encoded in bf_flags_t. † |

**LMX result type:** `int`.

```c
int bfdec_add_si ( bfdec_t * r , const bfdec_t * a , int64_t b1 , limb_t prec , bf_flags_t flags )
```

**Native result:** `int`.

**Call shape [`bfdec_add_si`](../number.lm2#L17140):**

```lm2
number\real\libbf\bfdec_add_si(input_r input_a input_b1 input_prec input_flags)
```

**C implementation:** [libbf.c:6795](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-6795)

Source: [libbf.h:504](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-504) · [LMX adapter: number.lm2:17127](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17127)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_0a9fc8a04ca610a5"></a>
## `bfdec_atof`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@bfdec_t` | Arbitrary-precision decimal floating-point value. † |
| `str` | `const: @char` | Character data processed by this text operation. † |
| `pnext` | `const: @@char` | Destination for the first character not consumed while parsing the number. † |
| `prec` | `limb_t` | Requested arithmetic precision for the operation. † |
| `flags` | `bf_flags_t` | Parsing options together with rounding and exponent-range controls; BF_ATOF options govern prefixes and special values. † |

**LMX result type:** `int`.

```c
int bfdec_atof ( bfdec_t * r , const char * str , const char * * pnext , limb_t prec , bf_flags_t flags )
```

**Native result:** `int`.

**Call shape [`bfdec_atof`](../number.lm2#L16978):**

```lm2
number\real\libbf\bfdec_atof(input_r input_str input_pnext input_prec input_flags)
```

**C implementation:** [libbf.c:7208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-7208)

Source: [libbf.h:523](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-523) · [LMX adapter: number.lm2:16964](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16964)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_68748a2e4fed1df8"></a>
## `bfdec_cmp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @bfdec_t` | Arbitrary-precision decimal floating-point value. † |
| `b` | `const: @bfdec_t` | Arbitrary-precision decimal floating-point value. † |

**LMX result type:** `int`.

```c
static inline int bfdec_cmp ( const bfdec_t * a , const bfdec_t * b )
```

**Native result:** `int`.

**Call shape [`bfdec_cmp`](../number.lm2#L17733):**

```lm2
number\real\libbf\bfdec_cmp(input_a input_b)
```

**Implementation in header:** [libbf.h:483](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-483) · [LMX adapter: number.lm2:17726](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17726)

Source: [libbf.h:483](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-483) · [LMX adapter: number.lm2:17726](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17726)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_daef5b9c45617055"></a>
## `bfdec_cmp_eq`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @bfdec_t` | Arbitrary-precision decimal floating-point value. † |
| `b` | `const: @bfdec_t` | Arbitrary-precision decimal floating-point value. † |

**LMX result type:** `int`.

```c
static inline int bfdec_cmp_eq ( const bfdec_t * a , const bfdec_t * b )
```

**Native result:** `int`.

**Call shape [`bfdec_cmp_eq`](../number.lm2#L17739):**

```lm2
number\real\libbf\bfdec_cmp_eq(input_a input_b)
```

**Implementation in header:** [libbf.h:487](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-487) · [LMX adapter: number.lm2:17726](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17726)

Source: [libbf.h:487](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-487) · [LMX adapter: number.lm2:17726](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17726)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_c96fa220e2ed13c5"></a>
## `bfdec_cmp_full`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @bfdec_t` | Arbitrary-precision decimal floating-point value. † |
| `b` | `const: @bfdec_t` | Arbitrary-precision decimal floating-point value. † |

**LMX result type:** `int`.

```c
static inline int bfdec_cmp_full ( const bfdec_t * a , const bfdec_t * b )
```

**Native result:** `int`.

**Call shape [`bfdec_cmp_full`](../number.lm2#L17745):**

```lm2
number\real\libbf\bfdec_cmp_full(input_a input_b)
```

**Implementation in header:** [libbf.h:479](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-479) · [LMX adapter: number.lm2:17726](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17726)

Source: [libbf.h:479](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-479) · [LMX adapter: number.lm2:17726](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17726)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_9ff606d07da55da3"></a>
## `bfdec_cmp_le`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @bfdec_t` | Arbitrary-precision decimal floating-point value. † |
| `b` | `const: @bfdec_t` | Arbitrary-precision decimal floating-point value. † |

**LMX result type:** `int`.

```c
static inline int bfdec_cmp_le ( const bfdec_t * a , const bfdec_t * b )
```

**Native result:** `int`.

**Call shape [`bfdec_cmp_le`](../number.lm2#L17751):**

```lm2
number\real\libbf\bfdec_cmp_le(input_a input_b)
```

**Implementation in header:** [libbf.h:491](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-491) · [LMX adapter: number.lm2:17726](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17726)

Source: [libbf.h:491](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-491) · [LMX adapter: number.lm2:17726](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17726)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_7c021c27ea610efb"></a>
## `bfdec_cmp_lt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @bfdec_t` | Arbitrary-precision decimal floating-point value. † |
| `b` | `const: @bfdec_t` | Arbitrary-precision decimal floating-point value. † |

**LMX result type:** `int`.

```c
static inline int bfdec_cmp_lt ( const bfdec_t * a , const bfdec_t * b )
```

**Native result:** `int`.

**Call shape [`bfdec_cmp_lt`](../number.lm2#L17757):**

```lm2
number\real\libbf\bfdec_cmp_lt(input_a input_b)
```

**Implementation in header:** [libbf.h:495](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-495) · [LMX adapter: number.lm2:17726](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17726)

Source: [libbf.h:495](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-495) · [LMX adapter: number.lm2:17726](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17726)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_0eee2c75869d4b56"></a>
## `bfdec_cmpu`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @bfdec_t` | Arbitrary-precision decimal floating-point value. † |
| `b` | `const: @bfdec_t` | Arbitrary-precision decimal floating-point value. † |

**LMX result type:** `int`.

```c
static inline int bfdec_cmpu ( const bfdec_t * a , const bfdec_t * b )
```

**Native result:** `int`.

**Call shape [`bfdec_cmpu`](../number.lm2#L17763):**

```lm2
number\real\libbf\bfdec_cmpu(input_a input_b)
```

**Implementation in header:** [libbf.h:475](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-475) · [LMX adapter: number.lm2:17726](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17726)

Source: [libbf.h:475](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-475) · [LMX adapter: number.lm2:17726](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17726)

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

**Call shape [`bfdec_delete`](../number.lm2#L17607):**

```lm2
number\real\libbf\bfdec_delete(input_r)
```

**Implementation in header:** [libbf.h:422](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-422) · [LMX adapter: number.lm2:17603](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17603)

Source: [libbf.h:422](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-422) · [LMX adapter: number.lm2:17603](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17603)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_6dd19e96cf628012"></a>
## `bfdec_div`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@bfdec_t` | Arbitrary-precision decimal floating-point value. † |
| `a` | `const: @bfdec_t` | Arbitrary-precision decimal floating-point value. † |
| `b` | `const: @bfdec_t` | Arbitrary-precision decimal floating-point value. † |
| `prec` | `limb_t` | Requested arithmetic precision for the operation. † |
| `flags` | `bf_flags_t` | Rounding mode and exponent-range/representation controls encoded in bf_flags_t. † |

**LMX result type:** `int`.

```c
int bfdec_div ( bfdec_t * r , const bfdec_t * a , const bfdec_t * b , limb_t prec , bf_flags_t flags )
```

**Native result:** `int`.

**Call shape [`bfdec_div`](../number.lm2#L17207):**

```lm2
number\real\libbf\bfdec_div(input_r input_a input_b input_prec input_flags)
```

**C implementation:** [libbf.c:6901](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-6901)

Source: [libbf.h:510](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-510) · [LMX adapter: number.lm2:17185](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17185)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_edd2de0aa5e8c2c8"></a>
## `bfdec_divrem`

division and remainder.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `q` | `@bfdec_t` | Arbitrary-precision decimal floating-point value. † |
| `r` | `@bfdec_t` | Arbitrary-precision decimal floating-point value. † |
| `a` | `const: @bfdec_t` | Arbitrary-precision decimal floating-point value. † |
| `b` | `const: @bfdec_t` | Arbitrary-precision decimal floating-point value. † |
| `prec` | `limb_t` | Requested arithmetic precision for the operation. † |
| `flags` | `bf_flags_t` | Rounding mode and exponent-range/representation controls encoded in bf_flags_t. † |
| `rnd_mode` | `int` | Rounding mode for the numeric result. † |

**LMX result type:** `int`.

```c
int bfdec_divrem ( bfdec_t * q , bfdec_t * r , const bfdec_t * a , const bfdec_t * b , limb_t prec , bf_flags_t flags , int rnd_mode )
```

**Native result:** `int`.

**Call shape [`bfdec_divrem`](../number.lm2#L17083):**

```lm2
number\real\libbf\bfdec_divrem(input_q input_r input_a input_b input_prec input_flags input_rnd_mode)
```

<details>
<summary>Details from the library documentation</summary>

rnd_mode is the rounding mode for the quotient. The additional
rounding mode BF_RND_EUCLIDIAN is supported.

'q' is an integer. 'r' is rounded with prec and flags (prec can be
BF_PREC_INF).

</details>

**C implementation:** [libbf.c:6931](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-6931)

Source: [libbf.c:6923](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-6923) · [libbf.h:512](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-512) · [LMX adapter: number.lm2:17065](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17065)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_8cde6e90baae9fd4"></a>
## `bfdec_from_f`

convert a binary float to decimal float.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@bfdec_t` | Arbitrary-precision decimal floating-point value. † |
| `a` | `const: @bf_t` | Arbitrary-precision binary floating-point value. † |
| `prec` | `limb_t` | Requested arithmetic precision for the operation. † |
| `flags` | `bf_flags_t` | Rounding mode and exponent-range/representation controls encoded in bf_flags_t. † |

**LMX result type:** `int`.

```c
int bfdec_from_f ( bfdec_t * r , const bf_t * a , limb_t prec , bf_flags_t flags )
```

**Native result:** `int`.

**Call shape [`bfdec_from_f`](../number.lm2#L17100):**

```lm2
number\real\libbf\bfdec_from_f(input_r input_a input_prec input_flags)
```

**C implementation:** [libbf.c:7243](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-7243)

Source: [libbf.c:7242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-7242) · [libbf.h:526](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-526) · [LMX adapter: number.lm2:17088](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17088)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_5e8f3d6fcfbc7438"></a>
## `bfdec_ftoa`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `plen` | `@size_t` | Destination for the length of the generated numeric text. † |
| `a` | `const: @bfdec_t` | Arbitrary-precision decimal floating-point value. † |
| `prec` | `limb_t` | Requested arithmetic precision for the operation. † |
| `flags` | `bf_flags_t` | Formatting mode and options, including rounding, fixed/fractional/free format and exponential/prefix controls. † |

**LMX result type:** `@char`.

```c
char * bfdec_ftoa ( size_t * plen , const bfdec_t * a , limb_t prec , bf_flags_t flags )
```

**Native result:** `char *`.

**Call shape [`bfdec_ftoa`](../number.lm2#L17442):**

```lm2
number\real\libbf\bfdec_ftoa(input_plen input_a input_prec input_flags)
```

**C implementation:** [libbf.c:7203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-7203)

Source: [libbf.h:522](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-522) · [LMX adapter: number.lm2:17430](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17430)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_bbefd6dc01cb1250"></a>
## `bfdec_get_int32`

The rounding mode is always BF_RNDZ. Return BF_ST_OVERFLOW if there is an overflow and 0 otherwise. No memory error is possible.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pres` | `@int` | Destination for the converted native numeric value. † |
| `a` | `const: @bfdec_t` | Arbitrary-precision decimal floating-point value. † |

**LMX result type:** `int`.

```c
int bfdec_get_int32 ( int * pres , const bfdec_t * a )
```

**Native result:** `int`.

**Call shape [`bfdec_get_int32`](../number.lm2#L17359):**

```lm2
number\real\libbf\bfdec_get_int32(input_pres input_a)
```

<a id="worked-capi_bbefd6dc01cb1250"></a>
**LMX example · `bfdec_get_int32`**

Compare the result of `bfdec_get_int32` with a reference value `expected` of the same type.

```lm2
int: observed := number\real\libbf\bfdec_get_int32(pres a)
int: matches := observed = expected
```

The call runs once. On a mismatch both the actual and expected values remain available.

**C implementation:** [libbf.c:7138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-7138)

Source: [libbf.c:7136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-7136) · [libbf.h:519](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-519) · [LMX adapter: number.lm2:17350](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17350)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_260405adae2be8c3"></a>
## `bfdec_init`

decimal floating point

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `@bf_context_t` | LibBF arithmetic context providing allocation and shared arithmetic state. † |
| `r` | `@bfdec_t` | Arbitrary-precision decimal floating-point value. † |

```c
static inline void bfdec_init ( bf_context_t * s , bfdec_t * r )
```

**Native result:** `void`.

**Call shape [`bfdec_init`](../number.lm2#L16337):**

```lm2
number\real\libbf\bfdec_init(input_s input_r)
```

**Implementation in header:** [libbf.h:418](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-418) · [LMX adapter: number.lm2:16330](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16330)

Source: [libbf.h:416](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-416) · [LMX adapter: number.lm2:16330](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16330) · [libbf.h:418](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-418) · [LMX adapter: number.lm2:16330](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16330)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_1c24b4caa6fbd56d"></a>
## `bfdec_is_finite`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @bfdec_t` | Arbitrary-precision decimal floating-point value. † |

**LMX result type:** `int`.

```c
static inline int bfdec_is_finite ( const bfdec_t * a )
```

**Native result:** `int`.

**Call shape [`bfdec_is_finite`](../number.lm2#L17712):**

```lm2
number\real\libbf\bfdec_is_finite(input_a)
```

**Implementation in header:** [libbf.h:432](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-432) · [LMX adapter: number.lm2:17707](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17707)

Source: [libbf.h:432](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-432) · [LMX adapter: number.lm2:17707](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17707)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_99e98c85bda73cb1"></a>
## `bfdec_is_nan`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @bfdec_t` | Arbitrary-precision decimal floating-point value. † |

**LMX result type:** `int`.

```c
static inline int bfdec_is_nan ( const bfdec_t * a )
```

**Native result:** `int`.

**Call shape [`bfdec_is_nan`](../number.lm2#L17717):**

```lm2
number\real\libbf\bfdec_is_nan(input_a)
```

**Implementation in header:** [libbf.h:437](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-437) · [LMX adapter: number.lm2:17707](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17707)

Source: [libbf.h:437](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-437) · [LMX adapter: number.lm2:17707](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17707)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_63cae543134b0467"></a>
## `bfdec_is_zero`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @bfdec_t` | Arbitrary-precision decimal floating-point value. † |

**LMX result type:** `int`.

```c
static inline int bfdec_is_zero ( const bfdec_t * a )
```

**Native result:** `int`.

**Call shape [`bfdec_is_zero`](../number.lm2#L17722):**

```lm2
number\real\libbf\bfdec_is_zero(input_a)
```

**Implementation in header:** [libbf.h:442](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-442) · [LMX adapter: number.lm2:17707](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17707)

Source: [libbf.h:442](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-442) · [LMX adapter: number.lm2:17707](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17707)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_cc9862ef86beeb78"></a>
## `bfdec_memcpy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@bfdec_t` | Arbitrary-precision decimal floating-point value. † |
| `a` | `const: @bfdec_t` | Arbitrary-precision decimal floating-point value. † |

```c
static inline void bfdec_memcpy ( bfdec_t * r , const bfdec_t * a )
```

**Native result:** `void`.

**Call shape [`bfdec_memcpy`](../number.lm2#L17122):**

```lm2
number\real\libbf\bfdec_memcpy(input_r input_a)
```

**Implementation in header:** [libbf.h:447](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-447) · [LMX adapter: number.lm2:17116](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17116)

Source: [libbf.h:447](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-447) · [LMX adapter: number.lm2:17116](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17116)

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

**Call shape [`bfdec_move`](../number.lm2#L17627):**

```lm2
number\real\libbf\bfdec_move(input_r input_a)
```

**Implementation in header:** [libbf.h:471](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-471) · [LMX adapter: number.lm2:17621](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17621)

Source: [libbf.h:471](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-471) · [LMX adapter: number.lm2:17621](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17621)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_f0bdfa54c8acb96c"></a>
## `bfdec_mul`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@bfdec_t` | Arbitrary-precision decimal floating-point value. † |
| `a` | `const: @bfdec_t` | Arbitrary-precision decimal floating-point value. † |
| `b` | `const: @bfdec_t` | Arbitrary-precision decimal floating-point value. † |
| `prec` | `limb_t` | Requested arithmetic precision for the operation. † |
| `flags` | `bf_flags_t` | Rounding mode and exponent-range/representation controls encoded in bf_flags_t. † |

**LMX result type:** `int`.

```c
int bfdec_mul ( bfdec_t * r , const bfdec_t * a , const bfdec_t * b , limb_t prec , bf_flags_t flags )
```

**Native result:** `int`.

**Call shape [`bfdec_mul`](../number.lm2#L17216):**

```lm2
number\real\libbf\bfdec_mul(input_r input_a input_b input_prec input_flags)
```

**C implementation:** [libbf.c:6723](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-6723)

Source: [libbf.h:506](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-506) · [LMX adapter: number.lm2:17185](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17185)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_8d9f06075530acf5"></a>
## `bfdec_mul_si`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@bfdec_t` | Arbitrary-precision decimal floating-point value. † |
| `a` | `const: @bfdec_t` | Arbitrary-precision decimal floating-point value. † |
| `b1` | `int64_t` | Native integer addend or multiplier of the arbitrary-precision operand. † |
| `prec` | `limb_t` | Requested arithmetic precision for the operation. † |
| `flags` | `bf_flags_t` | Rounding mode and exponent-range/representation controls encoded in bf_flags_t. † |

**LMX result type:** `int`.

```c
int bfdec_mul_si ( bfdec_t * r , const bfdec_t * a , int64_t b1 , limb_t prec , bf_flags_t flags )
```

**Native result:** `int`.

**Call shape [`bfdec_mul_si`](../number.lm2#L17149):**

```lm2
number\real\libbf\bfdec_mul_si(input_r input_a input_b1 input_prec input_flags)
```

**C implementation:** [libbf.c:6783](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-6783)

Source: [libbf.h:508](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-508) · [LMX adapter: number.lm2:17127](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17127)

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

**Call shape [`bfdec_neg`](../number.lm2#L17612):**

```lm2
number\real\libbf\bfdec_neg(input_r)
```

<a id="worked-capi_ec0d3338f87c168e"></a>
**LMX example · `bfdec_neg`**

Count calls to `bfdec_neg` while processing the next item.

```lm2
if: hasItem
    number\real\libbf\bfdec_neg(r)
    calls += 1
```

Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

**Implementation in header:** [libbf.h:427](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-427) · [LMX adapter: number.lm2:17603](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17603)

Source: [libbf.h:427](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-427) · [LMX adapter: number.lm2:17603](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17603)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_2b573dc88d5868fd"></a>
## `bfdec_normalize_and_round`

'r' must be a finite number. Cannot fail with BF_ST_MEM_ERROR.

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

**Native result:** `int`.

**Call shape [`bfdec_normalize_and_round`](../number.lm2#L17046):**

```lm2
number\real\libbf\bfdec_normalize_and_round(input_r input_prec1 input_flags)
```

**C implementation:** [libbf.c:6509](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-6509)

Source: [libbf.c:6508](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-6508) · [libbf.h:535](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-535) · [LMX adapter: number.lm2:17036](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17036)

**Further reading:** [DevDocs: round (related C operation)](https://devdocs.io/c/numeric/math/round) · [Wikipedia: Rounding](https://en.wikipedia.org/wiki/Rounding) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_e451b242b811ff66"></a>
## `bfdec_pow_ui`

power to an integer with infinite precision

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@bfdec_t` | Arbitrary-precision decimal floating-point value. † |
| `a` | `const: @bfdec_t` | Arbitrary-precision decimal floating-point value. † |
| `b` | `limb_t` | Unsigned integer exponent of the decimal value. † |

**LMX result type:** `int`.

```c
int bfdec_pow_ui ( bfdec_t * r , const bfdec_t * a , limb_t b )
```

**Native result:** `int`.

**Call shape [`bfdec_pow_ui`](../number.lm2#L17164):**

```lm2
number\real\libbf\bfdec_pow_ui(input_r input_a input_b)
```

**C implementation:** [libbf.c:7186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-7186)

Source: [libbf.c:7185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-7185) · [libbf.h:520](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-520) · [LMX adapter: number.lm2:17154](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17154)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Exponentiation](https://en.wikipedia.org/wiki/Exponentiation) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_d518c77c391450a3"></a>
## `bfdec_print_str`

for debugging

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `const: @char` | Character data processed by this text operation. † |
| `a` | `const: @bfdec_t` | Arbitrary-precision decimal floating-point value. † |

```c
void bfdec_print_str ( const char * str , const bfdec_t * a )
```

**Native result:** `void`.

**Call shape [`bfdec_print_str`](../number.lm2#L16142):**

```lm2
number\real\libbf\bfdec_print_str(input_str input_a)
```

**C implementation:** [libbf.c:6252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-6252)

Source: [libbf.c:6251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-6251) · [libbf.h:530](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-530) · [LMX adapter: number.lm2:16135](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16135)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_5db9bb540f23fe41"></a>
## `bfdec_rem`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@bfdec_t` | Arbitrary-precision decimal floating-point value. † |
| `a` | `const: @bfdec_t` | Arbitrary-precision decimal floating-point value. † |
| `b` | `const: @bfdec_t` | Arbitrary-precision decimal floating-point value. † |
| `prec` | `limb_t` | Requested arithmetic precision for the operation. † |
| `flags` | `bf_flags_t` | Rounding mode and exponent-range/representation controls encoded in bf_flags_t. † |
| `rnd_mode` | `int` | Rounding mode for the numeric result. † |

**LMX result type:** `int`.

```c
int bfdec_rem ( bfdec_t * r , const bfdec_t * a , const bfdec_t * b , limb_t prec , bf_flags_t flags , int rnd_mode )
```

**Native result:** `int`.

**Call shape [`bfdec_rem`](../number.lm2#L17245):**

```lm2
number\real\libbf\bfdec_rem(input_r input_a input_b input_prec input_flags input_rnd_mode)
```

**C implementation:** [libbf.c:7036](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-7036)

Source: [libbf.h:514](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-514) · [LMX adapter: number.lm2:17230](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17230)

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

**Call shape [`bfdec_resize`](../number.lm2#L17031):**

```lm2
number\real\libbf\bfdec_resize(input_r input_len)
```

**Implementation in header:** [libbf.h:531](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-531) · [LMX adapter: number.lm2:17024](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17024)

Source: [libbf.h:531](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-531) · [LMX adapter: number.lm2:17024](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17024)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_a50ce035e8b8625f"></a>
## `bfdec_rint`

convert to integer (infinite precision)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@bfdec_t` | Arbitrary-precision decimal floating-point value. † |
| `rnd_mode` | `int` | Rounding mode for the numeric result. † |

**LMX result type:** `int`.

```c
int bfdec_rint ( bfdec_t * r , int rnd_mode )
```

**Native result:** `int`.

**Call shape [`bfdec_rint`](../number.lm2#L17007):**

```lm2
number\real\libbf\bfdec_rint(input_r input_rnd_mode)
```

**C implementation:** [libbf.c:7049](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-7049)

Source: [libbf.c:7048](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-7048) · [libbf.h:516](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-516) · [LMX adapter: number.lm2:16999](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16999)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_4e67051435674471"></a>
## `bfdec_round`

Cannot fail with BF_ST_MEM_ERROR.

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

**Native result:** `int`.

**Call shape [`bfdec_round`](../number.lm2#L17060):**

```lm2
number\real\libbf\bfdec_round(input_r input_prec input_flags)
```

**C implementation:** [libbf.c:6501](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-6501)

Source: [libbf.c:6500](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-6500) · [libbf.h:518](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-518) · [LMX adapter: number.lm2:17050](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17050)

**Further reading:** [DevDocs: round (related C operation)](https://devdocs.io/c/numeric/math/round) · [Wikipedia: Rounding](https://en.wikipedia.org/wiki/Rounding) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_3e68d59ab265b450"></a>
## `bfdec_set`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@bfdec_t` | Arbitrary-precision decimal floating-point value. † |
| `a` | `const: @bfdec_t` | Arbitrary-precision decimal floating-point value. † |

**LMX result type:** `int`.

```c
static inline int bfdec_set ( bfdec_t * r , const bfdec_t * a )
```

**Native result:** `int`.

**Call shape [`bfdec_set`](../number.lm2#L17112):**

```lm2
number\real\libbf\bfdec_set(input_r input_a)
```

**Implementation in header:** [libbf.h:467](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-467) · [LMX adapter: number.lm2:17105](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17105)

Source: [libbf.h:467](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-467) · [LMX adapter: number.lm2:17105](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17105)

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

**Call shape [`bfdec_set_inf`](../number.lm2#L16989):**

```lm2
number\real\libbf\bfdec_set_inf(input_r input_is_neg)
```

**Implementation in header:** [libbf.h:463](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-463) · [LMX adapter: number.lm2:16983](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16983)

Source: [libbf.h:463](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-463) · [LMX adapter: number.lm2:16983](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16983)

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

**Call shape [`bfdec_set_nan`](../number.lm2#L17617):**

```lm2
number\real\libbf\bfdec_set_nan(input_r)
```

**Implementation in header:** [libbf.h:455](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-455) · [LMX adapter: number.lm2:17603](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17603)

Source: [libbf.h:455](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-455) · [LMX adapter: number.lm2:17603](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17603)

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

**Call shape [`bfdec_set_si`](../number.lm2#L17019):**

```lm2
number\real\libbf\bfdec_set_si(input_r input_a)
```

**C implementation:** [libbf.c:6570](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-6570)

Source: [libbf.h:453](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-453) · [LMX adapter: number.lm2:17012](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17012)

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

**Call shape [`bfdec_set_ui`](../number.lm2#L17257):**

```lm2
number\real\libbf\bfdec_set_ui(input_r input_a)
```

**C implementation:** [libbf.c:6538](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-6538)

Source: [libbf.h:452](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-452) · [LMX adapter: number.lm2:17250](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17250)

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

**Call shape [`bfdec_set_zero`](../number.lm2#L16995):**

```lm2
number\real\libbf\bfdec_set_zero(input_r input_is_neg)
```

**Implementation in header:** [libbf.h:459](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-459) · [LMX adapter: number.lm2:16983](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16983)

Source: [libbf.h:459](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-459) · [LMX adapter: number.lm2:16983](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16983)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_a9964ff9e4118428"></a>
## `bfdec_sqrt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@bfdec_t` | Arbitrary-precision decimal floating-point value. † |
| `a` | `const: @bfdec_t` | Arbitrary-precision decimal floating-point value. † |
| `prec` | `limb_t` | Requested arithmetic precision for the operation. † |
| `flags` | `bf_flags_t` | Rounding mode and exponent-range/representation controls encoded in bf_flags_t. † |

**LMX result type:** `int`.

```c
int bfdec_sqrt ( bfdec_t * r , const bfdec_t * a , limb_t prec , bf_flags_t flags )
```

**Native result:** `int`.

**Call shape [`bfdec_sqrt`](../number.lm2#L17180):**

```lm2
number\real\libbf\bfdec_sqrt(input_r input_a input_prec input_flags)
```

**C implementation:** [libbf.c:7054](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-7054)

Source: [libbf.h:517](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-517) · [LMX adapter: number.lm2:17169](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17169)

**Further reading:** [DevDocs: sqrt (related C operation)](https://devdocs.io/c/numeric/math/sqrt) · [Wikipedia: Nth root](https://en.wikipedia.org/wiki/Nth_root) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_4d2a7af96201d181"></a>
## `bfdec_sub`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@bfdec_t` | Arbitrary-precision decimal floating-point value. † |
| `a` | `const: @bfdec_t` | Arbitrary-precision decimal floating-point value. † |
| `b` | `const: @bfdec_t` | Arbitrary-precision decimal floating-point value. † |
| `prec` | `limb_t` | Requested arithmetic precision for the operation. † |
| `flags` | `bf_flags_t` | Rounding mode and exponent-range/representation controls encoded in bf_flags_t. † |

**LMX result type:** `int`.

```c
int bfdec_sub ( bfdec_t * r , const bfdec_t * a , const bfdec_t * b , limb_t prec , bf_flags_t flags )
```

**Native result:** `int`.

**Call shape [`bfdec_sub`](../number.lm2#L17225):**

```lm2
number\real\libbf\bfdec_sub(input_r input_a input_b input_prec input_flags)
```

**C implementation:** [libbf.c:6716](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-6716)

Source: [libbf.h:502](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-502) · [LMX adapter: number.lm2:17185](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17185)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_4fba6d3872f296b5"></a>
## `bfdec_to_f`

convert a decimal float to binary float.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@bf_t` | Arbitrary-precision binary floating-point value. † |
| `a` | `const: @bfdec_t` | Arbitrary-precision decimal floating-point value. † |
| `prec` | `limb_t` | Requested arithmetic precision for the operation. † |
| `flags` | `bf_flags_t` | Rounding mode and exponent-range/representation controls encoded in bf_flags_t. † |

**LMX result type:** `int`.

```c
int bfdec_to_f ( bf_t * r , const bfdec_t * a , limb_t prec , bf_flags_t flags )
```

**Native result:** `int`.

**Call shape [`bfdec_to_f`](../number.lm2#L16905):**

```lm2
number\real\libbf\bfdec_to_f(input_r input_a input_prec input_flags)
```

**C implementation:** [libbf.c:7217](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-7217)

Source: [libbf.c:7216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-7216) · [libbf.h:525](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-525) · [LMX adapter: number.lm2:16893](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16893)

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

**Call shape [`clamp_int`](../number.lm2#L16083):**

```lm2
number\real\libbf\clamp_int(input_val input_min_val input_max_val)
```

**Implementation in header:** [cutils.h:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=en#line-77) · [LMX adapter: number.lm2:16074](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16074)

Source: [cutils.h:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=en#line-77) · [LMX adapter: number.lm2:16074](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16074)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_a78e57fb2a55e230"></a>
## `clz32`

WARNING: undefined if a = 0

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `uint` | Unsigned word whose leading or trailing zero bits are counted. † |

**LMX result type:** `int`.

```c
static inline int clz32 ( unsigned int a )
```

**Native result:** `int`.

**Call shape [`clz32`](../number.lm2#L17802):**

```lm2
number\real\libbf\clz32(input_a)
```

<a id="worked-capi_a78e57fb2a55e230"></a>
**LMX example · `clz32`**

How many binary digits does 37 need? Subtract the leading zeros from the 32-bit word length.

```lm2
uint: value := 37
int: digits := 32 - number\real\libbf\clz32(value)
```

The binary value 100101 takes six bits.

**Implementation in header:** [cutils.h:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=en#line-88) · [LMX adapter: number.lm2:17796](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17796)

Source: [cutils.h:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=en#line-87) · [LMX adapter: number.lm2:17796](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17796) · [cutils.h:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=en#line-88) · [LMX adapter: number.lm2:17796](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17796)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_94c0b73bb37c7b47"></a>
## `clz64`

WARNING: undefined if a = 0

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `uint64_t` | Unsigned word whose leading or trailing zero bits are counted. † |

**LMX result type:** `int`.

```c
static inline int clz64 ( uint64_t a )
```

**Native result:** `int`.

**Call shape [`clz64`](../number.lm2#L17819):**

```lm2
number\real\libbf\clz64(input_a)
```

**Implementation in header:** [cutils.h:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=en#line-94) · [LMX adapter: number.lm2:17813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17813)

Source: [cutils.h:93](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=en#line-93) · [LMX adapter: number.lm2:17813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17813) · [cutils.h:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=en#line-94) · [LMX adapter: number.lm2:17813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17813)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_aa932435fa2a5e51"></a>
## `ctz32`

WARNING: undefined if a = 0

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `uint` | Unsigned word whose leading or trailing zero bits are counted. † |

**LMX result type:** `int`.

```c
static inline int ctz32 ( unsigned int a )
```

**Native result:** `int`.

**Call shape [`ctz32`](../number.lm2#L17808):**

```lm2
number\real\libbf\ctz32(input_a)
```

**Implementation in header:** [cutils.h:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=en#line-100) · [LMX adapter: number.lm2:17796](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17796)

Source: [cutils.h:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=en#line-99) · [LMX adapter: number.lm2:17796](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17796) · [cutils.h:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=en#line-100) · [LMX adapter: number.lm2:17796](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17796)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_94c5bffbfa030b78"></a>
## `ctz64`

WARNING: undefined if a = 0

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `uint64_t` | Unsigned word whose leading or trailing zero bits are counted. † |

**LMX result type:** `int`.

```c
static inline int ctz64 ( uint64_t a )
```

**Native result:** `int`.

**Call shape [`ctz64`](../number.lm2#L17825):**

```lm2
number\real\libbf\ctz64(input_a)
```

**Implementation in header:** [cutils.h:106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=en#line-106) · [LMX adapter: number.lm2:17813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17813)

Source: [cutils.h:105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=en#line-105) · [LMX adapter: number.lm2:17813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17813) · [cutils.h:106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=en#line-106) · [LMX adapter: number.lm2:17813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17813)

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

**Call shape [`dbuf_error`](../number.lm2#L17540):**

```lm2
number\real\libbf\dbuf_error(input_s)
```

**Implementation in header:** [cutils.h:168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=en#line-168) · [LMX adapter: number.lm2:17535](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17535)

Source: [cutils.h:168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=en#line-168) · [LMX adapter: number.lm2:17535](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17535)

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

**Call shape [`dbuf_free`](../number.lm2#L17548):**

```lm2
number\real\libbf\dbuf_free(input_s)
```

**C implementation:** [cutils.c:240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.c&lang=en#line-240)

Source: [cutils.h:167](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=en#line-167) · [LMX adapter: number.lm2:17544](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17544)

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

**Call shape [`dbuf_init`](../number.lm2#L17553):**

```lm2
number\real\libbf\dbuf_init(input_s)
```

**C implementation:** [cutils.c:155](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.c&lang=en#line-155)

Source: [cutils.h:150](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=en#line-150) · [LMX adapter: number.lm2:17544](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17544)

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

**Call shape [`dbuf_init2`](../number.lm2#L16210):**

```lm2
number\real\libbf\dbuf_init2(input_s input_opaque input_realloc_func)
```

**C implementation:** [cutils.c:143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.c&lang=en#line-143)

Source: [cutils.h:151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=en#line-151) · [LMX adapter: number.lm2:16202](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16202)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_cc04122f1d3d5c9e"></a>
## `dbuf_printf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `@DynBuf` | Growable byte buffer and its allocation state. † |
| `fmt` | `const: @char` | Format string describing the conversion of values to or from text. † |
| `varargs` | `[]lmx` | Array containing the additional typed arguments for this native call. † |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

```c
int __attribute__ ( ( format ( printf , 2 , 3 ) ) ) dbuf_printf ( DynBuf * s , const char * fmt , ... )
```

**Native result:** `int )`.

**Call form `dbuf_printf`:** variadic arguments require a finite typed specialization; result: unbalanced C declarator

**C implementation:** [cutils.c:215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.c&lang=en#line-215)

Source: [cutils.h:165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=en#line-165) · [LMX description: numeric_extra_libbf.lmx:183](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnumeric_extra_libbf.lmx&lang=en#line-183)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_db5f88b4de481195"></a>
## `dbuf_put`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `@DynBuf` | Growable byte buffer and its allocation state. † |
| `data` | `const: @uint8_t` | Source bytes appended to or written into the dynamic buffer. † |
| `len` | `size_t` | Number of source bytes to copy into the dynamic buffer. † |

**LMX result type:** `int`.

```c
int dbuf_put ( DynBuf * s , const uint8_t * data , size_t len )
```

**Native result:** `int`.

**Call shape [`dbuf_put`](../number.lm2#L16197):**

```lm2
number\real\libbf\dbuf_put(input_s input_data input_len)
```

**C implementation:** [cutils.c:194](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.c&lang=en#line-194)

Source: [cutils.h:154](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=en#line-154) · [LMX adapter: number.lm2:16188](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16188)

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

**Call shape [`dbuf_put_u16`](../number.lm2#L16251):**

```lm2
number\real\libbf\dbuf_put_u16(input_s input_val)
```

**Implementation in header:** [cutils.h:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=en#line-161) · [LMX adapter: number.lm2:16244](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16244)

Source: [cutils.h:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=en#line-161) · [LMX adapter: number.lm2:16244](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16244)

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

**Call shape [`dbuf_put_u32`](../number.lm2#L16263):**

```lm2
number\real\libbf\dbuf_put_u32(input_s input_val)
```

**Implementation in header:** [cutils.h:157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=en#line-157) · [LMX adapter: number.lm2:16256](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16256)

Source: [cutils.h:157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=en#line-157) · [LMX adapter: number.lm2:16256](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16256)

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

**Call shape [`dbuf_putc`](../number.lm2#L16275):**

```lm2
number\real\libbf\dbuf_putc(input_s input_c)
```

**C implementation:** [cutils.c:205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.c&lang=en#line-205)

Source: [cutils.h:155](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=en#line-155) · [LMX adapter: number.lm2:16268](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16268)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_f5a681b15b72a573"></a>
## `dbuf_putstr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `@DynBuf` | Growable byte buffer and its allocation state. † |
| `str` | `const: @char` | Character data processed by this text operation. † |

**LMX result type:** `int`.

```c
int dbuf_putstr ( DynBuf * s , const char * str )
```

**Native result:** `int`.

**Call shape [`dbuf_putstr`](../number.lm2#L16183):**

```lm2
number\real\libbf\dbuf_putstr(input_s input_str)
```

**C implementation:** [cutils.c:210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.c&lang=en#line-210)

Source: [cutils.h:156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=en#line-156) · [LMX adapter: number.lm2:16176](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16176)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_ba894702a7d1b1cf"></a>
## `dbuf_realloc`

return < 0 if error

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `@DynBuf` | Growable byte buffer and its allocation state. † |
| `new_size` | `size_t` | Required dynamic-buffer capacity in bytes. † |

**LMX result type:** `int`.

```c
int dbuf_realloc ( DynBuf * s , size_t new_size )
```

**Native result:** `int`.

**Call shape [`dbuf_realloc`](../number.lm2#L16223):**

```lm2
number\real\libbf\dbuf_realloc(input_s input_new_size)
```

**C implementation:** [cutils.c:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.c&lang=en#line-161)

Source: [cutils.c:160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.c&lang=en#line-160) · [cutils.h:152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=en#line-152) · [LMX adapter: number.lm2:16215](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16215)

**Further reading:** [DevDocs: realloc (related C operation)](https://devdocs.io/c/memory/realloc) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_089d2c3ccf35cb00"></a>
## `dbuf_write`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `@DynBuf` | Growable byte buffer and its allocation state. † |
| `offset` | `size_t` | Byte offset in the destination dynamic buffer. † |
| `data` | `const: @uint8_t` | Source bytes appended to or written into the dynamic buffer. † |
| `len` | `size_t` | Number of source bytes to copy into the dynamic buffer. † |

**LMX result type:** `int`.

```c
int dbuf_write ( DynBuf * s , size_t offset , const uint8_t * data , size_t len )
```

**Native result:** `int`.

**Call shape [`dbuf_write`](../number.lm2#L16239):**

```lm2
number\real\libbf\dbuf_write(input_s input_offset input_data input_len)
```

**C implementation:** [cutils.c:182](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.c&lang=en#line-182)

Source: [cutils.h:153](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=en#line-153) · [LMX adapter: number.lm2:16228](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16228)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_b2b9719a77e881b7"></a>
## `get_u16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tab` | `const: @uint8_t` | Input byte storage from which the native-width integer is loaded. † |

**LMX result type:** `uint32_t`.

```c
static inline uint32_t get_u16 ( const uint8_t * tab )
```

**Native result:** `uint32_t`.

**Call shape [`get_u16`](../number.lm2#L16038):**

```lm2
number\real\libbf\get_u16(input_tab)
```

**Implementation in header:** [cutils.h:129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=en#line-129) · [LMX adapter: number.lm2:16033](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16033)

Source: [cutils.h:129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=en#line-129) · [LMX adapter: number.lm2:16033](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16033)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_a1bf1a3f0c71b441"></a>
## `get_u32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tab` | `const: @uint8_t` | Input byte storage from which the native-width integer is loaded. † |

**LMX result type:** `uint32_t`.

```c
static inline uint32_t get_u32 ( const uint8_t * tab )
```

**Native result:** `uint32_t`.

**Call shape [`get_u32`](../number.lm2#L16043):**

```lm2
number\real\libbf\get_u32(input_tab)
```

**Implementation in header:** [cutils.h:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=en#line-119) · [LMX adapter: number.lm2:16033](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16033)

Source: [cutils.h:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=en#line-119) · [LMX adapter: number.lm2:16033](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16033)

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

**Call shape [`max_int`](../number.lm2#L16055):**

```lm2
number\real\libbf\max_int(input_a input_b)
```

**Implementation in header:** [cutils.h:61](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=en#line-61) · [LMX adapter: number.lm2:16048](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16048)

Source: [cutils.h:61](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=en#line-61) · [LMX adapter: number.lm2:16048](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16048)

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

**Call shape [`min_int`](../number.lm2#L16061):**

```lm2
number\real\libbf\min_int(input_a input_b)
```

**Implementation in header:** [cutils.h:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=en#line-69) · [LMX adapter: number.lm2:16048](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16048)

Source: [cutils.h:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=en#line-69) · [LMX adapter: number.lm2:16048](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16048)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_8312182933c41b88"></a>
## `mp_add`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `res` | `@limb_t` | Output n-limb sum of op1, op2 and the incoming carry; the final carry is returned separately. † |
| `op1` | `const: @limb_t` | Input n-limb unsigned addend, stored from the least significant limb upwards. † |
| `op2` | `const: @limb_t` | Input n-limb unsigned addend, stored from the least significant limb upwards. † |
| `n` | `limb_t` | Number of machine-word limbs in the operand array. † |
| `carry` | `limb_t` | Incoming carry added to the least significant limb of the sum. † |

**LMX result type:** `limb_t`.

```c
limb_t mp_add ( limb_t * res , const limb_t * op1 , const limb_t * op2 , limb_t n , limb_t carry )
```

**Native result:** `limb_t`.

**Call shape [`mp_add`](../number.lm2#L17405):**

```lm2
number\real\libbf\mp_add(input_res input_op1 input_op2 input_n input_carry)
```

**C implementation:** [libbf.c:1042](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-1042)

Source: [libbf.h:393](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-393) · [LMX adapter: number.lm2:17392](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17392)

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

**Call shape [`mp_add_ui`](../number.lm2#L17387):**

```lm2
number\real\libbf\mp_add_ui(input_tab input_b input_n)
```

**C implementation:** [libbf.c:1060](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-1060)

Source: [libbf.h:395](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-395) · [LMX adapter: number.lm2:17378](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17378)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_cdfa10d0667a4a68"></a>
## `mp_mul`

XXX: change API so that result can be allocated

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `@bf_context_t` | LibBF arithmetic context providing allocation and shared arithmetic state. † |
| `result` | `@limb_t` | Output product storage for op1_size + op2_size machine-word limbs. † |
| `op1` | `const: @limb_t` | Input multi-limb unsigned factor, with its length supplied by the corresponding op1_size or op2_size. † |
| `op1_size` | `limb_t` | Length or extent of the data referenced by `op1`. † |
| `op2` | `const: @limb_t` | Input multi-limb unsigned factor, with its length supplied by the corresponding op1_size or op2_size. † |
| `op2_size` | `limb_t` | Length or extent of the data referenced by `op2`. † |

**LMX result type:** `int`.

```c
int mp_mul ( bf_context_t * s , limb_t * result , const limb_t * op1 , limb_t op1_size , const limb_t * op2 , limb_t op2_size )
```

**Native result:** `int`.

**Call shape [`mp_mul`](../number.lm2#L16379):**

```lm2
number\real\libbf\mp_mul(input_s input_result input_op1 input_op1_size input_op2 input_op2_size)
```

**C implementation:** [libbf.c:1194](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-1194)

Source: [libbf.c:1193](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-1193) · [libbf.h:390](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-390) · [LMX adapter: number.lm2:16361](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16361)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_5bbfe1a319d1ffab"></a>
## `mp_print_str`

the following functions are exported for testing only.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `const: @char` | Character data processed by this text operation. † |
| `tab` | `const: @limb_t` | Input multi-limb integer to print in hexadecimal, with low-order limbs first in memory. † |
| `n` | `limb_t` | Number of machine-word limbs in the operand array. † |

```c
void mp_print_str ( const char * str , const limb_t * tab , limb_t n )
```

**Native result:** `void`.

**Call shape [`mp_print_str`](../number.lm2#L16156):**

```lm2
number\real\libbf\mp_print_str(input_str input_tab input_n)
```

**C implementation:** [libbf.c:703](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-703)

Source: [libbf.h:381](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-381) · [LMX adapter: number.lm2:16147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16147) · [libbf.h:382](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-382) · [LMX adapter: number.lm2:16147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16147)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_e648f88c0ca0576a"></a>
## `mp_recip`

compute r=B^(2*n)/a such as a*r < B^(2*n) < a*r + 2 with n >= 1. 'a' has n limbs with a[n-1] >= B/2 and 'r' has n+1 limbs with r[n] = 1.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `@bf_context_t` | LibBF arithmetic context providing allocation and shared arithmetic state. † |
| `tabr` | `@limb_t` | Output n+1-limb scaled reciprocal approximation used by the multi-precision division algorithm. † |
| `taba` | `const: @limb_t` | Normalized n-limb divisor whose most significant limb is at least half the limb radix. † |
| `n` | `limb_t` | Number of machine-word limbs in the operand array. † |

**LMX result type:** `int`.

```c
int mp_recip ( bf_context_t * s , limb_t * tabr , const limb_t * taba , limb_t n )
```

**Native result:** `int`.

**Call shape [`mp_recip`](../number.lm2#L16356):**

```lm2
number\real\libbf\mp_recip(input_s input_tabr input_taba input_n)
```

<details>
<summary>Details from the library documentation</summary>

See Modern Computer Arithmetic by Richard P. Brent and Paul
Zimmermann, algorithm 3.5

</details>

**C implementation:** [libbf.c:1367](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-1367)

Source: [libbf.c:1362](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-1362) · [libbf.h:397](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-397) · [LMX adapter: number.lm2:16342](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16342)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_f9f1ec93d6bc034e"></a>
## `mp_sqrtrem`

Algorithm from the article "Karatsuba Square Root" by Paul Zimmermann and inspirated from its GMP implementation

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

**Native result:** `int`.

**Call shape [`mp_sqrtrem`](../number.lm2#L16397):**

```lm2
number\real\libbf\mp_sqrtrem(input_s input_tabs input_taba input_n)
```

**C implementation:** [libbf.c:2069](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-2069)

Source: [libbf.c:2067](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-2067) · [libbf.h:396](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-396) · [LMX adapter: number.lm2:16384](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16384)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Nth root](https://en.wikipedia.org/wiki/Nth_root) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_4700be90f5073a78"></a>
## `pstrcat`

strcat and truncate.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buf` | `@char` | Destination string buffer for bounded copy or concatenation. † |
| `buf_size` | `int` | Length or extent of the data referenced by `buf`. † |
| `s` | `const: @char` | Zero-terminated string appended to the destination. † |

**LMX result type:** `@char`.

```c
char * pstrcat ( char * buf , int buf_size , const char * s )
```

**Native result:** `char *`.

**Call shape [`pstrcat`](../number.lm2#L17272):**

```lm2
number\real\libbf\pstrcat(input_buf input_buf_size input_s)
```

**C implementation:** [cutils.c:48](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.c&lang=en#line-48)

Source: [cutils.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.c&lang=en#line-47) · [cutils.h:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=en#line-58) · [LMX adapter: number.lm2:17262](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17262)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_4b70cc672378faa6"></a>
## `pstrcpy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buf` | `@char` | Destination string buffer for bounded copy or concatenation. † |
| `buf_size` | `int` | Length or extent of the data referenced by `buf`. † |
| `str` | `const: @char` | Character data processed by this text operation. † |

```c
void pstrcpy ( char * buf , int buf_size , const char * str )
```

**Native result:** `void`.

**Call shape [`pstrcpy`](../number.lm2#L17284):**

```lm2
number\real\libbf\pstrcpy(input_buf input_buf_size input_str)
```

**C implementation:** [cutils.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.c&lang=en#line-30)

Source: [cutils.h:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=en#line-57) · [LMX adapter: number.lm2:17276](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17276)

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

**Call shape [`put_u16`](../number.lm2#L17501):**

```lm2
number\real\libbf\put_u16(input_tab input_val)
```

**Implementation in header:** [cutils.h:134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=en#line-134) · [LMX adapter: number.lm2:17495](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17495)

Source: [cutils.h:134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=en#line-134) · [LMX adapter: number.lm2:17495](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17495)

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

**Call shape [`put_u32`](../number.lm2#L17512):**

```lm2
number\real\libbf\put_u32(input_tab input_val)
```

**Implementation in header:** [cutils.h:124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=en#line-124) · [LMX adapter: number.lm2:17506](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17506)

Source: [cutils.h:124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=en#line-124) · [LMX adapter: number.lm2:17506](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17506)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_e4216f6ad082ba4b"></a>
## `strstart`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `const: @char` | Character data processed by this text operation. † |
| `val` | `const: @char` | Prefix string to test against the input string. † |
| `ptr` | `const: @@char` | Destination for a pointer just past the matched prefix. † |

**LMX result type:** `int`.

```c
int strstart ( const char * str , const char * val , const char * * ptr )
```

**Native result:** `int`.

**Call shape [`strstart`](../number.lm2#L16118):**

```lm2
number\real\libbf\strstart(input_str input_val input_ptr)
```

**C implementation:** [cutils.c:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.c&lang=en#line-57)

Source: [cutils.h:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=en#line-59) · [LMX adapter: number.lm2:16109](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16109)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_d828f607eb066697"></a>
## `unicode_from_utf8`

return -1 if error. *pp is not updated in this case. max_len must be >= 1.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `const: @uint8_t` | Input UTF-8 byte sequence containing the next code point. † |
| `max_len` | `int` | Maximum readable input byte count. † |
| `pp` | `const: @@uint8_t` | Destination for the input pointer advanced past the decoded code point. † |

**LMX result type:** `int`.

```c
int unicode_from_utf8 ( const uint8_t * p , int max_len , const uint8_t * * pp )
```

**Native result:** `int`.

**Call shape [`unicode_from_utf8`](../number.lm2#L16171):**

```lm2
number\real\libbf\unicode_from_utf8(input_p input_max_len input_pp)
```

**C implementation:** [cutils.c:104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.c&lang=en#line-104)

Source: [cutils.c:102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.c&lang=en#line-102) · [cutils.h:176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=en#line-176) · [LMX adapter: number.lm2:16161](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16161)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)


<a id="method-capi_d7e23a9e8940c7b4"></a>
## `unicode_to_utf8`

Note: at most 21 bits are encoded. At most UTF8_CHAR_LEN_MAX bytes are output.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buf` | `@uint8_t` | Output bytes for the encoded Unicode code point. † |
| `c` | `uint` | Unicode code point to encode as UTF-8. † |

**LMX result type:** `int`.

```c
int unicode_to_utf8 ( uint8_t * buf , unsigned int c )
```

**Native result:** `int`.

**Call shape [`unicode_to_utf8`](../number.lm2#L17490):**

```lm2
number\real\libbf\unicode_to_utf8(input_buf input_c)
```

**C implementation:** [cutils.c:75](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.c&lang=en#line-75)

Source: [cutils.c:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.c&lang=en#line-73) · [cutils.h:175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=en#line-175) · [LMX adapter: number.lm2:17482](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17482)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)
