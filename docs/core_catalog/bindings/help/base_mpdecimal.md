# base:mpdecimal — method reference

Pinned source version: `4.0.1`. License: BSD-2-Clause.

<a id="example"></a>
## LMX example · `mpd_radix`

How much does a digit 1 contribute two places to the left of the units place? Ask mpdecimal for its radix.

```lm2
HundredsPlace:
    return: long
    run:
        long: base := number\decimal\mpdecimal\radix()
        return: base * base
```

The radix is 10. Moving left twice multiplies the place value by 10 twice, giving 100.

[`mpd_radix`](#method-capi_f065b1982630f0cd)

## Practical examples

- [Rounding a monetary amount to cents](#scenario-more_science_round_money_to_cents)

## Function examples

[`mpd_digits_to_size`](#worked-capi_d2ebf9001f6855f8) · [`mpd_exp_digits`](#worked-capi_fae44d789ee3a2fa) · [`mpd_qnew_size`](#worked-capi_745e861197f94930) · [`mpd_qshiftr_inplace`](#worked-capi_749f22bbac3b28ab)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_54c0703bc5f4dc8d"></a>
## `mpd_abs`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving the absolute value of a. The stored numeric value is replaced by the result. |
| `a` | `const: @mpd_t` | [in] Decimal input used to compute the absolute value of a. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_abs ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_abs`](../number.lm2#L9760):**

```lm2
number\decimal\mpdecimal\abs(input_result input_a input_ctx)
```

**C implementation:** [mpsignal.c:457](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-457)

Source: [mpdecimal.h.in:597](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-597) · [LMX adapter: number.lm2:9750](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9750) · [mpsignal.c:457](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-457) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:9750](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9750)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_d83777c31763d2b4"></a>
## `mpd_abs_uint`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @mpd_t` | [in] Decimal value whose absolute magnitude is converted to the returned unsigned native integer; the sign is ignored. Nonintegral, special or out-of-range values report an invalid-operation condition. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

**LMX result type:** `mpd_uint_t`.

```c
mpd_uint_t mpd_abs_uint ( const mpd_t * a , mpd_context_t * ctx )
```

**Native result:** `mpd_uint_t`.

**Call shape [`mpd_abs_uint`](../number.lm2#L7261):**

```lm2
number\decimal\mpdecimal\abs_uint(input_a input_ctx)
```

**C implementation:** [mpsignal.c:289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-289)

Source: [mpdecimal.h.in:574](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-574) · [LMX adapter: number.lm2:7251](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7251) · [mpsignal.c:289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-289) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:7251](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7251)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_d87a24f4dd762bd7"></a>
## `mpd_add`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination whose value is replaced with a + b, rounded according to ctx. Supply decimal storage such as an object returned by mpd_qnew or mpd_new; its previous numeric value is not an operand. |
| `a` | `const: @mpd_t` | [in] First decimal addend. |
| `b` | `const: @mpd_t` | [in] Second decimal addend. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic settings for precision, exponent limits, rounding and clamp. The operation also ORs its condition flags into ctx.status and invokes the trap handler for conditions selected by ctx.traps. |

```c
void mpd_add ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_add`](../number.lm2#L9530):**

```lm2
number\decimal\mpdecimal\add(input_result input_a input_b input_ctx)
```

**C implementation:** [mpsignal.c:495](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-495)

Source: [mpdecimal.h.in:601](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-601) · [LMX adapter: number.lm2:9517](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9517) · [mpsignal.c:494](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-494) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-203) · [LMX adapter: number.lm2:9517](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9517) · [context.c:277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=en#line-277) · [mpalloc.c:180](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpalloc.c&lang=en#line-180)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_68ad8e1a4e9c673c"></a>
## `mpd_add_i32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a + b. The stored numeric value is replaced by the result. |
| `a` | `const: @mpd_t` | [in] First addend. |
| `b` | `int32_t` | [in] Second addend. This entry point receives b as a native integer and converts it to decimal for the arithmetic. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_add_i32 ( mpd_t * result , const mpd_t * a , int32_t b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_add_i32`](../number.lm2#L8165):**

```lm2
number\decimal\mpdecimal\add_i32(input_result input_a input_b input_ctx)
```

**C implementation:** [mpsignal.c:519](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-519)

Source: [mpdecimal.h.in:603](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-603) · [LMX adapter: number.lm2:8152](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8152) · [mpsignal.c:519](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-519) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:8152](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8152)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_ff35a1f3c059c417"></a>
## `mpd_add_i64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a + b. The stored numeric value is replaced by the result. |
| `a` | `const: @mpd_t` | [in] First addend. |
| `b` | `int64_t` | [in] Second addend. This entry point receives b as a native integer and converts it to decimal for the arithmetic. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_add_i64 ( mpd_t * result , const mpd_t * a , int64_t b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_add_i64`](../number.lm2#L8280):**

```lm2
number\decimal\mpdecimal\add_i64(input_result input_a input_b input_ctx)
```

**C implementation:** [mpsignal.c:528](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-528)

Source: [mpdecimal.h.in:651](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-651) · [LMX adapter: number.lm2:8267](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8267) · [mpsignal.c:528](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-528) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:8267](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8267)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_5ab9787ad4aaa6f6"></a>
## `mpd_add_ssize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a + b. The stored numeric value is replaced by the result. |
| `a` | `const: @mpd_t` | [in] First addend. |
| `b` | `mpd_ssize_t` | [in] Second addend. This entry point receives b as a native integer and converts it to decimal for the arithmetic. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_add_ssize ( mpd_t * result , const mpd_t * a , mpd_ssize_t b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_add_ssize`](../number.lm2#L8454):**

```lm2
number\decimal\mpdecimal\add_ssize(input_result input_a input_b input_ctx)
```

**C implementation:** [mpsignal.c:511](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-511)

Source: [mpdecimal.h.in:602](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-602) · [LMX adapter: number.lm2:8441](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8441) · [mpsignal.c:511](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-511) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:8441](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8441)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_934ac655faad512b"></a>
## `mpd_add_u32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a + b. The stored numeric value is replaced by the result. |
| `a` | `const: @mpd_t` | [in] First addend. |
| `b` | `uint32_t` | [in] Second addend. This entry point receives b as a native integer and converts it to decimal for the arithmetic. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_add_u32 ( mpd_t * result , const mpd_t * a , uint32_t b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_add_u32`](../number.lm2#L10071):**

```lm2
number\decimal\mpdecimal\add_u32(input_result input_a input_b input_ctx)
```

**C implementation:** [mpsignal.c:545](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-545)

Source: [mpdecimal.h.in:605](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-605) · [LMX adapter: number.lm2:10058](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10058) · [mpsignal.c:545](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-545) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:10058](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10058)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_d6030886b3dd0a2d"></a>
## `mpd_add_u64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a + b. The stored numeric value is replaced by the result. |
| `a` | `const: @mpd_t` | [in] First addend. |
| `b` | `uint64_t` | [in] Second addend. This entry point receives b as a native integer and converts it to decimal for the arithmetic. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_add_u64 ( mpd_t * result , const mpd_t * a , uint64_t b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_add_u64`](../number.lm2#L10186):**

```lm2
number\decimal\mpdecimal\add_u64(input_result input_a input_b input_ctx)
```

**C implementation:** [mpsignal.c:554](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-554)

Source: [mpdecimal.h.in:652](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-652) · [LMX adapter: number.lm2:10173](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10173) · [mpsignal.c:554](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-554) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:10173](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10173)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_47dc88f2ac17b13d"></a>
## `mpd_add_uint`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a + b. The stored numeric value is replaced by the result. |
| `a` | `const: @mpd_t` | [in] First addend. |
| `b` | `mpd_uint_t` | [in] Second addend. This entry point receives b as a native integer and converts it to decimal for the arithmetic. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_add_uint ( mpd_t * result , const mpd_t * a , mpd_uint_t b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_add_uint`](../number.lm2#L8674):**

```lm2
number\decimal\mpdecimal\add_uint(input_result input_a input_b input_ctx)
```

**C implementation:** [mpsignal.c:537](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-537)

Source: [mpdecimal.h.in:604](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-604) · [LMX adapter: number.lm2:8661](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8661) · [mpsignal.c:537](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-537) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:8661](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8661)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_05f50e34b898f9de"></a>
## `mpd_addstatus_raise`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@mpd_context_t` | Decimal arithmetic context: precision, exponent limits, rounding mode, traps and status flags. |
| `flags` | `uint32_t` | Decimal condition bits to record and, for the signaling entry point, test against enabled traps. † |

```c
void mpd_addstatus_raise ( mpd_context_t * ctx , uint32_t flags )
```

**Native result:** `void`.

**Call shape [`mpd_addstatus_raise`](../number.lm2#L7527):**

```lm2
number\decimal\mpdecimal\addstatus_raise(input_ctx input_flags)
```

**C implementation:** [context.c:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=en#line-278)

Source: [mpdecimal.h.in:293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-293) · [LMX adapter: number.lm2:7519](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7519) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-203) · [LMX adapter: number.lm2:7519](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7519)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_5115331037ec5e03"></a>
## `mpd_adjexp`

Adjusted exponent

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `const: @mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |

**LMX result type:** `mpd_ssize_t`.

```c
mpd_ssize_t mpd_adjexp ( const mpd_t * dec )
```

**Native result:** `mpd_ssize_t`.

**Call shape [`mpd_adjexp`](../number.lm2#L11129):**

```lm2
number\decimal\mpdecimal\adjexp(input_dec)
```

**C implementation:** [mpdecimal.c:201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-201)

Source: [mpdecimal.c:199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-199) · [mpdecimal.h.in:678](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-678) · [LMX adapter: number.lm2:11122](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-11122) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:11122](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-11122)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_5b44749eaae8e04f"></a>
## `mpd_alloc`

malloc with overflow checking

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `nmemb` | `mpd_size_t` | Number of allocation elements. † |
| `size` | `mpd_size_t` | Size of each allocation element in bytes. † |

**LMX result type:** `@`.

```c
void * mpd_alloc ( mpd_size_t nmemb , mpd_size_t size )
```

**Native result:** `void *`.

**Call shape [`mpd_alloc`](../number.lm2#L10640):**

```lm2
number\decimal\mpdecimal\alloc(input_nmemb input_size)
```

**C implementation:** [mpalloc.c:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpalloc.c&lang=en#line-81)

Source: [mpalloc.c:79](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpalloc.c&lang=en#line-79) · [mpdecimal.h.in:780](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-780) · [LMX adapter: number.lm2:10633](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10633)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_76fc50d7bdb2d43c"></a>
## `mpd_and`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving the digitwise logical AND of a and b. The stored numeric value is replaced by the result. |
| `a` | `const: @mpd_t` | [in] First logical decimal operand: nonnegative, exponent zero, and coefficient digits 0 or 1. |
| `b` | `const: @mpd_t` | [in] Second logical decimal operand: nonnegative, exponent zero, and coefficient digits 0 or 1. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_and ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_and`](../number.lm2#L9542):**

```lm2
number\decimal\mpdecimal\and(input_result input_a input_b input_ctx)
```

**C implementation:** [mpsignal.c:324](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-324)

Source: [mpdecimal.h.in:581](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-581) · [LMX adapter: number.lm2:9517](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9517) · [mpsignal.c:324](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-324) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:9517](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9517)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_2be2cd5f09d47060"></a>
## `mpd_arith_sign`

1 if dec is positive, -1 if dec is negative

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `const: @mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |

**LMX result type:** `int`.

```c
int mpd_arith_sign ( const mpd_t * dec )
```

**Native result:** `int`.

**Call shape [`mpd_arith_sign`](../number.lm2#L10964):**

```lm2
number\decimal\mpdecimal\arith_sign(input_dec)
```

**C implementation:** [mpdecimal.c:391](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-391)

Source: [mpdecimal.c:389](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-389) · [mpdecimal.h.in:717](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-717) · [LMX adapter: number.lm2:10957](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10957) · [mpdecimal.h.in:718](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-718) · [LMX adapter: number.lm2:10957](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10957) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:10957](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10957)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_a40066e5124980e8"></a>
## `mpd_as_uint128_triple`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |

**LMX result type:** `mpd_uint128_triple_t`.

```c
mpd_uint128_triple_t mpd_as_uint128_triple ( const mpd_t * a )
```

**Native result:** `mpd_uint128_triple_t`.

**Call shape [`mpd_as_uint128_triple`](../number.lm2#L10911):**

```lm2
number\decimal\mpdecimal\as_uint128_triple(input_a)
```

**C implementation:** [mpdecimal.c:9140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-9140)

Source: [mpdecimal.h.in:346](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-346) · [LMX adapter: number.lm2:10905](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10905) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:10905](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10905)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_1fa56f95eb64471d"></a>
## `mpd_basiccontext`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@mpd_context_t` | Decimal arithmetic context: precision, exponent limits, rounding mode, traps and status flags. |

```c
void mpd_basiccontext ( mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_basiccontext`](../number.lm2#L11197):**

```lm2
number\decimal\mpdecimal\basiccontext(input_ctx)
```

**C implementation:** [context.c:114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=en#line-114)

Source: [mpdecimal.h.in:273](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-273) · [LMX adapter: number.lm2:11192](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-11192) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-203) · [LMX adapter: number.lm2:11192](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-11192)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_c6b7d5595383d43f"></a>
## `mpd_calloc`

calloc with overflow checking

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `nmemb` | `mpd_size_t` | Number of allocation elements. † |
| `size` | `mpd_size_t` | Size of each allocation element in bytes. † |

**LMX result type:** `@`.

```c
void * mpd_calloc ( mpd_size_t nmemb , mpd_size_t size )
```

**Native result:** `void *`.

**Call shape [`mpd_calloc`](../number.lm2#L10647):**

```lm2
number\decimal\mpdecimal\calloc(input_nmemb input_size)
```

**C implementation:** [mpalloc.c:95](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpalloc.c&lang=en#line-95)

Source: [mpalloc.c:93](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpalloc.c&lang=en#line-93) · [mpdecimal.h.in:781](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-781) · [LMX adapter: number.lm2:10633](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10633)

**Further reading:** [DevDocs: calloc (related C operation)](https://devdocs.io/c/memory/calloc) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_bedc06eac1fdc8ca"></a>
## `mpd_callocfunc_em`

emulate calloc if it is not available

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `nmemb` | `size_t` | Number of allocation elements. † |
| `size` | `size_t` | Size of each allocation element in bytes. † |

**LMX result type:** `@`.

```c
void * mpd_callocfunc_em ( size_t nmemb , size_t size )
```

**Native result:** `void *`.

**Call shape [`mpd_callocfunc_em`](../number.lm2#L11353):**

```lm2
number\decimal\mpdecimal\callocfunc_em(input_nmemb input_size)
```

**C implementation:** [mpalloc.c:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpalloc.c&lang=en#line-56)

Source: [mpalloc.c:54](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpalloc.c&lang=en#line-54) · [mpdecimal.h.in:778](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-778) · [LMX adapter: number.lm2:11346](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-11346)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_0f5a5ffbe62022d2"></a>
## `mpd_canonical`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `a` | `const: @mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `ctx` | `@mpd_context_t` | Decimal arithmetic context: precision, exponent limits, rounding mode, traps and status flags. |

```c
void mpd_canonical ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_canonical`](../number.lm2#L9770):**

```lm2
number\decimal\mpdecimal\canonical(input_result input_a input_ctx)
```

**C implementation:** [mpsignal.c:341](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-341)

Source: [mpdecimal.h.in:583](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-583) · [LMX adapter: number.lm2:9750](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9750) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:9750](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9750) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-203) · [LMX adapter: number.lm2:9750](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9750)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_1f59d9a8652c9d20"></a>
## `mpd_ceil`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving the least integral value not less than a. The stored numeric value is replaced by the result. |
| `a` | `const: @mpd_t` | [in] Decimal input used to compute the least integral value not less than a. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_ceil ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_ceil`](../number.lm2#L9779):**

```lm2
number\decimal\mpdecimal\ceil(input_result input_a input_ctx)
```

**C implementation:** [mpsignal.c:945](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-945)

Source: [mpdecimal.h.in:647](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-647) · [LMX adapter: number.lm2:9750](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9750) · [mpsignal.c:945](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-945) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:9750](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9750)

**Further reading:** [DevDocs: ceil (related C operation)](https://devdocs.io/c/numeric/math/ceil) · [Wikipedia: Rounding](https://en.wikipedia.org/wiki/Rounding) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_fc7cb7e461644a1c"></a>
## `mpd_check_nan`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `a` | `const: @mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `ctx` | `@mpd_context_t` | Decimal arithmetic context: precision, exponent limits, rounding mode, traps and status flags. |

**LMX result type:** `int`.

```c
int mpd_check_nan ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Native result:** `int`.

**Call shape [`mpd_check_nan`](../number.lm2#L9746):**

```lm2
number\decimal\mpdecimal\check_nan(input_result input_a input_ctx)
```

**C implementation:** [mpsignal.c:96](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-96)

Source: [mpdecimal.h.in:556](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-556) · [LMX adapter: number.lm2:9734](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9734) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:9734](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9734) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-203) · [LMX adapter: number.lm2:9734](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9734)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_238596d59f321874"></a>
## `mpd_check_nans`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `a` | `const: @mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `b` | `const: @mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `ctx` | `@mpd_context_t` | Decimal arithmetic context: precision, exponent limits, rounding mode, traps and status flags. |

**LMX result type:** `int`.

```c
int mpd_check_nans ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Native result:** `int`.

**Call shape [`mpd_check_nans`](../number.lm2#L9489):**

```lm2
number\decimal\mpdecimal\check_nans(input_result input_a input_b input_ctx)
```

**C implementation:** [mpsignal.c:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-107)

Source: [mpdecimal.h.in:557](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-557) · [LMX adapter: number.lm2:9475](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9475) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:9475](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9475) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-203) · [LMX adapter: number.lm2:9475](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9475)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_210e99190114787b"></a>
## `mpd_class`

Class of an operand. Returns a pointer to the constant name.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `ctx` | `const: @mpd_context_t` | Decimal arithmetic context: precision, exponent limits, rounding mode, traps and status flags. |

**LMX result type:** `const: @char`.

```c
const char * mpd_class ( const mpd_t * a , const mpd_context_t * ctx )
```

**Native result:** `const char *`.

**Call shape [`mpd_class`](../number.lm2#L7128):**

```lm2
number\decimal\mpdecimal\class(input_a input_ctx)
```

**C implementation:** [mpdecimal.c:2770](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2770)

Source: [mpdecimal.c:2768](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2768) · [mpdecimal.h.in:436](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-436) · [LMX adapter: number.lm2:7118](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7118) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:7118](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7118) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-203) · [LMX adapter: number.lm2:7118](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7118)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_3ab4989bee4c367e"></a>
## `mpd_clear_flags`

Clear flags, preserving memory attributes.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |

```c
void mpd_clear_flags ( mpd_t * result )
```

**Native result:** `void`.

**Call shape [`mpd_clear_flags`](../number.lm2#L11241):**

```lm2
number\decimal\mpdecimal\clear_flags(input_result)
```

**C implementation:** [mpdecimal.c:725](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-725)

Source: [mpdecimal.c:723](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-723) · [mpdecimal.h.in:749](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-749) · [LMX adapter: number.lm2:11235](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-11235) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:11235](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-11235)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_f8f815a30849e2a4"></a>
## `mpd_cmp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `b` | `const: @mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `ctx` | `@mpd_context_t` | Decimal arithmetic context: precision, exponent limits, rounding mode, traps and status flags. |

**LMX result type:** `int`.

```c
int mpd_cmp ( const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Native result:** `int`.

**Call shape [`mpd_cmp`](../number.lm2#L7189):**

```lm2
number\decimal\mpdecimal\cmp(input_a input_b input_ctx)
```

**C implementation:** [mpsignal.c:465](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-465)

Source: [mpdecimal.h.in:598](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-598) · [LMX adapter: number.lm2:7178](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7178) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:7178](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7178) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-203) · [LMX adapter: number.lm2:7178](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7178)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_8889ab3be814e46d"></a>
## `mpd_cmp_total`

Compare the operands using a total order.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `b` | `const: @mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |

**LMX result type:** `int`.

```c
int mpd_cmp_total ( const mpd_t * a , const mpd_t * b )
```

**Native result:** `int`.

**Call shape [`mpd_cmp_total`](../number.lm2#L10936):**

```lm2
number\decimal\mpdecimal\cmp_total(input_a input_b)
```

**C implementation:** [mpdecimal.c:2381](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2381)

Source: [mpdecimal.c:2379](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2379) · [mpdecimal.h.in:463](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-463) · [LMX adapter: number.lm2:10927](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10927) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:10927](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10927)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_cf962dd08bc51b90"></a>
## `mpd_cmp_total_mag`

Compare the magnitude of the operands using a total order.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `b` | `const: @mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |

**LMX result type:** `int`.

```c
int mpd_cmp_total_mag ( const mpd_t * a , const mpd_t * b )
```

**Native result:** `int`.

**Call shape [`mpd_cmp_total_mag`](../number.lm2#L10945):**

```lm2
number\decimal\mpdecimal\cmp_total_mag(input_a input_b)
```

**C implementation:** [mpdecimal.c:2444](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2444)

Source: [mpdecimal.c:2442](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2442) · [mpdecimal.h.in:464](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-464) · [LMX adapter: number.lm2:10927](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10927) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:10927](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10927)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_513390e4d0eabf7c"></a>
## `mpd_compare`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `a` | `const: @mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `b` | `const: @mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `ctx` | `@mpd_context_t` | Decimal arithmetic context: precision, exponent limits, rounding mode, traps and status flags. |

**LMX result type:** `int`.

```c
int mpd_compare ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Native result:** `int`.

**Call shape [`mpd_compare`](../number.lm2#L9501):**

```lm2
number\decimal\mpdecimal\compare(input_result input_a input_b input_ctx)
```

**C implementation:** [mpsignal.c:475](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-475)

Source: [mpdecimal.h.in:599](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-599) · [LMX adapter: number.lm2:9475](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9475) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:9475](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9475) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-203) · [LMX adapter: number.lm2:9475](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9475)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_940d8725ef7370e8"></a>
## `mpd_compare_signal`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `a` | `const: @mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `b` | `const: @mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `ctx` | `@mpd_context_t` | Decimal arithmetic context: precision, exponent limits, rounding mode, traps and status flags. |

**LMX result type:** `int`.

```c
int mpd_compare_signal ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Native result:** `int`.

**Call shape [`mpd_compare_signal`](../number.lm2#L9513):**

```lm2
number\decimal\mpdecimal\compare_signal(input_result input_a input_b input_ctx)
```

**C implementation:** [mpsignal.c:485](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-485)

Source: [mpdecimal.h.in:600](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-600) · [LMX adapter: number.lm2:9475](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9475) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:9475](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9475) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-203) · [LMX adapter: number.lm2:9475](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9475)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_14e96d582e165003"></a>
## `mpd_compare_total`

Compare a and b according to a total order, convert the usual integer result to a decimal and store it in 'result'. For convenience, the integer result of the comparison is returned.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `a` | `const: @mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `b` | `const: @mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |

**LMX result type:** `int`.

```c
int mpd_compare_total ( mpd_t * result , const mpd_t * a , const mpd_t * b )
```

**Native result:** `int`.

**Call shape [`mpd_compare_total`](../number.lm2#L8964):**

```lm2
number\decimal\mpdecimal\compare_total(input_result input_a input_b)
```

**C implementation:** [mpdecimal.c:2433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2433)

Source: [mpdecimal.c:2427](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2427) · [mpdecimal.h.in:465](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-465) · [LMX adapter: number.lm2:8951](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8951) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:8951](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8951)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_e6a9e9adeb873489"></a>
## `mpd_compare_total_mag`

Compare the magnitude of a and b according to a total order, convert the the usual integer result to a decimal and store it in 'result'. For convenience, the integer result of the comparison is returned.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `a` | `const: @mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `b` | `const: @mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |

**LMX result type:** `int`.

```c
int mpd_compare_total_mag ( mpd_t * result , const mpd_t * a , const mpd_t * b )
```

**Native result:** `int`.

**Call shape [`mpd_compare_total_mag`](../number.lm2#L8976):**

```lm2
number\decimal\mpdecimal\compare_total_mag(input_result input_a input_b)
```

**C implementation:** [mpdecimal.c:2463](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2463)

Source: [mpdecimal.c:2457](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2457) · [mpdecimal.h.in:466](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-466) · [LMX adapter: number.lm2:8951](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8951) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:8951](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8951)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_b98bc7f7cfa2925c"></a>
## `mpd_copy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a. The stored numeric value is replaced by the result. |
| `a` | `const: @mpd_t` | [in] Source decimal value to copy. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_copy ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_copy`](../number.lm2#L9788):**

```lm2
number\decimal\mpdecimal\copy(input_result input_a input_ctx)
```

**C implementation:** [mpsignal.c:332](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-332)

Source: [mpdecimal.h.in:582](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-582) · [LMX adapter: number.lm2:9750](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9750) · [mpsignal.c:332](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-332) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:9750](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9750)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_c9321b91f625da4d"></a>
## `mpd_copy_abs`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving the absolute value of a. The stored numeric value is replaced by the result. |
| `a` | `const: @mpd_t` | [in] Source decimal value to copy. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_copy_abs ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_copy_abs`](../number.lm2#L9797):**

```lm2
number\decimal\mpdecimal\copy_abs(input_result input_a input_ctx)
```

**C implementation:** [mpsignal.c:347](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-347)

Source: [mpdecimal.h.in:584](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-584) · [LMX adapter: number.lm2:9750](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9750) · [mpsignal.c:347](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-347) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:9750](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9750)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_3e9e565af4d31c34"></a>
## `mpd_copy_flags`

Copy flags, preserving memory attributes of result.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `a` | `const: @mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |

```c
void mpd_copy_flags ( mpd_t * result , const mpd_t * a )
```

**Native result:** `void`.

**Call shape [`mpd_copy_flags`](../number.lm2#L8075):**

```lm2
number\decimal\mpdecimal\copy_flags(input_result input_a)
```

**C implementation:** [mpdecimal.c:740](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-740)

Source: [mpdecimal.c:738](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-738) · [mpdecimal.h.in:751](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-751) · [LMX adapter: number.lm2:8066](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8066) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:8066](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8066)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_547d9548bddad85a"></a>
## `mpd_copy_negate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a with its sign reversed. The stored numeric value is replaced by the result. |
| `a` | `const: @mpd_t` | [in] Source decimal value to copy. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_copy_negate ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_copy_negate`](../number.lm2#L9806):**

```lm2
number\decimal\mpdecimal\copy_negate(input_result input_a input_ctx)
```

**C implementation:** [mpsignal.c:356](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-356)

Source: [mpdecimal.h.in:585](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-585) · [LMX adapter: number.lm2:9750](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9750) · [mpsignal.c:356](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-356) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:9750](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9750)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_143cf3cda58797c6"></a>
## `mpd_copy_sign`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving the value of a with the sign of b. The stored numeric value is replaced by the result. |
| `a` | `const: @mpd_t` | [in] Source decimal value to copy. |
| `b` | `const: @mpd_t` | [in] Decimal value supplying only the sign of the copied result. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_copy_sign ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_copy_sign`](../number.lm2#L9552):**

```lm2
number\decimal\mpdecimal\copy_sign(input_result input_a input_b input_ctx)
```

**C implementation:** [mpsignal.c:365](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-365)

Source: [mpdecimal.h.in:586](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-586) · [LMX adapter: number.lm2:9517](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9517) · [mpsignal.c:365](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-365) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:9517](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9517)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_65243e90af971d6b"></a>
## `mpd_defaultcontext`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@mpd_context_t` | Decimal arithmetic context: precision, exponent limits, rounding mode, traps and status flags. |

```c
void mpd_defaultcontext ( mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_defaultcontext`](../number.lm2#L11203):**

```lm2
number\decimal\mpdecimal\defaultcontext(input_ctx)
```

**C implementation:** [context.c:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=en#line-100)

Source: [mpdecimal.h.in:272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-272) · [LMX adapter: number.lm2:11192](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-11192) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-203) · [LMX adapter: number.lm2:11192](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-11192)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_61aef8140fda7f80"></a>
## `mpd_del`

Free a decimal

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `@mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |

```c
void mpd_del ( mpd_t * dec )
```

**Native result:** `void`.

**Call shape [`mpd_del`](../number.lm2#L11231):**

```lm2
number\decimal\mpdecimal\del(input_dec)
```

**C implementation:** [mpdecimal.c:463](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-463)

Source: [mpdecimal.c:461](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-461) · [mpdecimal.h.in:788](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-788) · [LMX adapter: number.lm2:11225](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-11225) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:11225](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-11225)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_89dbb5502f148d02"></a>
## `mpd_dflt_traphandler`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@mpd_context_t` | Decimal arithmetic context: precision, exponent limits, rounding mode, traps and status flags. |

```c
void mpd_dflt_traphandler ( mpd_context_t * )
```

**Native result:** `void`.

**Call shape [`mpd_dflt_traphandler`](../number.lm2#L11177):**

```lm2
number\decimal\mpdecimal\dflt_traphandler(input_arg1)
```

**C implementation:** [context.c:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=en#line-36)

Source: [mpdecimal.h.in:266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-266) · [LMX adapter: number.lm2:11172](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-11172) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-203) · [LMX adapter: number.lm2:11172](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-11172)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_d2ebf9001f6855f8"></a>
## `mpd_digits_to_size`

coefficient size needed to store 'digits'

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `digits` | `mpd_ssize_t` | Number of decimal coefficient digits to convert to a storage-word count. † |

**LMX result type:** `mpd_ssize_t`.

```c
mpd_ssize_t mpd_digits_to_size ( mpd_ssize_t digits )
```

**Native result:** `mpd_ssize_t`.

**Call shape [`mpd_digits_to_size`](../number.lm2#L10694):**

```lm2
number\decimal\mpdecimal\digits_to_size(input_digits)
```

<a id="worked-capi_d2ebf9001f6855f8"></a>
**LMX example · `mpd_digits_to_size`**

Collect the inputs of `digits_to_size` in one method description.

```lm2
ReadDigitsToSize:
    number\decimal\mpdecimal\mpd_ssize_t: digits
    return: number\decimal\mpdecimal\mpd_ssize_t
    run:
        return: number\decimal\mpdecimal\digits_to_size(digits)
```

Calling `run` yields a `mpd_ssize_t` value that another method of the same input type can receive.

<details>
<summary>Details from the library documentation</summary>

Coefficient size needed to store 'digits'

</details>

**C implementation:** [mpdecimal.c:247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-247)

Source: [mpdecimal.c:245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-245) · [mpdecimal.h.in:687](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-687) · [LMX adapter: number.lm2:10688](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10688) · [mpdecimal.h.in:688](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-688) · [LMX adapter: number.lm2:10688](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10688)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_60e1bbab199aaa2e"></a>
## `mpd_div`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `q` | `@mpd_t` | [out] Initialized decimal destination whose value is replaced with a / b, rounded according to ctx. Supply decimal storage such as an object returned by mpd_qnew or mpd_new; its previous numeric value is not an operand. |
| `a` | `const: @mpd_t` | [in] Decimal dividend: the numerator of the quotient. |
| `b` | `const: @mpd_t` | [in] Decimal divisor: the denominator of the quotient; zero is handled by the decimal arithmetic status rules. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic settings for precision, exponent limits, rounding and clamp. The operation also ORs its condition flags into ctx.status and invokes the trap handler for conditions selected by ctx.traps. |

```c
void mpd_div ( mpd_t * q , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_div`](../number.lm2#L9436):**

```lm2
number\decimal\mpdecimal\div(input_q input_a input_b input_ctx)
```

**C implementation:** [mpsignal.c:615](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-615)

Source: [mpdecimal.h.in:611](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-611) · [LMX adapter: number.lm2:9422](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9422) · [mpsignal.c:614](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-614) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-203) · [LMX adapter: number.lm2:9422](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9422) · [context.c:277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=en#line-277) · [mpalloc.c:180](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpalloc.c&lang=en#line-180)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_4087326395df3b88"></a>
## `mpd_div_i32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a / b. The stored numeric value is replaced by the result. |
| `a` | `const: @mpd_t` | [in] Dividend (numerator). |
| `b` | `int32_t` | [in] Divisor (denominator). This entry point receives b as a native integer and converts it to decimal for the arithmetic. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_div_i32 ( mpd_t * result , const mpd_t * a , int32_t b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_div_i32`](../number.lm2#L8176):**

```lm2
number\decimal\mpdecimal\div_i32(input_result input_a input_b input_ctx)
```

**C implementation:** [mpsignal.c:631](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-631)

Source: [mpdecimal.h.in:613](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-613) · [LMX adapter: number.lm2:8152](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8152) · [mpsignal.c:631](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-631) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:8152](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8152)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_450753ba58feee93"></a>
## `mpd_div_i64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a / b. The stored numeric value is replaced by the result. |
| `a` | `const: @mpd_t` | [in] Dividend (numerator). |
| `b` | `int64_t` | [in] Divisor (denominator). This entry point receives b as a native integer and converts it to decimal for the arithmetic. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_div_i64 ( mpd_t * result , const mpd_t * a , int64_t b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_div_i64`](../number.lm2#L8291):**

```lm2
number\decimal\mpdecimal\div_i64(input_result input_a input_b input_ctx)
```

**C implementation:** [mpsignal.c:640](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-640)

Source: [mpdecimal.h.in:655](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-655) · [LMX adapter: number.lm2:8267](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8267) · [mpsignal.c:640](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-640) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:8267](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8267)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_34bd045475ff1594"></a>
## `mpd_div_ssize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a / b. The stored numeric value is replaced by the result. |
| `a` | `const: @mpd_t` | [in] Dividend (numerator). |
| `b` | `mpd_ssize_t` | [in] Divisor (denominator). This entry point receives b as a native integer and converts it to decimal for the arithmetic. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_div_ssize ( mpd_t * result , const mpd_t * a , mpd_ssize_t b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_div_ssize`](../number.lm2#L8465):**

```lm2
number\decimal\mpdecimal\div_ssize(input_result input_a input_b input_ctx)
```

**C implementation:** [mpsignal.c:623](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-623)

Source: [mpdecimal.h.in:612](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-612) · [LMX adapter: number.lm2:8441](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8441) · [mpsignal.c:623](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-623) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:8441](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8441)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_b7f6baae61fd6c0d"></a>
## `mpd_div_u32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a / b. The stored numeric value is replaced by the result. |
| `a` | `const: @mpd_t` | [in] Dividend (numerator). |
| `b` | `uint32_t` | [in] Divisor (denominator). This entry point receives b as a native integer and converts it to decimal for the arithmetic. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_div_u32 ( mpd_t * result , const mpd_t * a , uint32_t b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_div_u32`](../number.lm2#L10082):**

```lm2
number\decimal\mpdecimal\div_u32(input_result input_a input_b input_ctx)
```

**C implementation:** [mpsignal.c:657](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-657)

Source: [mpdecimal.h.in:615](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-615) · [LMX adapter: number.lm2:10058](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10058) · [mpsignal.c:657](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-657) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:10058](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10058)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_b42ee3d1a7292eef"></a>
## `mpd_div_u64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a / b. The stored numeric value is replaced by the result. |
| `a` | `const: @mpd_t` | [in] Dividend (numerator). |
| `b` | `uint64_t` | [in] Divisor (denominator). This entry point receives b as a native integer and converts it to decimal for the arithmetic. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_div_u64 ( mpd_t * result , const mpd_t * a , uint64_t b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_div_u64`](../number.lm2#L10197):**

```lm2
number\decimal\mpdecimal\div_u64(input_result input_a input_b input_ctx)
```

**C implementation:** [mpsignal.c:666](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-666)

Source: [mpdecimal.h.in:656](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-656) · [LMX adapter: number.lm2:10173](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10173) · [mpsignal.c:666](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-666) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:10173](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10173)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_1ef91d7a09b0ec73"></a>
## `mpd_div_uint`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a / b. The stored numeric value is replaced by the result. |
| `a` | `const: @mpd_t` | [in] Dividend (numerator). |
| `b` | `mpd_uint_t` | [in] Divisor (denominator). This entry point receives b as a native integer and converts it to decimal for the arithmetic. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_div_uint ( mpd_t * result , const mpd_t * a , mpd_uint_t b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_div_uint`](../number.lm2#L8685):**

```lm2
number\decimal\mpdecimal\div_uint(input_result input_a input_b input_ctx)
```

**C implementation:** [mpsignal.c:649](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-649)

Source: [mpdecimal.h.in:614](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-614) · [LMX adapter: number.lm2:8661](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8661) · [mpsignal.c:649](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-649) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:8661](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8661)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_bb54c979b38dde56"></a>
## `mpd_divint`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `q` | `@mpd_t` | [out] Initialized decimal destination receiving the integer quotient of a / b. The stored numeric value is replaced by the result. |
| `a` | `const: @mpd_t` | [in] Dividend. |
| `b` | `const: @mpd_t` | [in] Divisor. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_divint ( mpd_t * q , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_divint`](../number.lm2#L9446):**

```lm2
number\decimal\mpdecimal\divint(input_q input_a input_b input_ctx)
```

**C implementation:** [mpsignal.c:683](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-683)

Source: [mpdecimal.h.in:617](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-617) · [LMX adapter: number.lm2:9422](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9422) · [mpsignal.c:683](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-683) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:9422](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9422)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_d7be5b6faaabec8e"></a>
## `mpd_divmod`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `q` | `@mpd_t` | [out] Initialized decimal destination for the integer quotient. |
| `r` | `@mpd_t` | [out] Initialized decimal destination for the remainder. |
| `a` | `const: @mpd_t` | [in] Dividend used for both quotient and remainder. |
| `b` | `const: @mpd_t` | [in] Divisor used for both quotient and remainder. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_divmod ( mpd_t * q , mpd_t * r , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_divmod`](../number.lm2#L10293):**

```lm2
number\decimal\mpdecimal\divmod(input_q input_r input_a input_b input_ctx)
```

**C implementation:** [mpsignal.c:675](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-675)

Source: [mpdecimal.h.in:616](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-616) · [LMX adapter: number.lm2:10282](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10282) · [mpsignal.c:675](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-675) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:10282](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10282)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_4d622cdac52ff6a9"></a>
## `mpd_etiny`

Etiny

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `const: @mpd_context_t` | Decimal arithmetic context: precision, exponent limits, rounding mode, traps and status flags. |

**LMX result type:** `mpd_ssize_t`.

```c
mpd_ssize_t mpd_etiny ( const mpd_context_t * ctx )
```

**Native result:** `mpd_ssize_t`.

**Call shape [`mpd_etiny`](../number.lm2#L10859):**

```lm2
number\decimal\mpdecimal\etiny(input_ctx)
```

**C implementation:** [mpdecimal.c:208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-208)

Source: [mpdecimal.c:206](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-206) · [mpdecimal.h.in:679](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-679) · [LMX adapter: number.lm2:10852](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10852) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-203) · [LMX adapter: number.lm2:10852](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10852)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_9af891476ec58b63"></a>
## `mpd_etop`

Etop: used for folding down in IEEE clamping

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `const: @mpd_context_t` | Decimal arithmetic context: precision, exponent limits, rounding mode, traps and status flags. |

**LMX result type:** `mpd_ssize_t`.

```c
mpd_ssize_t mpd_etop ( const mpd_context_t * ctx )
```

**Native result:** `mpd_ssize_t`.

**Call shape [`mpd_etop`](../number.lm2#L10866):**

```lm2
number\decimal\mpdecimal\etop(input_ctx)
```

**C implementation:** [mpdecimal.c:215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-215)

Source: [mpdecimal.c:213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-213) · [mpdecimal.h.in:680](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-680) · [LMX adapter: number.lm2:10852](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10852) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-203) · [LMX adapter: number.lm2:10852](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10852)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_911d210cfafc27e6"></a>
## `mpd_exp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving the natural exponential of a. The stored numeric value is replaced by the result. |
| `a` | `const: @mpd_t` | [in] Decimal input used to compute the natural exponential of a. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_exp ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_exp`](../number.lm2#L9815):**

```lm2
number\decimal\mpdecimal\exp(input_result input_a input_ctx)
```

**C implementation:** [mpsignal.c:691](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-691)

Source: [mpdecimal.h.in:618](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-618) · [LMX adapter: number.lm2:9750](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9750) · [mpsignal.c:691](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-691) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:9750](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9750)

**Further reading:** [DevDocs: exp (related C operation)](https://devdocs.io/c/numeric/math/exp) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_fae44d789ee3a2fa"></a>
## `mpd_exp_digits`

number of digits in the exponent, undefined for MPD_SSIZE_MIN

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `exp` | `mpd_ssize_t` | Decimal exponent whose textual digit count is requested. † |

**LMX result type:** `int`.

```c
int mpd_exp_digits ( mpd_ssize_t exp )
```

**Native result:** `int`.

**Call shape [`mpd_exp_digits`](../number.lm2#L10704):**

```lm2
number\decimal\mpdecimal\exp_digits(input_exp)
```

<a id="worked-capi_fae44d789ee3a2fa"></a>
**LMX example · `mpd_exp_digits`**

Compare the result of `exp_digits` with a reference value `expected` of the same type.

```lm2
int: observed := number\decimal\mpdecimal\exp_digits(exp), matches := observed = expected
```

The call runs once. On a mismatch both the actual and expected values remain available.

<details>
<summary>Details from the library documentation</summary>

Number of digits in the exponent. Not defined for MPD_SSIZE_MIN.

</details>

**C implementation:** [mpdecimal.c:257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-257)

Source: [mpdecimal.c:255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-255) · [mpdecimal.h.in:689](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-689) · [LMX adapter: number.lm2:10698](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10698) · [mpdecimal.h.in:690](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-690) · [LMX adapter: number.lm2:10698](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10698)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_13ce664c69c3655c"></a>
## `mpd_export_u16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rdata` | `@@uint16_t` | Address of the output digit-array pointer; export fills the array with digits in the selected radix. † |
| `rlen` | `size_t` | Available output array length measured in uint16_t or uint32_t digits. † |
| `base` | `uint32_t` | Radix used for the external unsigned-digit representation. † |
| `src` | `const: @mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `ctx` | `@mpd_context_t` | Decimal arithmetic context: precision, exponent limits, rounding mode, traps and status flags. |

**LMX result type:** `size_t`.

```c
size_t mpd_export_u16 ( uint16_t * * rdata , size_t rlen , uint32_t base , const mpd_t * src , mpd_context_t * ctx )
```

**Native result:** `size_t`.

**Call shape [`mpd_export_u16`](../number.lm2#L10535):**

```lm2
number\decimal\mpdecimal\export_u16(input_rdata input_rlen input_base input_src input_ctx)
```

**C implementation:** [mpsignal.c:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-66)

Source: [mpdecimal.h.in:553](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-553) · [LMX adapter: number.lm2:10519](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10519) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-203) · [LMX adapter: number.lm2:10519](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10519) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:10519](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10519)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_6a144a1d01f65d62"></a>
## `mpd_export_u32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rdata` | `@@uint32_t` | Address of the output digit-array pointer; export fills the array with digits in the selected radix. † |
| `rlen` | `size_t` | Available output array length measured in uint16_t or uint32_t digits. † |
| `base` | `uint32_t` | Radix used for the external unsigned-digit representation. † |
| `src` | `const: @mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `ctx` | `@mpd_context_t` | Decimal arithmetic context: precision, exponent limits, rounding mode, traps and status flags. |

**LMX result type:** `size_t`.

```c
size_t mpd_export_u32 ( uint32_t * * rdata , size_t rlen , uint32_t base , const mpd_t * src , mpd_context_t * ctx )
```

**Native result:** `size_t`.

**Call shape [`mpd_export_u32`](../number.lm2#L10580):**

```lm2
number\decimal\mpdecimal\export_u32(input_rdata input_rlen input_base input_src input_ctx)
```

**C implementation:** [mpsignal.c:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-77)

Source: [mpdecimal.h.in:554](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-554) · [LMX adapter: number.lm2:10564](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10564) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-203) · [LMX adapter: number.lm2:10564](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10564) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:10564](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10564)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_661fc13c131a8684"></a>
## `mpd_finalize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [in,out] Existing decimal result to round and adjust to the context precision, exponent limits and clamping rules. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_finalize ( mpd_t * result , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_finalize`](../number.lm2#L10249):**

```lm2
number\decimal\mpdecimal\finalize(input_result input_ctx)
```

**C implementation:** [mpsignal.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-88)

Source: [mpdecimal.h.in:555](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-555) · [LMX adapter: number.lm2:10241](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10241) · [mpsignal.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-88) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:10241](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10241)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_ed38237e0b8e590b"></a>
## `mpd_floor`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving the greatest integral value not greater than a. The stored numeric value is replaced by the result. |
| `a` | `const: @mpd_t` | [in] Decimal input used to compute the greatest integral value not greater than a. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_floor ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_floor`](../number.lm2#L9824):**

```lm2
number\decimal\mpdecimal\floor(input_result input_a input_ctx)
```

**C implementation:** [mpsignal.c:937](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-937)

Source: [mpdecimal.h.in:646](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-646) · [LMX adapter: number.lm2:9750](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9750) · [mpsignal.c:937](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-937) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:9750](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9750)

**Further reading:** [DevDocs: floor (related C operation)](https://devdocs.io/c/numeric/math/floor) · [Wikipedia: Rounding](https://en.wikipedia.org/wiki/Rounding) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_01bc734b808fcb23"></a>
## `mpd_fma`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a * b + c with one final rounding. The stored numeric value is replaced by the result. |
| `a` | `const: @mpd_t` | [in] First multiplicative operand. |
| `b` | `const: @mpd_t` | [in] Second multiplicative operand. |
| `c` | `const: @mpd_t` | [in] Value added to the exact product before the final rounding. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_fma ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_t * c , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_fma`](../number.lm2#L9400):**

```lm2
number\decimal\mpdecimal\fma(input_result input_a input_b input_c input_ctx)
```

**C implementation:** [mpsignal.c:699](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-699)

Source: [mpdecimal.h.in:619](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-619) · [LMX adapter: number.lm2:9388](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9388) · [mpsignal.c:699](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-699) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:9388](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9388)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_7b783662234827b7"></a>
## `mpd_format`

Signaling wrappers for the quiet functions in mpdecimal.c.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `const: @mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `fmt` | `const: @char` | Format string describing the conversion of values to or from text. † |
| `ctx` | `@mpd_context_t` | Decimal arithmetic context: precision, exponent limits, rounding mode, traps and status flags. |

**LMX result type:** `@char`.

```c
char * mpd_format ( const mpd_t * dec , const char * fmt , mpd_context_t * ctx )
```

**Native result:** `char *`.

**Call shape [`mpd_format`](../number.lm2#L7092):**

```lm2
number\decimal\mpdecimal\format(input_dec input_fmt input_ctx)
```

**C implementation:** [mpsignal.c:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-38)

Source: [mpsignal.c:34](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-34) · [mpdecimal.h.in:550](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-550) · [LMX adapter: number.lm2:7080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7080) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-203) · [LMX adapter: number.lm2:7080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7080) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:7080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7080)

**Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: Scientific notation](https://en.wikipedia.org/wiki/Scientific_notation) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_d38f4f547251826e"></a>
## `mpd_fprint`

output to a file

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `@FILE` | C file stream used by the operation. † |
| `dec` | `const: @mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |

```c
void mpd_fprint ( FILE * file , const mpd_t * dec )
```

**Native result:** `void`.

**Call shape [`mpd_fprint`](../number.lm2#L6992):**

```lm2
number\decimal\mpdecimal\fprint(input_file input_dec)
```

<details>
<summary>Details from the library documentation</summary>

The following two functions are mainly intended for debugging.

</details>

**C implementation:** [io.c:1583](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=en#line-1583)

Source: [io.c:1581](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=en#line-1581) · [mpdecimal.h.in:385](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-385) · [LMX adapter: number.lm2:6984](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6984) · [mpdecimal.h.in:386](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-386) · [LMX adapter: number.lm2:6984](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6984) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:6984](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6984)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_1bbb20a34c40ade4"></a>
## `mpd_from_uint128_triple`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `triple` | `const: @mpd_uint128_triple_t` | Structured sign, 128-bit coefficient and decimal exponent representation to import. † |
| `status` | `@uint32_t` | Bit-mask accumulator receiving arithmetic, conversion or allocation conditions via bitwise OR. † |

**LMX result type:** `int`.

```c
int mpd_from_uint128_triple ( mpd_t * result , const mpd_uint128_triple_t * triple , uint32_t * status )
```

**Native result:** `int`.

**Call shape [`mpd_from_uint128_triple`](../number.lm2#L10236):**

```lm2
number\decimal\mpdecimal\from_uint128_triple(input_result input_triple input_status)
```

**C implementation:** [mpdecimal.c:8916](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-8916)

Source: [mpdecimal.h.in:345](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-345) · [LMX adapter: number.lm2:10224](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10224) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:10224](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10224)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_435e1aecebe478d0"></a>
## `mpd_get_i32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @mpd_t` | [in] Decimal value to convert to the native integer returned by this entry point. Conversion conditions are reported through status or ctx. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

**LMX result type:** `int32_t`.

```c
int32_t mpd_get_i32 ( const mpd_t * a , mpd_context_t * ctx )
```

**Native result:** `int32_t`.

**Call shape [`mpd_get_i32`](../number.lm2#L7220):**

```lm2
number\decimal\mpdecimal\get_i32(input_a input_ctx)
```

**C implementation:** [mpsignal.c:254](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-254)

Source: [mpdecimal.h.in:575](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-575) · [LMX adapter: number.lm2:7211](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7211) · [mpsignal.c:254](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-254) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:7211](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7211)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_0afad6e2901594f6"></a>
## `mpd_get_i64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @mpd_t` | [in] Decimal value to convert to the native integer returned by this entry point. Conversion conditions are reported through status or ctx. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

**LMX result type:** `int64_t`.

```c
int64_t mpd_get_i64 ( const mpd_t * a , mpd_context_t * ctx )
```

**Native result:** `int64_t`.

**Call shape [`mpd_get_i64`](../number.lm2#L7233):**

```lm2
number\decimal\mpdecimal\get_i64(input_a input_ctx)
```

**C implementation:** [mpsignal.c:266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-266)

Source: [mpdecimal.h.in:578](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-578) · [LMX adapter: number.lm2:7224](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7224) · [mpsignal.c:266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-266) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:7224](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7224)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_5242fb07e1bc2329"></a>
## `mpd_get_ssize`

convert mpd to signed integer

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @mpd_t` | [in] Decimal value to convert to the native integer returned by this entry point. Conversion conditions are reported through status or ctx. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

**LMX result type:** `mpd_ssize_t`.

```c
mpd_ssize_t mpd_get_ssize ( const mpd_t * a , mpd_context_t * ctx )
```

**Native result:** `mpd_ssize_t`.

**Call shape [`mpd_get_ssize`](../number.lm2#L7247):**

```lm2
number\decimal\mpdecimal\get_ssize(input_a input_ctx)
```

**C implementation:** [mpsignal.c:243](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-243)

Source: [mpsignal.c:241](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-241) · [mpdecimal.h.in:572](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-572) · [LMX adapter: number.lm2:7237](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7237) · [mpsignal.c:243](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-243) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:7237](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7237)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_5b6b75c11601fb0b"></a>
## `mpd_get_u32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @mpd_t` | [in] Decimal value to convert to the native integer returned by this entry point. Conversion conditions are reported through status or ctx. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

**LMX result type:** `uint32_t`.

```c
uint32_t mpd_get_u32 ( const mpd_t * a , mpd_context_t * ctx )
```

**Native result:** `uint32_t`.

**Call shape [`mpd_get_u32`](../number.lm2#L7282):**

```lm2
number\decimal\mpdecimal\get_u32(input_a input_ctx)
```

**C implementation:** [mpsignal.c:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-300)

Source: [mpdecimal.h.in:576](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-576) · [LMX adapter: number.lm2:7273](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7273) · [mpsignal.c:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-300) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:7273](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7273)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_712d27a88a56aeaa"></a>
## `mpd_get_u64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @mpd_t` | [in] Decimal value to convert to the native integer returned by this entry point. Conversion conditions are reported through status or ctx. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

**LMX result type:** `uint64_t`.

```c
uint64_t mpd_get_u64 ( const mpd_t * a , mpd_context_t * ctx )
```

**Native result:** `uint64_t`.

**Call shape [`mpd_get_u64`](../number.lm2#L7295):**

```lm2
number\decimal\mpdecimal\get_u64(input_a input_ctx)
```

**C implementation:** [mpsignal.c:312](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-312)

Source: [mpdecimal.h.in:579](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-579) · [LMX adapter: number.lm2:7286](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7286) · [mpsignal.c:312](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-312) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:7286](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7286)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_70c1fc322c4abf05"></a>
## `mpd_get_uint`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @mpd_t` | [in] Decimal value to convert to the native integer returned by this entry point. Conversion conditions are reported through status or ctx. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

**LMX result type:** `mpd_uint_t`.

```c
mpd_uint_t mpd_get_uint ( const mpd_t * a , mpd_context_t * ctx )
```

**Native result:** `mpd_uint_t`.

**Call shape [`mpd_get_uint`](../number.lm2#L7269):**

```lm2
number\decimal\mpdecimal\get_uint(input_a input_ctx)
```

**C implementation:** [mpsignal.c:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-278)

Source: [mpdecimal.h.in:573](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-573) · [LMX adapter: number.lm2:7251](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7251) · [mpsignal.c:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-278) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:7251](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7251)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_13172771ffe6e2ab"></a>
## `mpd_getclamp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `const: @mpd_context_t` | Decimal arithmetic context: precision, exponent limits, rounding mode, traps and status flags. |

**LMX result type:** `int`.

```c
int mpd_getclamp ( const mpd_context_t * ctx )
```

**Native result:** `int`.

**Call shape [`mpd_getclamp`](../number.lm2#L10836):**

```lm2
number\decimal\mpdecimal\getclamp(input_ctx)
```

**C implementation:** [context.c:184](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=en#line-184)

Source: [mpdecimal.h.in:282](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-282) · [LMX adapter: number.lm2:10830](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10830) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-203) · [LMX adapter: number.lm2:10830](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10830)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_145070c7718f46fe"></a>
## `mpd_getcr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `const: @mpd_context_t` | Decimal arithmetic context: precision, exponent limits, rounding mode, traps and status flags. |

**LMX result type:** `int`.

```c
int mpd_getcr ( const mpd_context_t * ctx )
```

**Native result:** `int`.

**Call shape [`mpd_getcr`](../number.lm2#L10842):**

```lm2
number\decimal\mpdecimal\getcr(input_ctx)
```

**C implementation:** [context.c:190](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=en#line-190)

Source: [mpdecimal.h.in:283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-283) · [LMX adapter: number.lm2:10830](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10830) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-203) · [LMX adapter: number.lm2:10830](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10830)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_6fedd5139b965241"></a>
## `mpd_getemax`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `const: @mpd_context_t` | Decimal arithmetic context: precision, exponent limits, rounding mode, traps and status flags. |

**LMX result type:** `mpd_ssize_t`.

```c
mpd_ssize_t mpd_getemax ( const mpd_context_t * ctx )
```

**Native result:** `mpd_ssize_t`.

**Call shape [`mpd_getemax`](../number.lm2#L10872):**

```lm2
number\decimal\mpdecimal\getemax(input_ctx)
```

**C implementation:** [context.c:154](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=en#line-154)

Source: [mpdecimal.h.in:277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-277) · [LMX adapter: number.lm2:10852](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10852) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-203) · [LMX adapter: number.lm2:10852](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10852)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_4a1f18758f1a2cb7"></a>
## `mpd_getemin`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `const: @mpd_context_t` | Decimal arithmetic context: precision, exponent limits, rounding mode, traps and status flags. |

**LMX result type:** `mpd_ssize_t`.

```c
mpd_ssize_t mpd_getemin ( const mpd_context_t * ctx )
```

**Native result:** `mpd_ssize_t`.

**Call shape [`mpd_getemin`](../number.lm2#L10878):**

```lm2
number\decimal\mpdecimal\getemin(input_ctx)
```

**C implementation:** [context.c:160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=en#line-160)

Source: [mpdecimal.h.in:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-278) · [LMX adapter: number.lm2:10852](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10852) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-203) · [LMX adapter: number.lm2:10852](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10852)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_08b7c7e3c17d284b"></a>
## `mpd_getprec`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `const: @mpd_context_t` | Decimal arithmetic context: precision, exponent limits, rounding mode, traps and status flags. |

**LMX result type:** `mpd_ssize_t`.

```c
mpd_ssize_t mpd_getprec ( const mpd_context_t * ctx )
```

**Native result:** `mpd_ssize_t`.

**Call shape [`mpd_getprec`](../number.lm2#L10884):**

```lm2
number\decimal\mpdecimal\getprec(input_ctx)
```

**C implementation:** [context.c:148](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=en#line-148)

Source: [mpdecimal.h.in:276](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-276) · [LMX adapter: number.lm2:10852](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10852) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-203) · [LMX adapter: number.lm2:10852](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10852)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_7c729c39c08813ba"></a>
## `mpd_getround`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `const: @mpd_context_t` | Decimal arithmetic context: precision, exponent limits, rounding mode, traps and status flags. |

**LMX result type:** `int`.

```c
int mpd_getround ( const mpd_context_t * ctx )
```

**Native result:** `int`.

**Call shape [`mpd_getround`](../number.lm2#L10848):**

```lm2
number\decimal\mpdecimal\getround(input_ctx)
```

**C implementation:** [context.c:166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=en#line-166)

Source: [mpdecimal.h.in:279](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-279) · [LMX adapter: number.lm2:10830](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10830) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-203) · [LMX adapter: number.lm2:10830](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10830)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Rounding](https://en.wikipedia.org/wiki/Rounding) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_ff82cbb5d5755068"></a>
## `mpd_getstatus`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `const: @mpd_context_t` | Decimal arithmetic context: precision, exponent limits, rounding mode, traps and status flags. |

**LMX result type:** `uint32_t`.

```c
uint32_t mpd_getstatus ( const mpd_context_t * ctx )
```

**Native result:** `uint32_t`.

**Call shape [`mpd_getstatus`](../number.lm2#L10894):**

```lm2
number\decimal\mpdecimal\getstatus(input_ctx)
```

**C implementation:** [context.c:178](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=en#line-178)

Source: [mpdecimal.h.in:281](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-281) · [LMX adapter: number.lm2:10888](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10888) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-203) · [LMX adapter: number.lm2:10888](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10888)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_529227235a96e38d"></a>
## `mpd_gettraps`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `const: @mpd_context_t` | Decimal arithmetic context: precision, exponent limits, rounding mode, traps and status flags. |

**LMX result type:** `uint32_t`.

```c
uint32_t mpd_gettraps ( const mpd_context_t * ctx )
```

**Native result:** `uint32_t`.

**Call shape [`mpd_gettraps`](../number.lm2#L10900):**

```lm2
number\decimal\mpdecimal\gettraps(input_ctx)
```

**C implementation:** [context.c:172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=en#line-172)

Source: [mpdecimal.h.in:280](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-280) · [LMX adapter: number.lm2:10888](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10888) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-203) · [LMX adapter: number.lm2:10888](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10888)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_c4ca99e5dfe1c8ed"></a>
## `mpd_ieee_context`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@mpd_context_t` | Decimal arithmetic context: precision, exponent limits, rounding mode, traps and status flags. |
| `bits` | `int` | Requested IEEE decimal interchange format width in bits. † |

**LMX result type:** `int`.

```c
int mpd_ieee_context ( mpd_context_t * ctx , int bits )
```

**Native result:** `int`.

**Call shape [`mpd_ieee_context`](../number.lm2#L7416):**

```lm2
number\decimal\mpdecimal\ieee_context(input_ctx input_bits)
```

**C implementation:** [context.c:128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=en#line-128)

Source: [mpdecimal.h.in:274](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-274) · [LMX adapter: number.lm2:7408](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7408) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-203) · [LMX adapter: number.lm2:7408](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7408)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_08e799d296751bd7"></a>
## `mpd_import_u16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `srcdata` | `const: @uint16_t` | Source array of unsigned digits in the supplied radix, least significant first. † |
| `srclen` | `size_t` | Number of source radix digits in srcdata. † |
| `srcsign` | `uint8_t` | Sign to attach to the imported magnitude. † |
| `base` | `uint32_t` | Radix used for the external unsigned-digit representation. † |
| `ctx` | `@mpd_context_t` | Decimal arithmetic context: precision, exponent limits, rounding mode, traps and status flags. |

```c
void mpd_import_u16 ( mpd_t * result , const uint16_t * srcdata , size_t srclen , uint8_t srcsign , uint32_t base , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_import_u16`](../number.lm2#L7642):**

```lm2
number\decimal\mpdecimal\import_u16(input_result input_srcdata input_srclen input_srcsign input_base input_ctx)
```

**C implementation:** [mpsignal.c:48](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-48)

Source: [mpdecimal.h.in:551](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-551) · [LMX adapter: number.lm2:7626](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7626) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-203) · [LMX adapter: number.lm2:7626](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7626) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:7626](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7626)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_eccd2c01e9a87a8f"></a>
## `mpd_import_u32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `srcdata` | `const: @uint32_t` | Source array of unsigned digits in the supplied radix, least significant first. † |
| `srclen` | `size_t` | Number of source radix digits in srcdata. † |
| `srcsign` | `uint8_t` | Sign to attach to the imported magnitude. † |
| `base` | `uint32_t` | Radix used for the external unsigned-digit representation. † |
| `ctx` | `@mpd_context_t` | Decimal arithmetic context: precision, exponent limits, rounding mode, traps and status flags. |

```c
void mpd_import_u32 ( mpd_t * result , const uint32_t * srcdata , size_t srclen , uint8_t srcsign , uint32_t base , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_import_u32`](../number.lm2#L7689):**

```lm2
number\decimal\mpdecimal\import_u32(input_result input_srcdata input_srclen input_srcsign input_base input_ctx)
```

**C implementation:** [mpsignal.c:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-57)

Source: [mpdecimal.h.in:552](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-552) · [LMX adapter: number.lm2:7673](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7673) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-203) · [LMX adapter: number.lm2:7673](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7673) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:7673](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7673)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_a6f52e7342ecca20"></a>
## `mpd_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@mpd_context_t` | Decimal arithmetic context: precision, exponent limits, rounding mode, traps and status flags. |
| `prec` | `mpd_ssize_t` | Requested arithmetic precision for the operation. † |

```c
void mpd_init ( mpd_context_t * ctx , mpd_ssize_t prec )
```

**Native result:** `void`.

**Call shape [`mpd_init`](../number.lm2#L7495):**

```lm2
number\decimal\mpdecimal\init(input_ctx input_prec)
```

**C implementation:** [context.c:67](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=en#line-67)

Source: [mpdecimal.h.in:269](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-269) · [LMX adapter: number.lm2:7488](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7488) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-203) · [LMX adapter: number.lm2:7488](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7488)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_ac06d3393d94ae30"></a>
## `mpd_invert`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving the digitwise logical complement of a. The stored numeric value is replaced by the result. |
| `a` | `const: @mpd_t` | [in] Logical decimal operand: a nonnegative integer with exponent zero and coefficient digits restricted to 0 or 1. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_invert ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_invert`](../number.lm2#L9834):**

```lm2
number\decimal\mpdecimal\invert(input_result input_a input_ctx)
```

**C implementation:** [mpsignal.c:374](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-374)

Source: [mpdecimal.h.in:587](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-587) · [LMX adapter: number.lm2:9750](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9750) · [mpsignal.c:374](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-374) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:9750](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9750)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_e22525231df81cfb"></a>
## `mpd_invroot`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving the reciprocal square root of a. The stored numeric value is replaced by the result. |
| `a` | `const: @mpd_t` | [in] Decimal input used to compute the reciprocal square root of a. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_invroot ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_invroot`](../number.lm2#L9843):**

```lm2
number\decimal\mpdecimal\invroot(input_result input_a input_ctx)
```

**C implementation:** [mpsignal.c:961](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-961)

Source: [mpdecimal.h.in:649](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-649) · [LMX adapter: number.lm2:9750](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9750) · [mpsignal.c:961](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-961) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:9750](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9750)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_a2f12331cb3937ba"></a>
## `mpd_iscanonical`

Canonical

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `const: @mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |

**LMX result type:** `int`.

```c
int mpd_iscanonical ( const mpd_t * dec )
```

**Native result:** `int`.

**Call shape [`mpd_iscanonical`](../number.lm2#L10971):**

```lm2
number\decimal\mpdecimal\iscanonical(input_dec)
```

**C implementation:** [mpdecimal.c:265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-265)

Source: [mpdecimal.c:263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-263) · [mpdecimal.h.in:691](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-691) · [LMX adapter: number.lm2:10957](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10957) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:10957](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10957)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_71ec1312554d65d6"></a>
## `mpd_isconst_data`

Data of decimal is const

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `const: @mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |

**LMX result type:** `int`.

```c
int mpd_isconst_data ( const mpd_t * dec )
```

**Native result:** `int`.

**Call shape [`mpd_isconst_data`](../number.lm2#L10978):**

```lm2
number\decimal\mpdecimal\isconst_data(input_dec)
```

**C implementation:** [mpdecimal.c:440](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-440)

Source: [mpdecimal.c:438](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-438) · [mpdecimal.h.in:725](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-725) · [LMX adapter: number.lm2:10957](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10957) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:10957](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10957)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_5e5c6e384e7409b8"></a>
## `mpd_isdynamic`

Dynamic decimal

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `const: @mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |

**LMX result type:** `int`.

```c
int mpd_isdynamic ( const mpd_t * dec )
```

**Native result:** `int`.

**Call shape [`mpd_isdynamic`](../number.lm2#L10985):**

```lm2
number\decimal\mpdecimal\isdynamic(input_dec)
```

**C implementation:** [mpdecimal.c:405](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-405)

Source: [mpdecimal.c:403](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-403) · [mpdecimal.h.in:720](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-720) · [LMX adapter: number.lm2:10957](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10957) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:10957](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10957)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_d73a84583b8f4765"></a>
## `mpd_isdynamic_data`

Data of decimal is dynamic

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `const: @mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |

**LMX result type:** `int`.

```c
int mpd_isdynamic_data ( const mpd_t * dec )
```

**Native result:** `int`.

**Call shape [`mpd_isdynamic_data`](../number.lm2#L10992):**

```lm2
number\decimal\mpdecimal\isdynamic_data(input_dec)
```

**C implementation:** [mpdecimal.c:419](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-419)

Source: [mpdecimal.c:417](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-417) · [mpdecimal.h.in:722](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-722) · [LMX adapter: number.lm2:10957](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10957) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:10957](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10957)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_f5dd710f31057ab6"></a>
## `mpd_iseven`

even decimal, only defined for integers

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `const: @mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |

**LMX result type:** `int`.

```c
int mpd_iseven ( const mpd_t * dec )
```

**Native result:** `int`.

**Call shape [`mpd_iseven`](../number.lm2#L10999):**

```lm2
number\decimal\mpdecimal\iseven(input_dec)
```

<details>
<summary>Details from the library documentation</summary>

Even: Undefined for non-integers!

</details>

**C implementation:** [mpdecimal.c:1042](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1042)

Source: [mpdecimal.c:1040](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1040) · [mpdecimal.h.in:713](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-713) · [LMX adapter: number.lm2:10957](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10957) · [mpdecimal.h.in:714](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-714) · [LMX adapter: number.lm2:10957](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10957) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:10957](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10957)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_6a6b415d6a11242a"></a>
## `mpd_isfinite`

Finite

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `const: @mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |

**LMX result type:** `int`.

```c
int mpd_isfinite ( const mpd_t * dec )
```

**Native result:** `int`.

**Call shape [`mpd_isfinite`](../number.lm2#L11006):**

```lm2
number\decimal\mpdecimal\isfinite(input_dec)
```

**C implementation:** [mpdecimal.c:273](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-273)

Source: [mpdecimal.c:271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-271) · [mpdecimal.h.in:692](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-692) · [LMX adapter: number.lm2:10957](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10957) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:10957](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10957)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_c7b483e2e0620cda"></a>
## `mpd_isinfinite`

Infinite

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `const: @mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |

**LMX result type:** `int`.

```c
int mpd_isinfinite ( const mpd_t * dec )
```

**Native result:** `int`.

**Call shape [`mpd_isinfinite`](../number.lm2#L11013):**

```lm2
number\decimal\mpdecimal\isinfinite(input_dec)
```

**C implementation:** [mpdecimal.c:280](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-280)

Source: [mpdecimal.c:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-278) · [mpdecimal.h.in:693](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-693) · [LMX adapter: number.lm2:10957](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10957) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:10957](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10957)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_fd44a07c1065ed64"></a>
## `mpd_isinteger`

Integer

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `const: @mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |

**LMX result type:** `int`.

```c
int mpd_isinteger ( const mpd_t * dec )
```

**Native result:** `int`.

**Call shape [`mpd_isinteger`](../number.lm2#L11020):**

```lm2
number\decimal\mpdecimal\isinteger(input_dec)
```

**C implementation:** [mpdecimal.c:963](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-963)

Source: [mpdecimal.c:961](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-961) · [mpdecimal.h.in:694](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-694) · [LMX adapter: number.lm2:10957](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10957) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:10957](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10957)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_f9b9bcda6a9ed3b3"></a>
## `mpd_isnan`

NaN

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `const: @mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |

**LMX result type:** `int`.

```c
int mpd_isnan ( const mpd_t * dec )
```

**Native result:** `int`.

**Call shape [`mpd_isnan`](../number.lm2#L11027):**

```lm2
number\decimal\mpdecimal\isnan(input_dec)
```

**C implementation:** [mpdecimal.c:287](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-287)

Source: [mpdecimal.c:285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-285) · [mpdecimal.h.in:695](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-695) · [LMX adapter: number.lm2:10957](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10957) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:10957](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10957)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_592e38f9dfe2d49d"></a>
## `mpd_isnegative`

Negative

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `const: @mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |

**LMX result type:** `int`.

```c
int mpd_isnegative ( const mpd_t * dec )
```

**Native result:** `int`.

**Call shape [`mpd_isnegative`](../number.lm2#L11034):**

```lm2
number\decimal\mpdecimal\isnegative(input_dec)
```

**C implementation:** [mpdecimal.c:294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-294)

Source: [mpdecimal.c:292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-292) · [mpdecimal.h.in:696](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-696) · [LMX adapter: number.lm2:10957](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10957) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:10957](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10957)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_0475f1eeda7df703"></a>
## `mpd_isnormal`

Normal

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `const: @mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `ctx` | `const: @mpd_context_t` | Decimal arithmetic context: precision, exponent limits, rounding mode, traps and status flags. |

**LMX result type:** `int`.

```c
int mpd_isnormal ( const mpd_t * dec , const mpd_context_t * ctx )
```

**Native result:** `int`.

**Call shape [`mpd_isnormal`](../number.lm2#L7142):**

```lm2
number\decimal\mpdecimal\isnormal(input_dec input_ctx)
```

**C implementation:** [mpdecimal.c:350](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-350)

Source: [mpdecimal.c:348](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-348) · [mpdecimal.h.in:705](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-705) · [LMX adapter: number.lm2:7132](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7132) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-203) · [LMX adapter: number.lm2:7132](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7132) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:7132](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7132)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_e615780f3b646b67"></a>
## `mpd_isodd`

odd decimal, only defined for integers

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `const: @mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |

**LMX result type:** `int`.

```c
int mpd_isodd ( const mpd_t * dec )
```

**Native result:** `int`.

**Call shape [`mpd_isodd`](../number.lm2#L11041):**

```lm2
number\decimal\mpdecimal\isodd(input_dec)
```

<details>
<summary>Details from the library documentation</summary>

Odd decimal: Undefined for non-integers!

</details>

**C implementation:** [mpdecimal.c:1027](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1027)

Source: [mpdecimal.c:1025](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1025) · [mpdecimal.h.in:711](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-711) · [LMX adapter: number.lm2:10957](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10957) · [mpdecimal.h.in:712](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-712) · [LMX adapter: number.lm2:10957](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10957) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:10957](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10957)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_68c290204d363445"></a>
## `mpd_isoddcoeff`

odd coefficient

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `const: @mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |

**LMX result type:** `int`.

```c
int mpd_isoddcoeff ( const mpd_t * dec )
```

**Native result:** `int`.

**Call shape [`mpd_isoddcoeff`](../number.lm2#L11048):**

```lm2
number\decimal\mpdecimal\isoddcoeff(input_dec)
```

<details>
<summary>Details from the library documentation</summary>

Odd coefficient

</details>

**C implementation:** [mpdecimal.c:377](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-377)

Source: [mpdecimal.c:375](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-375) · [mpdecimal.h.in:709](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-709) · [LMX adapter: number.lm2:10957](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10957) · [mpdecimal.h.in:710](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-710) · [LMX adapter: number.lm2:10957](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10957) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:10957](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10957)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_c03cff54fa9a8e02"></a>
## `mpd_isoddword`

odd word

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `word` | `mpd_uint_t` | Internal coefficient word inspected for parity, extreme decimal digit or decimal digit count. † |

**LMX result type:** `int`.

```c
int mpd_isoddword ( mpd_uint_t word )
```

**Native result:** `int`.

**Call shape [`mpd_isoddword`](../number.lm2#L10791):**

```lm2
number\decimal\mpdecimal\isoddword(input_word)
```

<details>
<summary>Details from the library documentation</summary>

Odd word

</details>

**C implementation:** [mpdecimal.c:370](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-370)

Source: [mpdecimal.c:368](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-368) · [mpdecimal.h.in:707](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-707) · [LMX adapter: number.lm2:10784](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10784) · [mpdecimal.h.in:708](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-708) · [LMX adapter: number.lm2:10784](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10784)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_e041158fb91b2036"></a>
## `mpd_ispositive`

Positive

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `const: @mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |

**LMX result type:** `int`.

```c
int mpd_ispositive ( const mpd_t * dec )
```

**Native result:** `int`.

**Call shape [`mpd_ispositive`](../number.lm2#L11055):**

```lm2
number\decimal\mpdecimal\ispositive(input_dec)
```

**C implementation:** [mpdecimal.c:301](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-301)

Source: [mpdecimal.c:299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-299) · [mpdecimal.h.in:697](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-697) · [LMX adapter: number.lm2:10957](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10957) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:10957](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10957)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_8f6cb5d4c8418cfc"></a>
## `mpd_isqnan`

qNaN

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `const: @mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |

**LMX result type:** `int`.

```c
int mpd_isqnan ( const mpd_t * dec )
```

**Native result:** `int`.

**Call shape [`mpd_isqnan`](../number.lm2#L11062):**

```lm2
number\decimal\mpdecimal\isqnan(input_dec)
```

**C implementation:** [mpdecimal.c:308](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-308)

Source: [mpdecimal.c:306](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-306) · [mpdecimal.h.in:698](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-698) · [LMX adapter: number.lm2:10957](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10957) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:10957](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10957)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_1a75c510f43ce698"></a>
## `mpd_isshared_data`

Data of decimal is shared

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `const: @mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |

**LMX result type:** `int`.

```c
int mpd_isshared_data ( const mpd_t * dec )
```

**Native result:** `int`.

**Call shape [`mpd_isshared_data`](../number.lm2#L11069):**

```lm2
number\decimal\mpdecimal\isshared_data(input_dec)
```

**C implementation:** [mpdecimal.c:433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-433)

Source: [mpdecimal.c:431](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-431) · [mpdecimal.h.in:724](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-724) · [LMX adapter: number.lm2:10957](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10957) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:10957](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10957)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_358fd1cd648c302d"></a>
## `mpd_issigned`

Signed

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `const: @mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |

**LMX result type:** `int`.

```c
int mpd_issigned ( const mpd_t * dec )
```

**Native result:** `int`.

**Call shape [`mpd_issigned`](../number.lm2#L11076):**

```lm2
number\decimal\mpdecimal\issigned(input_dec)
```

**C implementation:** [mpdecimal.c:315](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-315)

Source: [mpdecimal.c:313](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-313) · [mpdecimal.h.in:699](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-699) · [LMX adapter: number.lm2:10957](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10957) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:10957](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10957)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_20e50fd967f98896"></a>
## `mpd_issnan`

sNaN

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `const: @mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |

**LMX result type:** `int`.

```c
int mpd_issnan ( const mpd_t * dec )
```

**Native result:** `int`.

**Call shape [`mpd_issnan`](../number.lm2#L11083):**

```lm2
number\decimal\mpdecimal\issnan(input_dec)
```

**C implementation:** [mpdecimal.c:322](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-322)

Source: [mpdecimal.c:320](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-320) · [mpdecimal.h.in:700](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-700) · [LMX adapter: number.lm2:10957](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10957) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:10957](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10957)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_5061a32c3bfa2262"></a>
## `mpd_isspecial`

Special

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `const: @mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |

**LMX result type:** `int`.

```c
int mpd_isspecial ( const mpd_t * dec )
```

**Native result:** `int`.

**Call shape [`mpd_isspecial`](../number.lm2#L11090):**

```lm2
number\decimal\mpdecimal\isspecial(input_dec)
```

**C implementation:** [mpdecimal.c:329](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-329)

Source: [mpdecimal.c:327](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-327) · [mpdecimal.h.in:701](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-701) · [LMX adapter: number.lm2:10957](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10957) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:10957](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10957)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_bcc6e5530a67a0fb"></a>
## `mpd_isstatic`

Static decimal

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `const: @mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |

**LMX result type:** `int`.

```c
int mpd_isstatic ( const mpd_t * dec )
```

**Native result:** `int`.

**Call shape [`mpd_isstatic`](../number.lm2#L11097):**

```lm2
number\decimal\mpdecimal\isstatic(input_dec)
```

**C implementation:** [mpdecimal.c:412](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-412)

Source: [mpdecimal.c:410](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-410) · [mpdecimal.h.in:721](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-721) · [LMX adapter: number.lm2:10957](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10957) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:10957](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10957)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_262d570a2a8963ff"></a>
## `mpd_isstatic_data`

Data of decimal is static

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `const: @mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |

**LMX result type:** `int`.

```c
int mpd_isstatic_data ( const mpd_t * dec )
```

**Native result:** `int`.

**Call shape [`mpd_isstatic_data`](../number.lm2#L11104):**

```lm2
number\decimal\mpdecimal\isstatic_data(input_dec)
```

**C implementation:** [mpdecimal.c:426](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-426)

Source: [mpdecimal.c:424](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-424) · [mpdecimal.h.in:723](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-723) · [LMX adapter: number.lm2:10957](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10957) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:10957](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10957)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_e046a8b57bffed16"></a>
## `mpd_issubnormal`

Subnormal

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `const: @mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `ctx` | `const: @mpd_context_t` | Decimal arithmetic context: precision, exponent limits, rounding mode, traps and status flags. |

**LMX result type:** `int`.

```c
int mpd_issubnormal ( const mpd_t * dec , const mpd_context_t * ctx )
```

**Native result:** `int`.

**Call shape [`mpd_issubnormal`](../number.lm2#L7151):**

```lm2
number\decimal\mpdecimal\issubnormal(input_dec input_ctx)
```

**C implementation:** [mpdecimal.c:360](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-360)

Source: [mpdecimal.c:358](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-358) · [mpdecimal.h.in:706](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-706) · [LMX adapter: number.lm2:7132](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7132) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-203) · [LMX adapter: number.lm2:7132](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7132) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:7132](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7132)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_e851652c9faba5b2"></a>
## `mpd_iszero`

Zero

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `const: @mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |

**LMX result type:** `int`.

```c
int mpd_iszero ( const mpd_t * dec )
```

**Native result:** `int`.

**Call shape [`mpd_iszero`](../number.lm2#L11111):**

```lm2
number\decimal\mpdecimal\iszero(input_dec)
```

**C implementation:** [mpdecimal.c:336](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-336)

Source: [mpdecimal.c:334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-334) · [mpdecimal.h.in:702](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-702) · [LMX adapter: number.lm2:10957](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10957) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:10957](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10957)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_a8f774903c308497"></a>
## `mpd_iszerocoeff`

undefined for special numbers

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `const: @mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |

**LMX result type:** `int`.

```c
int mpd_iszerocoeff ( const mpd_t * dec )
```

**Native result:** `int`.

**Call shape [`mpd_iszerocoeff`](../number.lm2#L11118):**

```lm2
number\decimal\mpdecimal\iszerocoeff(input_dec)
```

<details>
<summary>Details from the library documentation</summary>

Test for zero when specials have been ruled out already

</details>

**C implementation:** [mpdecimal.c:343](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-343)

Source: [mpdecimal.c:341](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-341) · [mpdecimal.h.in:703](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-703) · [LMX adapter: number.lm2:10957](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10957) · [mpdecimal.h.in:704](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-704) · [LMX adapter: number.lm2:10957](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10957) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:10957](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10957)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_9852f93ef4ffacc6"></a>
## `mpd_ln`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving the natural logarithm of a. The stored numeric value is replaced by the result. |
| `a` | `const: @mpd_t` | [in] Decimal input used to compute the natural logarithm of a. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_ln ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_ln`](../number.lm2#L9852):**

```lm2
number\decimal\mpdecimal\ln(input_result input_a input_ctx)
```

**C implementation:** [mpsignal.c:708](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-708)

Source: [mpdecimal.h.in:620](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-620) · [LMX adapter: number.lm2:9750](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9750) · [mpsignal.c:708](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-708) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:9750](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9750)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_0592de724d7cafab"></a>
## `mpd_log10`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving the base-10 logarithm of a. The stored numeric value is replaced by the result. |
| `a` | `const: @mpd_t` | [in] Decimal input used to compute the base-10 logarithm of a. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_log10 ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_log10`](../number.lm2#L9861):**

```lm2
number\decimal\mpdecimal\log10(input_result input_a input_ctx)
```

**C implementation:** [mpsignal.c:716](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-716)

Source: [mpdecimal.h.in:621](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-621) · [LMX adapter: number.lm2:9750](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9750) · [mpsignal.c:716](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-716) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:9750](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9750)

**Further reading:** [DevDocs: log10 (related C operation)](https://devdocs.io/c/numeric/math/log10) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_6056ebc35b53b4b3"></a>
## `mpd_logb`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving the adjusted decimal exponent of a as a decimal value. The stored numeric value is replaced by the result. |
| `a` | `const: @mpd_t` | [in] Decimal input used to compute the adjusted decimal exponent of a as a decimal value. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_logb ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_logb`](../number.lm2#L9870):**

```lm2
number\decimal\mpdecimal\logb(input_result input_a input_ctx)
```

**C implementation:** [mpsignal.c:382](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-382)

Source: [mpdecimal.h.in:588](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-588) · [LMX adapter: number.lm2:9750](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9750) · [mpsignal.c:382](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-382) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:9750](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9750)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_acb9bf6efca24a86"></a>
## `mpd_lsd`

least significant digit of a word

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `word` | `mpd_uint_t` | Internal coefficient word inspected for parity, extreme decimal digit or decimal digit count. † |

**LMX result type:** `mpd_uint_t`.

```c
mpd_uint_t mpd_lsd ( mpd_uint_t word )
```

**Native result:** `mpd_uint_t`.

**Call shape [`mpd_lsd`](../number.lm2#L10773):**

```lm2
number\decimal\mpdecimal\lsd(input_word)
```

<details>
<summary>Details from the library documentation</summary>

Least significant digit of a word

</details>

**C implementation:** [mpdecimal.c:240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-240)

Source: [mpdecimal.c:238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-238) · [mpdecimal.h.in:685](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-685) · [LMX adapter: number.lm2:10766](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10766) · [mpdecimal.h.in:686](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-686) · [LMX adapter: number.lm2:10766](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10766)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_e760e0d7a553359f"></a>
## `mpd_lsnprint_flags`

print conditions to buffer, in list form

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@char` | Destination buffer for the textual list of decimal condition names. † |
| `nmemb` | `int` | Capacity of the status-description destination buffer in characters. † |
| `flags` | `uint32_t` | Condition-bit mask whose enabled names are formatted. † |
| `flag_string` | `const: @[]@char` | Lookup table supplying names for decimal condition bits or signals. † |

**LMX result type:** `int`.

```c
int mpd_lsnprint_flags ( char * dest , int nmemb , uint32_t flags , const char * flag_string [ ] )
```

**Native result:** `int`.

**Call shape [`mpd_lsnprint_flags`](../number.lm2#L7040):**

```lm2
number\decimal\mpdecimal\lsnprint_flags(input_dest input_nmemb input_flags input_flag_string)
```

**C implementation:** [io.c:1503](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=en#line-1503)

Source: [io.c:1501](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=en#line-1501) · [mpdecimal.h.in:382](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-382) · [LMX adapter: number.lm2:7028](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7028)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_36313788b7d65c73"></a>
## `mpd_lsnprint_signals`

print signals to buffer, in list form

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@char` | Destination buffer for the textual list of decimal condition names. † |
| `nmemb` | `int` | Capacity of the status-description destination buffer in characters. † |
| `flags` | `uint32_t` | Condition-bit mask whose enabled names are formatted. † |
| `signal_string` | `const: @[]@char` | Lookup table supplying names for decimal condition bits or signals. † |

**LMX result type:** `int`.

```c
int mpd_lsnprint_signals ( char * dest , int nmemb , uint32_t flags , const char * signal_string [ ] )
```

**Native result:** `int`.

**Call shape [`mpd_lsnprint_signals`](../number.lm2#L7056):**

```lm2
number\decimal\mpdecimal\lsnprint_signals(input_dest input_nmemb input_flags input_signal_string)
```

**C implementation:** [io.c:1539](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=en#line-1539)

Source: [io.c:1537](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=en#line-1537) · [mpdecimal.h.in:383](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-383) · [LMX adapter: number.lm2:7044](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7044)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_93d79bb5ae1d6dfb"></a>
## `mpd_max`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving the greater of a and b. The stored numeric value is replaced by the result. |
| `a` | `const: @mpd_t` | [in] First candidate decimal value. |
| `b` | `const: @mpd_t` | [in] Second candidate decimal value. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_max ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_max`](../number.lm2#L9562):**

```lm2
number\decimal\mpdecimal\max(input_result input_a input_b input_ctx)
```

**C implementation:** [mpsignal.c:724](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-724)

Source: [mpdecimal.h.in:622](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-622) · [LMX adapter: number.lm2:9517](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9517) · [mpsignal.c:724](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-724) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:9517](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9517)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_a91ab4677f5752cc"></a>
## `mpd_max_mag`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving the selected value with greater magnitude. The stored numeric value is replaced by the result. |
| `a` | `const: @mpd_t` | [in] First candidate compared by magnitude. |
| `b` | `const: @mpd_t` | [in] Second candidate compared by magnitude. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_max_mag ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_max_mag`](../number.lm2#L9572):**

```lm2
number\decimal\mpdecimal\max_mag(input_result input_a input_b input_ctx)
```

**C implementation:** [mpsignal.c:732](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-732)

Source: [mpdecimal.h.in:623](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-623) · [LMX adapter: number.lm2:9517](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9517) · [mpsignal.c:732](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-732) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:9517](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9517)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_1befae0ab82d0953"></a>
## `mpd_maxcoeff`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `ctx` | `@mpd_context_t` | Decimal arithmetic context: precision, exponent limits, rounding mode, traps and status flags. |

```c
void mpd_maxcoeff ( mpd_t * result , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_maxcoeff`](../number.lm2#L10257):**

```lm2
number\decimal\mpdecimal\maxcoeff(input_result input_ctx)
```

**C implementation:** [mpsignal.c:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-126)

Source: [mpdecimal.h.in:559](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-559) · [LMX adapter: number.lm2:10241](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10241) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-203) · [LMX adapter: number.lm2:10241](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10241) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:10241](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10241)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_2e1278f284eda99b"></a>
## `mpd_maxcontext`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@mpd_context_t` | Decimal arithmetic context: precision, exponent limits, rounding mode, traps and status flags. |

```c
void mpd_maxcontext ( mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_maxcontext`](../number.lm2#L11209):**

```lm2
number\decimal\mpdecimal\maxcontext(input_ctx)
```

**C implementation:** [context.c:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=en#line-86)

Source: [mpdecimal.h.in:271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-271) · [LMX adapter: number.lm2:11192](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-11192) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-203) · [LMX adapter: number.lm2:11192](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-11192)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_02d329312e25acd8"></a>
## `mpd_min`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving the lesser of a and b. The stored numeric value is replaced by the result. |
| `a` | `const: @mpd_t` | [in] First candidate decimal value. |
| `b` | `const: @mpd_t` | [in] Second candidate decimal value. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_min ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_min`](../number.lm2#L9582):**

```lm2
number\decimal\mpdecimal\min(input_result input_a input_b input_ctx)
```

**C implementation:** [mpsignal.c:740](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-740)

Source: [mpdecimal.h.in:624](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-624) · [LMX adapter: number.lm2:9517](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9517) · [mpsignal.c:740](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-740) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:9517](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9517)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_f4a3d6c350632d60"></a>
## `mpd_min_mag`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving the selected value with lesser magnitude. The stored numeric value is replaced by the result. |
| `a` | `const: @mpd_t` | [in] First candidate compared by magnitude. |
| `b` | `const: @mpd_t` | [in] Second candidate compared by magnitude. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_min_mag ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_min_mag`](../number.lm2#L9592):**

```lm2
number\decimal\mpdecimal\min_mag(input_result input_a input_b input_ctx)
```

**C implementation:** [mpsignal.c:748](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-748)

Source: [mpdecimal.h.in:625](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-625) · [LMX adapter: number.lm2:9517](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9517) · [mpsignal.c:748](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-748) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:9517](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9517)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_992d33353bcc8903"></a>
## `mpd_minalloc`

Reduce memory size for the coefficient to MPD_MINALLOC. In theory, realloc may fail even when reducing the memory size. But in that case the old memory area is always big enough, so checking for MPD_Malloc_error is not imperative.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |

```c
void mpd_minalloc ( mpd_t * result )
```

**Native result:** `void`.

**Call shape [`mpd_minalloc`](../number.lm2#L11250):**

```lm2
number\decimal\mpdecimal\minalloc(input_result)
```

**C implementation:** [mpdecimal.c:572](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-572)

Source: [mpdecimal.c:565](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-565) · [mpdecimal.h.in:793](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-793) · [LMX adapter: number.lm2:11235](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-11235) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:11235](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-11235)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_ee73ef4823f9361a"></a>
## `mpd_minus`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving the negation of a. The stored numeric value is replaced by the result. |
| `a` | `const: @mpd_t` | [in] Decimal input used to compute the negation of a. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_minus ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_minus`](../number.lm2#L9879):**

```lm2
number\decimal\mpdecimal\minus(input_result input_a input_ctx)
```

**C implementation:** [mpsignal.c:756](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-756)

Source: [mpdecimal.h.in:626](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-626) · [LMX adapter: number.lm2:9750](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9750) · [mpsignal.c:756](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-756) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:9750](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9750)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_751febe7d1019078"></a>
## `mpd_msd`

most significant digit of a word

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `word` | `mpd_uint_t` | Internal coefficient word inspected for parity, extreme decimal digit or decimal digit count. † |

**LMX result type:** `mpd_uint_t`.

```c
mpd_uint_t mpd_msd ( mpd_uint_t word )
```

**Native result:** `mpd_uint_t`.

**Call shape [`mpd_msd`](../number.lm2#L10780):**

```lm2
number\decimal\mpdecimal\msd(input_word)
```

<details>
<summary>Details from the library documentation</summary>

Most significant digit of a word

</details>

**C implementation:** [mpdecimal.c:230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-230)

Source: [mpdecimal.c:228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-228) · [mpdecimal.h.in:683](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-683) · [LMX adapter: number.lm2:10766](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10766) · [mpdecimal.h.in:684](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-684) · [LMX adapter: number.lm2:10766](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10766)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_e04b279200f89c9e"></a>
## `mpd_msword`

Most significant word

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `const: @mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |

**LMX result type:** `mpd_uint_t`.

```c
mpd_uint_t mpd_msword ( const mpd_t * dec )
```

**Native result:** `mpd_uint_t`.

**Call shape [`mpd_msword`](../number.lm2#L11147):**

```lm2
number\decimal\mpdecimal\msword(input_dec)
```

**C implementation:** [mpdecimal.c:222](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-222)

Source: [mpdecimal.c:220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-220) · [mpdecimal.h.in:681](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-681) · [LMX adapter: number.lm2:11140](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-11140) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:11140](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-11140)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_658171793694bd94"></a>
## `mpd_mul`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination whose value is replaced with a * b, rounded according to ctx. Supply decimal storage such as an object returned by mpd_qnew or mpd_new; its previous numeric value is not an operand. |
| `a` | `const: @mpd_t` | [in] First decimal factor. |
| `b` | `const: @mpd_t` | [in] Second decimal factor. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic settings for precision, exponent limits, rounding and clamp. The operation also ORs its condition flags into ctx.status and invokes the trap handler for conditions selected by ctx.traps. |

```c
void mpd_mul ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_mul`](../number.lm2#L9604):**

```lm2
number\decimal\mpdecimal\mul(input_result input_a input_b input_ctx)
```

**C implementation:** [mpsignal.c:764](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-764)

Source: [mpdecimal.h.in:627](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-627) · [LMX adapter: number.lm2:9517](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9517) · [mpsignal.c:763](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-763) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-203) · [LMX adapter: number.lm2:9517](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9517) · [context.c:277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=en#line-277) · [mpalloc.c:180](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpalloc.c&lang=en#line-180)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_7d4fbb46411386b2"></a>
## `mpd_mul_i32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a * b. The stored numeric value is replaced by the result. |
| `a` | `const: @mpd_t` | [in] First factor. |
| `b` | `int32_t` | [in] Second factor. This entry point receives b as a native integer and converts it to decimal for the arithmetic. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_mul_i32 ( mpd_t * result , const mpd_t * a , int32_t b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_mul_i32`](../number.lm2#L8187):**

```lm2
number\decimal\mpdecimal\mul_i32(input_result input_a input_b input_ctx)
```

**C implementation:** [mpsignal.c:780](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-780)

Source: [mpdecimal.h.in:629](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-629) · [LMX adapter: number.lm2:8152](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8152) · [mpsignal.c:780](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-780) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:8152](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8152)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_6dfc76af2e264aa9"></a>
## `mpd_mul_i64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a * b. The stored numeric value is replaced by the result. |
| `a` | `const: @mpd_t` | [in] First factor. |
| `b` | `int64_t` | [in] Second factor. This entry point receives b as a native integer and converts it to decimal for the arithmetic. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_mul_i64 ( mpd_t * result , const mpd_t * a , int64_t b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_mul_i64`](../number.lm2#L8302):**

```lm2
number\decimal\mpdecimal\mul_i64(input_result input_a input_b input_ctx)
```

**C implementation:** [mpsignal.c:789](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-789)

Source: [mpdecimal.h.in:657](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-657) · [LMX adapter: number.lm2:8267](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8267) · [mpsignal.c:789](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-789) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:8267](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8267)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_7163c5353185566f"></a>
## `mpd_mul_ssize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a * b. The stored numeric value is replaced by the result. |
| `a` | `const: @mpd_t` | [in] First factor. |
| `b` | `mpd_ssize_t` | [in] Second factor. This entry point receives b as a native integer and converts it to decimal for the arithmetic. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_mul_ssize ( mpd_t * result , const mpd_t * a , mpd_ssize_t b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_mul_ssize`](../number.lm2#L8476):**

```lm2
number\decimal\mpdecimal\mul_ssize(input_result input_a input_b input_ctx)
```

**C implementation:** [mpsignal.c:772](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-772)

Source: [mpdecimal.h.in:628](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-628) · [LMX adapter: number.lm2:8441](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8441) · [mpsignal.c:772](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-772) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:8441](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8441)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_1b7c6b1492f30dbf"></a>
## `mpd_mul_u32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a * b. The stored numeric value is replaced by the result. |
| `a` | `const: @mpd_t` | [in] First factor. |
| `b` | `uint32_t` | [in] Second factor. This entry point receives b as a native integer and converts it to decimal for the arithmetic. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_mul_u32 ( mpd_t * result , const mpd_t * a , uint32_t b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_mul_u32`](../number.lm2#L10093):**

```lm2
number\decimal\mpdecimal\mul_u32(input_result input_a input_b input_ctx)
```

**C implementation:** [mpsignal.c:806](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-806)

Source: [mpdecimal.h.in:631](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-631) · [LMX adapter: number.lm2:10058](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10058) · [mpsignal.c:806](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-806) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:10058](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10058)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_93dce99ed77f0eba"></a>
## `mpd_mul_u64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a * b. The stored numeric value is replaced by the result. |
| `a` | `const: @mpd_t` | [in] First factor. |
| `b` | `uint64_t` | [in] Second factor. This entry point receives b as a native integer and converts it to decimal for the arithmetic. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_mul_u64 ( mpd_t * result , const mpd_t * a , uint64_t b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_mul_u64`](../number.lm2#L10208):**

```lm2
number\decimal\mpdecimal\mul_u64(input_result input_a input_b input_ctx)
```

**C implementation:** [mpsignal.c:815](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-815)

Source: [mpdecimal.h.in:658](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-658) · [LMX adapter: number.lm2:10173](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10173) · [mpsignal.c:815](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-815) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:10173](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10173)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_8fddc64a4c26fa30"></a>
## `mpd_mul_uint`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a * b. The stored numeric value is replaced by the result. |
| `a` | `const: @mpd_t` | [in] First factor. |
| `b` | `mpd_uint_t` | [in] Second factor. This entry point receives b as a native integer and converts it to decimal for the arithmetic. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_mul_uint ( mpd_t * result , const mpd_t * a , mpd_uint_t b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_mul_uint`](../number.lm2#L8696):**

```lm2
number\decimal\mpdecimal\mul_uint(input_result input_a input_b input_ctx)
```

**C implementation:** [mpsignal.c:798](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-798)

Source: [mpdecimal.h.in:630](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-630) · [LMX adapter: number.lm2:8661](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8661) · [mpsignal.c:798](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-798) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:8661](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8661)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_a5ecc508be7676bd"></a>
## `mpd_new`

Allocate new decimal. Caller can check for NULL or MPD_Malloc_error. Raises on error.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@mpd_context_t` | Decimal arithmetic context: precision, exponent limits, rounding mode, traps and status flags. |

**LMX result type:** `@mpd_t`.

```c
mpd_t * mpd_new ( mpd_context_t * ctx )
```

**Native result:** `mpd_t *`.

**Call shape [`mpd_new`](../number.lm2#L11188):**

```lm2
number\decimal\mpdecimal\new(input_ctx)
```

**C implementation:** [mpalloc.c:189](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpalloc.c&lang=en#line-189)

Source: [mpalloc.c:186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpalloc.c&lang=en#line-186) · [mpdecimal.h.in:786](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-786) · [LMX adapter: number.lm2:11181](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-11181) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-203) · [LMX adapter: number.lm2:11181](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-11181)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_6ac4f06f9d02a7f7"></a>
## `mpd_next_minus`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving the largest representable decimal smaller than a. The stored numeric value is replaced by the result. |
| `a` | `const: @mpd_t` | [in] Decimal input used to compute the largest representable decimal smaller than a. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_next_minus ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_next_minus`](../number.lm2#L9888):**

```lm2
number\decimal\mpdecimal\next_minus(input_result input_a input_ctx)
```

**C implementation:** [mpsignal.c:824](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-824)

Source: [mpdecimal.h.in:632](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-632) · [LMX adapter: number.lm2:9750](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9750) · [mpsignal.c:824](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-824) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:9750](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9750)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_0d6b603ec2cf368e"></a>
## `mpd_next_plus`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving the smallest representable decimal larger than a. The stored numeric value is replaced by the result. |
| `a` | `const: @mpd_t` | [in] Decimal input used to compute the smallest representable decimal larger than a. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_next_plus ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_next_plus`](../number.lm2#L9897):**

```lm2
number\decimal\mpdecimal\next_plus(input_result input_a input_ctx)
```

**C implementation:** [mpsignal.c:832](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-832)

Source: [mpdecimal.h.in:633](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-633) · [LMX adapter: number.lm2:9750](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9750) · [mpsignal.c:832](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-832) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:9750](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9750)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_d674b8be1dd7f132"></a>
## `mpd_next_toward`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving the next representable decimal from a in the direction of b. The stored numeric value is replaced by the result. |
| `a` | `const: @mpd_t` | [in] Starting decimal value. |
| `b` | `const: @mpd_t` | [in] Target value that determines the direction of the representable-number step. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_next_toward ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_next_toward`](../number.lm2#L9614):**

```lm2
number\decimal\mpdecimal\next_toward(input_result input_a input_b input_ctx)
```

**C implementation:** [mpsignal.c:840](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-840)

Source: [mpdecimal.h.in:634](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-634) · [LMX adapter: number.lm2:9517](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9517) · [mpsignal.c:840](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-840) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:9517](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9517)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_1bc23dd33b6e319e"></a>
## `mpd_or`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving the digitwise logical OR of a and b. The stored numeric value is replaced by the result. |
| `a` | `const: @mpd_t` | [in] First logical decimal operand: nonnegative, exponent zero, and coefficient digits 0 or 1. |
| `b` | `const: @mpd_t` | [in] Second logical decimal operand: nonnegative, exponent zero, and coefficient digits 0 or 1. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_or ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_or`](../number.lm2#L9626):**

```lm2
number\decimal\mpdecimal\or(input_result input_a input_b input_ctx)
```

**C implementation:** [mpsignal.c:390](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-390)

Source: [mpdecimal.h.in:589](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-589) · [LMX adapter: number.lm2:9517](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9517) · [mpsignal.c:390](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-390) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:9517](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9517)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_a808ad21e2c84351"></a>
## `mpd_parse_fmt_str`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `spec` | `@mpd_spec_t` | Decimal formatting settings: field width, precision, numeric notation, alignment, sign and digit separators. |
| `fmt` | `const: @char` | Format specification parsed into the decimal formatting descriptor. † |
| `caps` | `int` | Default uppercase/lowercase preference for formatting. † |

**LMX result type:** `int`.

```c
int mpd_parse_fmt_str ( mpd_spec_t * spec , const char * fmt , int caps )
```

**Native result:** `int`.

**Call shape [`mpd_parse_fmt_str`](../number.lm2#L7542):**

```lm2
number\decimal\mpdecimal\parse_fmt_str(input_spec input_fmt input_caps)
```

**C implementation:** [io.c:790](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=en#line-790)

Source: [mpdecimal.h.in:373](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-373) · [LMX adapter: number.lm2:7532](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7532) · [mpdecimal.h.in:354](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-354) · [LMX adapter: number.lm2:7532](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7532)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Scientific notation](https://en.wikipedia.org/wiki/Scientific_notation) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_3cf0f91b99ff1b71"></a>
## `mpd_plus`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a under the context rounding rules. The stored numeric value is replaced by the result. |
| `a` | `const: @mpd_t` | [in] Decimal input used to compute a under the context rounding rules. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_plus ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_plus`](../number.lm2#L9906):**

```lm2
number\decimal\mpdecimal\plus(input_result input_a input_ctx)
```

**C implementation:** [mpsignal.c:848](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-848)

Source: [mpdecimal.h.in:635](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-635) · [LMX adapter: number.lm2:9750](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9750) · [mpsignal.c:848](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-848) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:9750](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9750)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_0ef0772c3b4bcb54"></a>
## `mpd_pow`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving base raised to exp. The stored numeric value is replaced by the result. |
| `base` | `const: @mpd_t` | [in] Decimal base of the power. |
| `exp` | `const: @mpd_t` | [in] Decimal exponent of the power. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_pow ( mpd_t * result , const mpd_t * base , const mpd_t * exp , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_pow`](../number.lm2#L9710):**

```lm2
number\decimal\mpdecimal\pow(input_result input_base input_exp input_ctx)
```

**C implementation:** [mpsignal.c:856](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-856)

Source: [mpdecimal.h.in:636](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-636) · [LMX adapter: number.lm2:9699](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9699) · [mpsignal.c:856](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-856) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:9699](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9699)

**Further reading:** [DevDocs: pow (related C operation)](https://devdocs.io/c/numeric/math/pow) · [Wikipedia: Exponentiation](https://en.wikipedia.org/wiki/Exponentiation) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_cec3100ecd97d96f"></a>
## `mpd_powmod`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving base raised to exp modulo mod. The stored numeric value is replaced by the result. |
| `base` | `const: @mpd_t` | [in] Decimal base of the power. |
| `exp` | `const: @mpd_t` | [in] Decimal exponent of the power. |
| `mod` | `const: @mpd_t` | [in] Modulus used to reduce the power result; the modular-power operands must be integral values. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_powmod ( mpd_t * result , const mpd_t * base , const mpd_t * exp , const mpd_t * mod , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_powmod`](../number.lm2#L9417):**

```lm2
number\decimal\mpdecimal\powmod(input_result input_base input_exp input_mod input_ctx)
```

**C implementation:** [mpsignal.c:864](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-864)

Source: [mpdecimal.h.in:637](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-637) · [LMX adapter: number.lm2:9404](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9404) · [mpsignal.c:864](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-864) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:9404](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9404)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Exponentiation](https://en.wikipedia.org/wiki/Exponentiation) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_8aadd68b829eada2"></a>
## `mpd_print`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `const: @mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |

```c
void mpd_print ( const mpd_t * dec )
```

**Native result:** `void`.

**Call shape [`mpd_print`](../number.lm2#L11167):**

```lm2
number\decimal\mpdecimal\print(input_dec)
```

**C implementation:** [io.c:1598](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=en#line-1598)

Source: [mpdecimal.h.in:387](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-387) · [LMX adapter: number.lm2:11162](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-11162) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:11162](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-11162)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_b99290af41e6056e"></a>
## `mpd_qabs`

The absolute value of a. If a is negative, the result is the same as the result of the minus operation. Otherwise, the result is the result of the plus operation.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving the absolute value of a. The stored numeric value is replaced by the result. |
| `a` | `const: @mpd_t` | [in] Decimal input used to compute the absolute value of a. |
| `ctx` | `const: @mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qabs ( mpd_t * result , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `void`.

**Call shape [`mpd_qabs`](../number.lm2#L8747):**

```lm2
number\decimal\mpdecimal\qabs(input_result input_a input_ctx input_status)
```

**C implementation:** [mpdecimal.c:3291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3291)

Source: [mpdecimal.c:3285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3285) · [mpdecimal.h.in:474](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-474) · [LMX adapter: number.lm2:8732](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8732) · [mpdecimal.c:3291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3291) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:8732](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8732)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_71229a12ce10b866"></a>
## `mpd_qabs_uint`

Same as above, but gets the absolute value, i.e. the sign is ignored.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `const: @mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `status` | `@uint32_t` | Bit-mask accumulator receiving arithmetic, conversion or allocation conditions via bitwise OR. † |

**LMX result type:** `mpd_uint_t`.

```c
mpd_uint_t mpd_qabs_uint ( const mpd_t * dec , uint32_t * status )
```

**Native result:** `mpd_uint_t`.

**Call shape [`mpd_qabs_uint`](../number.lm2#L7352):**

```lm2
number\decimal\mpdecimal\qabs_uint(input_dec input_status)
```

**C implementation:** [mpdecimal.c:1405](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1405)

Source: [mpdecimal.c:1403](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1403) · [mpdecimal.h.in:422](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-422) · [LMX adapter: number.lm2:7342](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7342) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:7342](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7342)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_b79dfc9443157755"></a>
## `mpd_qadd`

Add a and b.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination whose value is replaced with a + b, rounded according to ctx. Supply decimal storage such as an object returned by mpd_qnew or mpd_new; its previous numeric value is not an operand. |
| `a` | `const: @mpd_t` | [in] First decimal addend. |
| `b` | `const: @mpd_t` | [in] Second decimal addend. |
| `ctx` | `const: @mpd_context_t` | [in] Arithmetic settings used for this result: decimal precision, exponent limits, rounding and clamp mode. This quiet operation reports new conditions through status. |
| `status` | `@uint32_t` | [in,out] Accumulator for decimal arithmetic condition flags raised by this operation, such as rounding, inexactness or division by zero. New bits are ORed into the existing value; start with 0 to collect only this call's conditions. |

```c
void mpd_qadd ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `void`.

**Call shape [`mpd_qadd`](../number.lm2#L9123):**

```lm2
number\decimal\mpdecimal\qadd(input_result input_a input_b input_ctx input_status)
```

**C implementation:** [mpdecimal.c:3493](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3493)

Source: [mpdecimal.c:3491](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3491) · [mpdecimal.h.in:488](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-488) · [LMX adapter: number.lm2:9106](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9106) · [mpdecimal.c:3492](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3492) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-203) · [LMX adapter: number.lm2:9106](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9106) · [mpalloc.c:180](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpalloc.c&lang=en#line-180) · [mpdecimal.h.in:216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-216) · [LMX adapter: number.lm2:9106](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9106)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_606e3e1110cf4caa"></a>
## `mpd_qadd_i32`

Add decimal and int32_t.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a + b. The stored numeric value is replaced by the result. |
| `a` | `const: @mpd_t` | [in] First addend. |
| `b` | `int32_t` | [in] Second addend. This entry point receives b as a native integer and converts it to decimal for the arithmetic. |
| `ctx` | `const: @mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qadd_i32 ( mpd_t * result , const mpd_t * a , int32_t b , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `void`.

**Call shape [`mpd_qadd_i32`](../number.lm2#L8106):**

```lm2
number\decimal\mpdecimal\qadd_i32(input_result input_a input_b input_ctx input_status)
```

**C implementation:** [mpdecimal.c:3611](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3611)

Source: [mpdecimal.c:3609](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3609) · [mpdecimal.h.in:490](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-490) · [LMX adapter: number.lm2:8089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8089) · [mpdecimal.c:3611](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3611) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:8089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8089)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_883b11bcdea005c4"></a>
## `mpd_qadd_i64`

Add decimal and int64_t.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a + b. The stored numeric value is replaced by the result. |
| `a` | `const: @mpd_t` | [in] First addend. |
| `b` | `int64_t` | [in] Second addend. This entry point receives b as a native integer and converts it to decimal for the arithmetic. |
| `ctx` | `const: @mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qadd_i64 ( mpd_t * result , const mpd_t * a , int64_t b , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `void`.

**Call shape [`mpd_qadd_i64`](../number.lm2#L8220):**

```lm2
number\decimal\mpdecimal\qadd_i64(input_result input_a input_b input_ctx input_status)
```

**C implementation — source variants:** [mpdecimal.c:3628](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3628) · [mpdecimal.c:3644](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3644)

Source: [mpdecimal.c:3626](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3626) · [mpdecimal.h.in:522](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-522) · [LMX adapter: number.lm2:8203](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8203) · [mpdecimal.c:3628](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3628) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:8203](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8203)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_e0f96347066959b0"></a>
## `mpd_qadd_ssize`

Add decimal and mpd_ssize_t.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a + b. The stored numeric value is replaced by the result. |
| `a` | `const: @mpd_t` | [in] First addend. |
| `b` | `mpd_ssize_t` | [in] Second addend. This entry point receives b as a native integer and converts it to decimal for the arithmetic. |
| `ctx` | `const: @mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qadd_ssize ( mpd_t * result , const mpd_t * a , mpd_ssize_t b , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `void`.

**Call shape [`mpd_qadd_ssize`](../number.lm2#L8335):**

```lm2
number\decimal\mpdecimal\qadd_ssize(input_result input_a input_b input_ctx input_status)
```

**C implementation:** [mpdecimal.c:3555](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3555)

Source: [mpdecimal.c:3553](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3553) · [mpdecimal.h.in:489](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-489) · [LMX adapter: number.lm2:8318](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8318) · [mpdecimal.c:3555](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3555) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:8318](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8318)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_ddd8e28f7c76f34b"></a>
## `mpd_qadd_u32`

Add decimal and uint32_t.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a + b. The stored numeric value is replaced by the result. |
| `a` | `const: @mpd_t` | [in] First addend. |
| `b` | `uint32_t` | [in] Second addend. This entry point receives b as a native integer and converts it to decimal for the arithmetic. |
| `ctx` | `const: @mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qadd_u32 ( mpd_t * result , const mpd_t * a , uint32_t b , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `void`.

**Call shape [`mpd_qadd_u32`](../number.lm2#L10012):**

```lm2
number\decimal\mpdecimal\qadd_u32(input_result input_a input_b input_ctx input_status)
```

**C implementation:** [mpdecimal.c:3619](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3619)

Source: [mpdecimal.c:3617](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3617) · [mpdecimal.h.in:492](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-492) · [LMX adapter: number.lm2:9995](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9995) · [mpdecimal.c:3619](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3619) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:9995](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9995)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_3ca6baf373ac8d93"></a>
## `mpd_qadd_u64`

Add decimal and uint64_t.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a + b. The stored numeric value is replaced by the result. |
| `a` | `const: @mpd_t` | [in] First addend. |
| `b` | `uint64_t` | [in] Second addend. This entry point receives b as a native integer and converts it to decimal for the arithmetic. |
| `ctx` | `const: @mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qadd_u64 ( mpd_t * result , const mpd_t * a , uint64_t b , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `void`.

**Call shape [`mpd_qadd_u64`](../number.lm2#L10126):**

```lm2
number\decimal\mpdecimal\qadd_u64(input_result input_a input_b input_ctx input_status)
```

**C implementation — source variants:** [mpdecimal.c:3636](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3636) · [mpdecimal.c:3658](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3658)

Source: [mpdecimal.c:3634](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3634) · [mpdecimal.h.in:523](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-523) · [LMX adapter: number.lm2:10109](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10109) · [mpdecimal.c:3636](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3636) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:10109](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10109)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_b0dfb4fa5a0cb834"></a>
## `mpd_qadd_uint`

Add decimal and mpd_uint_t.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a + b. The stored numeric value is replaced by the result. |
| `a` | `const: @mpd_t` | [in] First addend. |
| `b` | `mpd_uint_t` | [in] Second addend. This entry point receives b as a native integer and converts it to decimal for the arithmetic. |
| `ctx` | `const: @mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qadd_uint ( mpd_t * result , const mpd_t * a , mpd_uint_t b , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `void`.

**Call shape [`mpd_qadd_uint`](../number.lm2#L8614):**

```lm2
number\decimal\mpdecimal\qadd_uint(input_result input_a input_b input_ctx input_status)
```

**C implementation:** [mpdecimal.c:3569](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3569)

Source: [mpdecimal.c:3567](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3567) · [mpdecimal.h.in:491](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-491) · [LMX adapter: number.lm2:8597](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8597) · [mpdecimal.c:3569](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3569) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:8597](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8597)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_4f79ca6e450aac40"></a>
## `mpd_qand`

Logical And

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving the digitwise logical AND of a and b. The stored numeric value is replaced by the result. |
| `a` | `const: @mpd_t` | [in] First logical decimal operand: nonnegative, exponent zero, and coefficient digits 0 or 1. |
| `b` | `const: @mpd_t` | [in] Second logical decimal operand: nonnegative, exponent zero, and coefficient digits 0 or 1. |
| `ctx` | `const: @mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qand ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `void`.

**Call shape [`mpd_qand`](../number.lm2#L9138):**

```lm2
number\decimal\mpdecimal\qand(input_result input_a input_b input_ctx input_status)
```

**C implementation:** [mpdecimal.c:2679](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2679)

Source: [mpdecimal.c:2677](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2677) · [mpdecimal.h.in:445](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-445) · [LMX adapter: number.lm2:9106](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9106) · [mpdecimal.c:2679](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2679) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:9106](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9106)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_e5c59dd6791dd0ee"></a>
## `mpd_qceil`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving the least integral value not less than a. The stored numeric value is replaced by the result. |
| `a` | `const: @mpd_t` | [in] Decimal input used to compute the least integral value not less than a. |
| `ctx` | `const: @mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qceil ( mpd_t * result , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `void`.

**Call shape [`mpd_qceil`](../number.lm2#L8758):**

```lm2
number\decimal\mpdecimal\qceil(input_result input_a input_ctx input_status)
```

**C implementation:** [mpdecimal.c:7519](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-7519)

Source: [mpdecimal.h.in:472](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-472) · [LMX adapter: number.lm2:8732](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8732) · [mpdecimal.c:7519](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-7519) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:8732](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8732)

**Further reading:** [DevDocs: ceil (related C operation)](https://devdocs.io/c/numeric/math/ceil) · [Wikipedia: Rounding](https://en.wikipedia.org/wiki/Rounding) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_670008978d38ee2a"></a>
## `mpd_qcheck_nan`

quiet functions

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `nanresult` | `@mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `a` | `const: @mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `ctx` | `const: @mpd_context_t` | Decimal arithmetic context: precision, exponent limits, rounding mode, traps and status flags. |
| `status` | `@uint32_t` | Bit-mask accumulator receiving arithmetic, conversion or allocation conditions via bitwise OR. † |

**LMX result type:** `int`.

```c
int mpd_qcheck_nan ( mpd_t * nanresult , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `int`.

**Call shape [`mpd_qcheck_nan`](../number.lm2#L8728):**

```lm2
number\decimal\mpdecimal\qcheck_nan(input_nanresult input_a input_ctx input_status)
```

<details>
<summary>Details from the library documentation</summary>

Check if the operand is NaN, copy to result and return 1 if this is
the case. Copying can fail since NaNs are allowed to have a payload that
does not fit in MPD_MINALLOC.

</details>

**C implementation:** [mpdecimal.c:1622](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1622)

Source: [mpdecimal.c:1616](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1616) · [mpdecimal.h.in:431](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-431) · [LMX adapter: number.lm2:8712](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8712) · [mpdecimal.h.in:432](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-432) · [LMX adapter: number.lm2:8712](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8712) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:8712](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8712) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-203) · [LMX adapter: number.lm2:8712](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8712)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_bcc60070c8ec89c0"></a>
## `mpd_qcheck_nans`

Check if either operand is NaN, copy to result and return 1 if this is the case. Copying can fail since NaNs are allowed to have a payload that does not fit in MPD_MINALLOC.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `nanresult` | `@mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `a` | `const: @mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `b` | `const: @mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `ctx` | `const: @mpd_context_t` | Decimal arithmetic context: precision, exponent limits, rounding mode, traps and status flags. |
| `status` | `@uint32_t` | Bit-mask accumulator receiving arithmetic, conversion or allocation conditions via bitwise OR. † |

**LMX result type:** `int`.

```c
int mpd_qcheck_nans ( mpd_t * nanresult , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `int`.

**Call shape [`mpd_qcheck_nans`](../number.lm2#L9000):**

```lm2
number\decimal\mpdecimal\qcheck_nans(input_nanresult input_a input_b input_ctx input_status)
```

**C implementation:** [mpdecimal.c:1641](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1641)

Source: [mpdecimal.c:1635](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1635) · [mpdecimal.h.in:433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-433) · [LMX adapter: number.lm2:8981](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8981) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:8981](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8981) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-203) · [LMX adapter: number.lm2:8981](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8981)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_020356dd5cf38d5f"></a>
## `mpd_qcmp`

Compare two values and return an integer result.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `b` | `const: @mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `status` | `@uint32_t` | Bit-mask accumulator receiving arithmetic, conversion or allocation conditions via bitwise OR. † |

**LMX result type:** `int`.

```c
int mpd_qcmp ( const mpd_t * a , const mpd_t * b , uint32_t * status )
```

**Native result:** `int`.

**Call shape [`mpd_qcmp`](../number.lm2#L7206):**

```lm2
number\decimal\mpdecimal\qcmp(input_a input_b input_status)
```

**C implementation:** [mpdecimal.c:2326](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2326)

Source: [mpdecimal.c:2324](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2324) · [mpdecimal.h.in:460](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-460) · [LMX adapter: number.lm2:7194](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7194) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:7194](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7194)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_7f9ce503b5d41254"></a>
## `mpd_qcompare`

Compare a and b, convert the usual integer result to a decimal and store it in 'result'. For convenience, the integer result of the comparison is returned. Comparisons involving NaNs return NaN/INT_MAX.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `a` | `const: @mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `b` | `const: @mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `ctx` | `const: @mpd_context_t` | Decimal arithmetic context: precision, exponent limits, rounding mode, traps and status flags. |
| `status` | `@uint32_t` | Bit-mask accumulator receiving arithmetic, conversion or allocation conditions via bitwise OR. † |

**LMX result type:** `int`.

```c
int mpd_qcompare ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `int`.

**Call shape [`mpd_qcompare`](../number.lm2#L9087):**

```lm2
number\decimal\mpdecimal\qcompare(input_result input_a input_b input_ctx input_status)
```

**C implementation:** [mpdecimal.c:2344](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2344)

Source: [mpdecimal.c:2338](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2338) · [mpdecimal.h.in:461](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-461) · [LMX adapter: number.lm2:9068](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9068) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:9068](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9068) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-203) · [LMX adapter: number.lm2:9068](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9068)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_efb7fa4825a621ec"></a>
## `mpd_qcompare_signal`

Same as mpd_compare(), but signal for all NaNs, i.e. also for quiet NaNs.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `a` | `const: @mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `b` | `const: @mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `ctx` | `const: @mpd_context_t` | Decimal arithmetic context: precision, exponent limits, rounding mode, traps and status flags. |
| `status` | `@uint32_t` | Bit-mask accumulator receiving arithmetic, conversion or allocation conditions via bitwise OR. † |

**LMX result type:** `int`.

```c
int mpd_qcompare_signal ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `int`.

**Call shape [`mpd_qcompare_signal`](../number.lm2#L9102):**

```lm2
number\decimal\mpdecimal\qcompare_signal(input_result input_a input_b input_ctx input_status)
```

**C implementation:** [mpdecimal.c:2362](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2362)

Source: [mpdecimal.c:2360](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2360) · [mpdecimal.h.in:462](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-462) · [LMX adapter: number.lm2:9068](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9068) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:9068](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9068) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-203) · [LMX adapter: number.lm2:9068](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9068)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_9b320d3db0ab648d"></a>
## `mpd_qcopy`

Copy a decimal. In case of an error, status is set to MPD_Malloc_error.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a. The stored numeric value is replaced by the result. |
| `a` | `const: @mpd_t` | [in] Source decimal value to copy. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

**LMX result type:** `int`.

```c
int mpd_qcopy ( mpd_t * result , const mpd_t * a , uint32_t * status )
```

**Native result:** `int`.

**Call shape [`mpd_qcopy`](../number.lm2#L9970):**

```lm2
number\decimal\mpdecimal\qcopy(input_result input_a input_status)
```

**C implementation:** [mpdecimal.c:2001](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2001)

Source: [mpdecimal.c:1997](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1997) · [mpdecimal.h.in:438](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-438) · [LMX adapter: number.lm2:9958](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9958) · [mpdecimal.c:2001](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2001) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:9958](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9958)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_c5a62eca2e305b12"></a>
## `mpd_qcopy_abs`

Copy a decimal and set the sign to positive. In case of an error, the status is set to MPD_Malloc_error.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving the absolute value of a. The stored numeric value is replaced by the result. |
| `a` | `const: @mpd_t` | [in] Source decimal value to copy. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

**LMX result type:** `int`.

```c
int mpd_qcopy_abs ( mpd_t * result , const mpd_t * a , uint32_t * status )
```

**Native result:** `int`.

**Call shape [`mpd_qcopy_abs`](../number.lm2#L9980):**

```lm2
number\decimal\mpdecimal\qcopy_abs(input_result input_a input_status)
```

**C implementation:** [mpdecimal.c:2080](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2080)

Source: [mpdecimal.c:2075](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2075) · [mpdecimal.h.in:441](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-441) · [LMX adapter: number.lm2:9958](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9958) · [mpdecimal.c:2080](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2080) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:9958](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9958)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_8659fee3d7ef72f3"></a>
## `mpd_qcopy_cxx`

Same as mpd_qcopy, but do not set the result to NaN on failure.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `a` | `const: @mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |

**LMX result type:** `int`.

```c
int mpd_qcopy_cxx ( mpd_t * result , const mpd_t * a )
```

**Native result:** `int`.

**Call shape [`mpd_qcopy_cxx`](../number.lm2#L8062):**

```lm2
number\decimal\mpdecimal\qcopy_cxx(input_result input_a)
```

**C implementation:** [mpdecimal.c:2020](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2020)

Source: [mpdecimal.c:2018](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2018) · [mpdecimal.h.in:439](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-439) · [LMX adapter: number.lm2:8052](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8052) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:8052](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8052)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_75203af1e97af0bd"></a>
## `mpd_qcopy_negate`

Copy a decimal and negate the sign. In case of an error, the status is set to MPD_Malloc_error.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a with its sign reversed. The stored numeric value is replaced by the result. |
| `a` | `const: @mpd_t` | [in] Source decimal value to copy. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

**LMX result type:** `int`.

```c
int mpd_qcopy_negate ( mpd_t * result , const mpd_t * a , uint32_t * status )
```

**Native result:** `int`.

**Call shape [`mpd_qcopy_negate`](../number.lm2#L9990):**

```lm2
number\decimal\mpdecimal\qcopy_negate(input_result input_a input_status)
```

**C implementation:** [mpdecimal.c:2094](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2094)

Source: [mpdecimal.c:2089](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2089) · [mpdecimal.h.in:442](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-442) · [LMX adapter: number.lm2:9958](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9958) · [mpdecimal.c:2094](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2094) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:9958](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9958)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_149f4d77a49a1627"></a>
## `mpd_qcopy_sign`

Copy a decimal, setting the sign of the first operand to the sign of the second operand. In case of an error, the status is set to MPD_Malloc_error.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving the value of a with the sign of b. The stored numeric value is replaced by the result. |
| `a` | `const: @mpd_t` | [in] Source decimal value to copy. |
| `b` | `const: @mpd_t` | [in] Decimal value supplying only the sign of the copied result. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

**LMX result type:** `int`.

```c
int mpd_qcopy_sign ( mpd_t * result , const mpd_t * a , const mpd_t * b , uint32_t * status )
```

**Native result:** `int`.

**Call shape [`mpd_qcopy_sign`](../number.lm2#L9729):**

```lm2
number\decimal\mpdecimal\qcopy_sign(input_result input_a input_b input_status)
```

**C implementation:** [mpdecimal.c:2108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2108)

Source: [mpdecimal.c:2103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2103) · [mpdecimal.h.in:443](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-443) · [LMX adapter: number.lm2:9715](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9715) · [mpdecimal.c:2108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2108) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:9715](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9715)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_675e1a28f6926ab4"></a>
## `mpd_qdiv`

Divide a by b.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `q` | `@mpd_t` | [out] Initialized decimal destination whose value is replaced with a / b, rounded according to ctx. Supply decimal storage such as an object returned by mpd_qnew or mpd_new; its previous numeric value is not an operand. |
| `a` | `const: @mpd_t` | [in] Decimal dividend: the numerator of the quotient. |
| `b` | `const: @mpd_t` | [in] Decimal divisor: the denominator of the quotient; zero is handled by the decimal arithmetic status rules. |
| `ctx` | `const: @mpd_context_t` | [in] Arithmetic settings used for this result: decimal precision, exponent limits, rounding and clamp mode. This quiet operation reports new conditions through status. |
| `status` | `@uint32_t` | [in,out] Accumulator for decimal arithmetic condition flags raised by this operation, such as rounding, inexactness or division by zero. New bits are ORed into the existing value; start with 0 to collect only this call's conditions. |

```c
void mpd_qdiv ( mpd_t * q , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `void`.

**Call shape [`mpd_qdiv`](../number.lm2#L9022):**

```lm2
number\decimal\mpdecimal\qdiv(input_q input_a input_b input_ctx input_status)
```

**C implementation:** [mpdecimal.c:3877](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3877)

Source: [mpdecimal.c:3875](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3875) · [mpdecimal.h.in:504](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-504) · [LMX adapter: number.lm2:9004](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9004) · [mpdecimal.c:3876](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3876) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-203) · [LMX adapter: number.lm2:9004](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9004) · [mpalloc.c:180](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpalloc.c&lang=en#line-180) · [mpdecimal.h.in:216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-216) · [LMX adapter: number.lm2:9004](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9004)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_ff9f4e346eb8a039"></a>
## `mpd_qdiv_i32`

Divide decimal by int32_t.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a / b. The stored numeric value is replaced by the result. |
| `a` | `const: @mpd_t` | [in] Dividend (numerator). |
| `b` | `int32_t` | [in] Divisor (denominator). This entry point receives b as a native integer and converts it to decimal for the arithmetic. |
| `ctx` | `const: @mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qdiv_i32 ( mpd_t * result , const mpd_t * a , int32_t b , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `void`.

**Call shape [`mpd_qdiv_i32`](../number.lm2#L8120):**

```lm2
number\decimal\mpdecimal\qdiv_i32(input_result input_a input_b input_ctx input_status)
```

**C implementation:** [mpdecimal.c:4219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-4219)

Source: [mpdecimal.c:4217](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-4217) · [mpdecimal.h.in:506](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-506) · [LMX adapter: number.lm2:8089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8089) · [mpdecimal.c:4219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-4219) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:8089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8089)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_ca1392721b2366b2"></a>
## `mpd_qdiv_i64`

Divide decimal by int64_t.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a / b. The stored numeric value is replaced by the result. |
| `a` | `const: @mpd_t` | [in] Dividend (numerator). |
| `b` | `int64_t` | [in] Divisor (denominator). This entry point receives b as a native integer and converts it to decimal for the arithmetic. |
| `ctx` | `const: @mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qdiv_i64 ( mpd_t * result , const mpd_t * a , int64_t b , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `void`.

**Call shape [`mpd_qdiv_i64`](../number.lm2#L8234):**

```lm2
number\decimal\mpdecimal\qdiv_i64(input_result input_a input_b input_ctx input_status)
```

**C implementation — source variants:** [mpdecimal.c:4236](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-4236) · [mpdecimal.c:4252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-4252)

Source: [mpdecimal.c:4234](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-4234) · [mpdecimal.h.in:528](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-528) · [LMX adapter: number.lm2:8203](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8203) · [mpdecimal.c:4236](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-4236) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:8203](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8203)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_016297d8bbf3779c"></a>
## `mpd_qdiv_ssize`

Divide decimal by mpd_ssize_t.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a / b. The stored numeric value is replaced by the result. |
| `a` | `const: @mpd_t` | [in] Dividend (numerator). |
| `b` | `mpd_ssize_t` | [in] Divisor (denominator). This entry point receives b as a native integer and converts it to decimal for the arithmetic. |
| `ctx` | `const: @mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qdiv_ssize ( mpd_t * result , const mpd_t * a , mpd_ssize_t b , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `void`.

**Call shape [`mpd_qdiv_ssize`](../number.lm2#L8349):**

```lm2
number\decimal\mpdecimal\qdiv_ssize(input_result input_a input_b input_ctx input_status)
```

**C implementation:** [mpdecimal.c:4191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-4191)

Source: [mpdecimal.c:4189](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-4189) · [mpdecimal.h.in:505](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-505) · [LMX adapter: number.lm2:8318](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8318) · [mpdecimal.c:4191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-4191) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:8318](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8318)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_db968b725c18c373"></a>
## `mpd_qdiv_u32`

Divide decimal by uint32_t.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a / b. The stored numeric value is replaced by the result. |
| `a` | `const: @mpd_t` | [in] Dividend (numerator). |
| `b` | `uint32_t` | [in] Divisor (denominator). This entry point receives b as a native integer and converts it to decimal for the arithmetic. |
| `ctx` | `const: @mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qdiv_u32 ( mpd_t * result , const mpd_t * a , uint32_t b , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `void`.

**Call shape [`mpd_qdiv_u32`](../number.lm2#L10026):**

```lm2
number\decimal\mpdecimal\qdiv_u32(input_result input_a input_b input_ctx input_status)
```

**C implementation:** [mpdecimal.c:4227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-4227)

Source: [mpdecimal.c:4225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-4225) · [mpdecimal.h.in:508](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-508) · [LMX adapter: number.lm2:9995](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9995) · [mpdecimal.c:4227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-4227) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:9995](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9995)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_efb3d7b071d5a085"></a>
## `mpd_qdiv_u64`

Divide decimal by uint64_t.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a / b. The stored numeric value is replaced by the result. |
| `a` | `const: @mpd_t` | [in] Dividend (numerator). |
| `b` | `uint64_t` | [in] Divisor (denominator). This entry point receives b as a native integer and converts it to decimal for the arithmetic. |
| `ctx` | `const: @mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qdiv_u64 ( mpd_t * result , const mpd_t * a , uint64_t b , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `void`.

**Call shape [`mpd_qdiv_u64`](../number.lm2#L10140):**

```lm2
number\decimal\mpdecimal\qdiv_u64(input_result input_a input_b input_ctx input_status)
```

**C implementation — source variants:** [mpdecimal.c:4244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-4244) · [mpdecimal.c:4266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-4266)

Source: [mpdecimal.c:4242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-4242) · [mpdecimal.h.in:529](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-529) · [LMX adapter: number.lm2:10109](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10109) · [mpdecimal.c:4244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-4244) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:10109](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10109)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_e3cb76cb8e47cd87"></a>
## `mpd_qdiv_uint`

Divide decimal by mpd_uint_t.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a / b. The stored numeric value is replaced by the result. |
| `a` | `const: @mpd_t` | [in] Dividend (numerator). |
| `b` | `mpd_uint_t` | [in] Divisor (denominator). This entry point receives b as a native integer and converts it to decimal for the arithmetic. |
| `ctx` | `const: @mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qdiv_uint ( mpd_t * result , const mpd_t * a , mpd_uint_t b , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `void`.

**Call shape [`mpd_qdiv_uint`](../number.lm2#L8628):**

```lm2
number\decimal\mpdecimal\qdiv_uint(input_result input_a input_b input_ctx input_status)
```

**C implementation:** [mpdecimal.c:4205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-4205)

Source: [mpdecimal.c:4203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-4203) · [mpdecimal.h.in:507](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-507) · [LMX adapter: number.lm2:8597](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8597) · [mpdecimal.c:4205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-4205) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:8597](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8597)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_6bf299916a8ad17c"></a>
## `mpd_qdivint`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `q` | `@mpd_t` | [out] Initialized decimal destination receiving the integer quotient of a / b. The stored numeric value is replaced by the result. |
| `a` | `const: @mpd_t` | [in] Dividend. |
| `b` | `const: @mpd_t` | [in] Divisor. |
| `ctx` | `const: @mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qdivint ( mpd_t * q , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `void`.

**Call shape [`mpd_qdivint`](../number.lm2#L9034):**

```lm2
number\decimal\mpdecimal\qdivint(input_q input_a input_b input_ctx input_status)
```

**C implementation:** [mpdecimal.c:4147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-4147)

Source: [mpdecimal.h.in:509](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-509) · [LMX adapter: number.lm2:9004](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9004) · [mpdecimal.c:4147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-4147) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:9004](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9004)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_340202c4d1e70c89"></a>
## `mpd_qdivmod`

Integer division with remainder.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `q` | `@mpd_t` | [out] Initialized decimal destination for the integer quotient. |
| `r` | `@mpd_t` | [out] Initialized decimal destination for the remainder. |
| `a` | `const: @mpd_t` | [in] Dividend used for both quotient and remainder. |
| `b` | `const: @mpd_t` | [in] Divisor used for both quotient and remainder. |
| `ctx` | `const: @mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qdivmod ( mpd_t * q , mpd_t * r , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `void`.

**Call shape [`mpd_qdivmod`](../number.lm2#L10277):**

```lm2
number\decimal\mpdecimal\qdivmod(input_q input_r input_a input_b input_ctx input_status)
```

**C implementation:** [mpdecimal.c:4094](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-4094)

Source: [mpdecimal.c:4092](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-4092) · [mpdecimal.h.in:512](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-512) · [LMX adapter: number.lm2:10262](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10262) · [mpdecimal.c:4094](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-4094) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:10262](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10262)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_aef3fb57ade467d9"></a>
## `mpd_qexp`

exp(a)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving the natural exponential of a. The stored numeric value is replaced by the result. |
| `a` | `const: @mpd_t` | [in] Decimal input used to compute the natural exponential of a. |
| `ctx` | `const: @mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qexp ( mpd_t * result , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `void`.

**Call shape [`mpd_qexp`](../number.lm2#L8770):**

```lm2
number\decimal\mpdecimal\qexp(input_result input_a input_ctx input_status)
```

**C implementation:** [mpdecimal.c:4494](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-4494)

Source: [mpdecimal.c:4492](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-4492) · [mpdecimal.h.in:515](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-515) · [LMX adapter: number.lm2:8732](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8732) · [mpdecimal.c:4494](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-4494) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:8732](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8732)

**Further reading:** [DevDocs: exp (related C operation)](https://devdocs.io/c/numeric/math/exp) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_9647db99b3d1b28f"></a>
## `mpd_qexport_u16`

Convert an integer mpd_t to a multiprecision integer with base <= 2**16. The least significant word of the result is (*rdata)[0].

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rdata` | `@@uint16_t` | Address of the output digit-array pointer; export fills the array with digits in the selected radix. † |
| `rlen` | `size_t` | Available output array length measured in uint16_t or uint32_t digits. † |
| `base` | `uint32_t` | Radix used for the external unsigned-digit representation. † |
| `src` | `const: @mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `status` | `@uint32_t` | Bit-mask accumulator receiving arithmetic, conversion or allocation conditions via bitwise OR. † |

**LMX result type:** `size_t`.

```c
size_t mpd_qexport_u16 ( uint16_t * * rdata , size_t rlen , uint32_t base , const mpd_t * src , uint32_t * status )
```

**Result:** In case of success, the exact length of rdata, SIZE_MAX
otherwise.

**Call shape [`mpd_qexport_u16`](../number.lm2#L10559):**

```lm2
number\decimal\mpdecimal\qexport_u16(input_rdata input_rlen input_base input_src input_status)
```

<details>
<summary>Details from the library documentation</summary>

If rdata is NULL, space is allocated by the function and rlen is irrelevant.
In case of an error any allocated storage is freed and rdata is set back to
NULL.

If rdata is non-NULL, it MUST be allocated by one of libmpdec's allocation
functions and rlen MUST be correct. If necessary, the function will resize
rdata. In case of an error the caller must free rdata.

</details>

**C implementation:** [mpdecimal.c:8522](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-8522)

Source: [mpdecimal.c:8506](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-8506) · [mpdecimal.h.in:540](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-540) · [LMX adapter: number.lm2:10540](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10540) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:10540](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10540)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_0805eaa8914e5267"></a>
## `mpd_qexport_u32`

Convert an integer mpd_t to a multiprecision integer with base<=UINT32_MAX. The least significant word of the result is (*rdata)[0].

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rdata` | `@@uint32_t` | Address of the output digit-array pointer; export fills the array with digits in the selected radix. † |
| `rlen` | `size_t` | Available output array length measured in uint16_t or uint32_t digits. † |
| `base` | `uint32_t` | Radix used for the external unsigned-digit representation. † |
| `src` | `const: @mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `status` | `@uint32_t` | Bit-mask accumulator receiving arithmetic, conversion or allocation conditions via bitwise OR. † |

**LMX result type:** `size_t`.

```c
size_t mpd_qexport_u32 ( uint32_t * * rdata , size_t rlen , uint32_t base , const mpd_t * src , uint32_t * status )
```

**Result:** In case of success, the exact length of rdata, SIZE_MAX
otherwise.

**Call shape [`mpd_qexport_u32`](../number.lm2#L10604):**

```lm2
number\decimal\mpdecimal\qexport_u32(input_rdata input_rlen input_base input_src input_status)
```

<details>
<summary>Details from the library documentation</summary>

If rdata is NULL, space is allocated by the function and rlen is irrelevant.
In case of an error any allocated storage is freed and rdata is set back to
NULL.

If rdata is non-NULL, it MUST be allocated by one of libmpdec's allocation
functions and rlen MUST be correct. If necessary, the function will resize
rdata. In case of an error the caller must free rdata.

</details>

**C implementation:** [mpdecimal.c:8601](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-8601)

Source: [mpdecimal.c:8585](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-8585) · [mpdecimal.h.in:542](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-542) · [LMX adapter: number.lm2:10585](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10585) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:10585](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10585)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_b2f41b533db33542"></a>
## `mpd_qfinalize`

Finalize all operations.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [in,out] Existing decimal result to round and adjust to the context precision, exponent limits and clamping rules. |
| `ctx` | `const: @mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qfinalize ( mpd_t * result , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `void`.

**Call shape [`mpd_qfinalize`](../number.lm2#L8036):**

```lm2
number\decimal\mpdecimal\qfinalize(input_result input_ctx input_status)
```

**C implementation:** [mpdecimal.c:1965](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1965)

Source: [mpdecimal.c:1963](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1963) · [mpdecimal.h.in:434](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-434) · [LMX adapter: number.lm2:8024](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8024) · [mpdecimal.c:1965](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1965) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:8024](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8024)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_093dd491fc821701"></a>
## `mpd_qfloor`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving the greatest integral value not greater than a. The stored numeric value is replaced by the result. |
| `a` | `const: @mpd_t` | [in] Decimal input used to compute the greatest integral value not greater than a. |
| `ctx` | `const: @mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qfloor ( mpd_t * result , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `void`.

**Call shape [`mpd_qfloor`](../number.lm2#L8781):**

```lm2
number\decimal\mpdecimal\qfloor(input_result input_a input_ctx input_status)
```

**C implementation:** [mpdecimal.c:7502](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-7502)

Source: [mpdecimal.h.in:471](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-471) · [LMX adapter: number.lm2:8732](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8732) · [mpdecimal.c:7502](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-7502) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:8732](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8732)

**Further reading:** [DevDocs: floor (related C operation)](https://devdocs.io/c/numeric/math/floor) · [Wikipedia: Rounding](https://en.wikipedia.org/wiki/Rounding) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_ec520e2df1f1eab2"></a>
## `mpd_qfma`

Fused multiply-add: (a * b) + c, with a single final rounding.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a * b + c with one final rounding. The stored numeric value is replaced by the result. |
| `a` | `const: @mpd_t` | [in] First multiplicative operand. |
| `b` | `const: @mpd_t` | [in] Second multiplicative operand. |
| `c` | `const: @mpd_t` | [in] Value added to the exact product before the final rounding. |
| `ctx` | `const: @mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qfma ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_t * c , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `void`.

**Call shape [`mpd_qfma`](../number.lm2#L9362):**

```lm2
number\decimal\mpdecimal\qfma(input_result input_a input_b input_c input_ctx input_status)
```

**C implementation:** [mpdecimal.c:4635](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-4635)

Source: [mpdecimal.c:4633](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-4633) · [mpdecimal.h.in:503](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-503) · [LMX adapter: number.lm2:9346](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9346) · [mpdecimal.c:4635](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-4635) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:9346](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9346)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_9debdd19922f91b2"></a>
## `mpd_qformat`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `const: @mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `fmt` | `const: @char` | Format string describing the conversion of values to or from text. † |
| `ctx` | `const: @mpd_context_t` | Decimal arithmetic context: precision, exponent limits, rounding mode, traps and status flags. |
| `status` | `@uint32_t` | Bit-mask accumulator receiving arithmetic, conversion or allocation conditions via bitwise OR. † |

**LMX result type:** `@char`.

```c
char * mpd_qformat ( const mpd_t * dec , const char * fmt , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `char *`.

**Call shape [`mpd_qformat`](../number.lm2#L7075):**

```lm2
number\decimal\mpdecimal\qformat(input_dec input_fmt input_ctx input_status)
```

**C implementation:** [io.c:1413](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=en#line-1413)

Source: [mpdecimal.h.in:375](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-375) · [LMX adapter: number.lm2:7061](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7061) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-203) · [LMX adapter: number.lm2:7061](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7061) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:7061](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7061)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Scientific notation](https://en.wikipedia.org/wiki/Scientific_notation) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_decd3c79bbfa1a25"></a>
## `mpd_qformat_spec`

Return the string representation of an mpd_t, formatted according to 'spec'. The format specification is assumed to be valid. Memory errors are indicated as usual. This function is quiet.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `const: @mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `spec` | `const: @mpd_spec_t` | Decimal formatting settings: field width, precision, numeric notation, alignment, sign and digit separators. |
| `ctx` | `const: @mpd_context_t` | Decimal arithmetic context: precision, exponent limits, rounding mode, traps and status flags. |
| `status` | `@uint32_t` | Bit-mask accumulator receiving arithmetic, conversion or allocation conditions via bitwise OR. † |

**LMX result type:** `@char`.

```c
char * mpd_qformat_spec ( const mpd_t * dec , const mpd_spec_t * spec , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `char *`.

**Call shape [`mpd_qformat_spec`](../number.lm2#L7173):**

```lm2
number\decimal\mpdecimal\qformat_spec(input_dec input_spec input_ctx input_status)
```

**C implementation:** [io.c:1256](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=en#line-1256)

Source: [io.c:1250](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=en#line-1250) · [mpdecimal.h.in:374](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-374) · [LMX adapter: number.lm2:7156](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7156) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-203) · [LMX adapter: number.lm2:7156](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7156) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:7156](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7156) · [mpdecimal.h.in:354](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-354) · [LMX adapter: number.lm2:7156](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7156)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Scientific notation](https://en.wikipedia.org/wiki/Scientific_notation) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_9e35051f12bc7545"></a>
## `mpd_qget_i32`

quietly get an int32_t from a decimal

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `const: @mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `status` | `@uint32_t` | Bit-mask accumulator receiving arithmetic, conversion or allocation conditions via bitwise OR. † |

**LMX result type:** `int32_t`.

```c
int32_t mpd_qget_i32 ( const mpd_t * dec , uint32_t * status )
```

**Native result:** `int32_t`.

**Call shape [`mpd_qget_i32`](../number.lm2#L7310):**

```lm2
number\decimal\mpdecimal\qget_i32(input_dec input_status)
```

**C implementation — source variants:** [mpdecimal.c:1557](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1557) · [mpdecimal.c:1605](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1605)

Source: [mpdecimal.c:1555](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1555) · [mpdecimal.h.in:424](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-424) · [LMX adapter: number.lm2:7300](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7300) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:7300](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7300)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_41254ebc3e87e90a"></a>
## `mpd_qget_i64`

quietly get an int64_t from a decimal

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `const: @mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `status` | `@uint32_t` | Bit-mask accumulator receiving arithmetic, conversion or allocation conditions via bitwise OR. † |

**LMX result type:** `int64_t`.

```c
int64_t mpd_qget_i64 ( const mpd_t * dec , uint32_t * status )
```

**Native result:** `int64_t`.

**Call shape [`mpd_qget_i64`](../number.lm2#L7324):**

```lm2
number\decimal\mpdecimal\qget_i64(input_dec input_status)
```

**C implementation — source variants:** [mpdecimal.c:1531](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1531) · [mpdecimal.c:1587](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1587)

Source: [mpdecimal.c:1529](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1529) · [mpdecimal.h.in:427](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-427) · [LMX adapter: number.lm2:7314](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7314) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:7314](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7314)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_17241ea38e45538a"></a>
## `mpd_qget_ssize`

quietly get a C integer type from an mpd_t

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `const: @mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `status` | `@uint32_t` | Bit-mask accumulator receiving arithmetic, conversion or allocation conditions via bitwise OR. † |

**LMX result type:** `mpd_ssize_t`.

```c
mpd_ssize_t mpd_qget_ssize ( const mpd_t * dec , uint32_t * status )
```

**Native result:** `mpd_ssize_t`.

**Call shape [`mpd_qget_ssize`](../number.lm2#L7338):**

```lm2
number\decimal\mpdecimal\qget_ssize(input_dec input_status)
```

<details>
<summary>Details from the library documentation</summary>

quietly get an mpd_ssize_t from a decimal

</details>

**C implementation:** [mpdecimal.c:1412](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1412)

Source: [mpdecimal.c:1410](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1410) · [mpdecimal.h.in:419](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-419) · [LMX adapter: number.lm2:7328](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7328) · [mpdecimal.h.in:420](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-420) · [LMX adapter: number.lm2:7328](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7328) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:7328](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7328)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_dc79ed094fd93a9a"></a>
## `mpd_qget_u32`

quietly get a uint32_t from a decimal

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `const: @mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `status` | `@uint32_t` | Bit-mask accumulator receiving arithmetic, conversion or allocation conditions via bitwise OR. † |

**LMX result type:** `uint32_t`.

```c
uint32_t mpd_qget_u32 ( const mpd_t * dec , uint32_t * status )
```

**Native result:** `uint32_t`.

**Call shape [`mpd_qget_u32`](../number.lm2#L7375):**

```lm2
number\decimal\mpdecimal\qget_u32(input_dec input_status)
```

**C implementation — source variants:** [mpdecimal.c:1538](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1538) · [mpdecimal.c:1598](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1598)

Source: [mpdecimal.c:1536](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1536) · [mpdecimal.h.in:425](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-425) · [LMX adapter: number.lm2:7365](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7365) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:7365](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7365)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_e1fc065c9085093b"></a>
## `mpd_qget_u64`

quietly get a uint64_t from a decimal

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `const: @mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `status` | `@uint32_t` | Bit-mask accumulator receiving arithmetic, conversion or allocation conditions via bitwise OR. † |

**LMX result type:** `uint64_t`.

```c
uint64_t mpd_qget_u64 ( const mpd_t * dec , uint32_t * status )
```

**Native result:** `uint64_t`.

**Call shape [`mpd_qget_u64`](../number.lm2#L7389):**

```lm2
number\decimal\mpdecimal\qget_u64(input_dec input_status)
```

**C implementation — source variants:** [mpdecimal.c:1524](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1524) · [mpdecimal.c:1577](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1577)

Source: [mpdecimal.c:1522](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1522) · [mpdecimal.h.in:428](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-428) · [LMX adapter: number.lm2:7379](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7379) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:7379](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7379)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_d90f35955c7ddbdf"></a>
## `mpd_qget_uint`

Sets Invalid_operation for: - specials - negative numbers (except negative zero) - non-integers - overflow

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `const: @mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `status` | `@uint32_t` | Bit-mask accumulator receiving arithmetic, conversion or allocation conditions via bitwise OR. † |

**LMX result type:** `mpd_uint_t`.

```c
mpd_uint_t mpd_qget_uint ( const mpd_t * dec , uint32_t * status )
```

**Native result:** `mpd_uint_t`.

**Call shape [`mpd_qget_uint`](../number.lm2#L7361):**

```lm2
number\decimal\mpdecimal\qget_uint(input_dec input_status)
```

**C implementation:** [mpdecimal.c:1398](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1398)

Source: [mpdecimal.c:1390](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1390) · [mpdecimal.h.in:421](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-421) · [LMX adapter: number.lm2:7342](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7342) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:7342](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7342)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_28e1cc46235459ac"></a>
## `mpd_qimport_u16`

Converts a multiprecision integer with base <= UINT16_MAX+1 to an mpd_t. The least significant word of the source is srcdata[0].

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `srcdata` | `const: @uint16_t` | Source array of unsigned digits in the supplied radix, least significant first. † |
| `srclen` | `size_t` | Number of source radix digits in srcdata. † |
| `srcsign` | `uint8_t` | Sign to attach to the imported magnitude. † |
| `srcbase` | `uint32_t` | Radix used for the external unsigned-digit representation. † |
| `ctx` | `const: @mpd_context_t` | Decimal arithmetic context: precision, exponent limits, rounding mode, traps and status flags. |
| `status` | `@uint32_t` | Bit-mask accumulator receiving arithmetic, conversion or allocation conditions via bitwise OR. † |

```c
void mpd_qimport_u16 ( mpd_t * result , const uint16_t * srcdata , size_t srclen , uint8_t srcsign , uint32_t srcbase , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `void`.

**Call shape [`mpd_qimport_u16`](../number.lm2#L7621):**

```lm2
number\decimal\mpdecimal\qimport_u16(input_result input_srcdata input_srclen input_srcsign input_srcbase input_ctx input_status)
```

**C implementation:** [mpdecimal.c:8684](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-8684)

Source: [mpdecimal.c:8679](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-8679) · [mpdecimal.h.in:534](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-534) · [LMX adapter: number.lm2:7600](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7600) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-203) · [LMX adapter: number.lm2:7600](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7600) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:7600](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7600)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_2d674b5c4eb091cc"></a>
## `mpd_qimport_u32`

Converts a multiprecision integer with base <= UINT32_MAX to an mpd_t. The least significant word of the source is srcdata[0].

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `srcdata` | `const: @uint32_t` | Source array of unsigned digits in the supplied radix, least significant first. † |
| `srclen` | `size_t` | Number of source radix digits in srcdata. † |
| `srcsign` | `uint8_t` | Sign to attach to the imported magnitude. † |
| `srcbase` | `uint32_t` | Radix used for the external unsigned-digit representation. † |
| `ctx` | `const: @mpd_context_t` | Decimal arithmetic context: precision, exponent limits, rounding mode, traps and status flags. |
| `status` | `@uint32_t` | Bit-mask accumulator receiving arithmetic, conversion or allocation conditions via bitwise OR. † |

```c
void mpd_qimport_u32 ( mpd_t * result , const uint32_t * srcdata , size_t srclen , uint8_t srcsign , uint32_t srcbase , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `void`.

**Call shape [`mpd_qimport_u32`](../number.lm2#L7668):**

```lm2
number\decimal\mpdecimal\qimport_u32(input_result input_srcdata input_srclen input_srcsign input_srcbase input_ctx input_status)
```

**C implementation:** [mpdecimal.c:8738](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-8738)

Source: [mpdecimal.c:8733](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-8733) · [mpdecimal.h.in:537](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-537) · [LMX adapter: number.lm2:7647](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7647) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-203) · [LMX adapter: number.lm2:7647](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7647) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:7647](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7647)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_e3ebf7c4fd9cc377"></a>
## `mpd_qinvert`

Logical Xor

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving the digitwise logical complement of a. The stored numeric value is replaced by the result. |
| `a` | `const: @mpd_t` | [in] Logical decimal operand: a nonnegative integer with exponent zero and coefficient digits restricted to 0 or 1. |
| `ctx` | `const: @mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qinvert ( mpd_t * result , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `void`.

**Call shape [`mpd_qinvert`](../number.lm2#L8794):**

```lm2
number\decimal\mpdecimal\qinvert(input_result input_a input_ctx input_status)
```

**C implementation:** [mpdecimal.c:2802](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2802)

Source: [mpdecimal.c:2800](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2800) · [mpdecimal.h.in:446](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-446) · [LMX adapter: number.lm2:8732](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8732) · [mpdecimal.c:2802](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2802) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:8732](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8732)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_9bd682fa5402afbe"></a>
## `mpd_qinvroot`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving the reciprocal square root of a. The stored numeric value is replaced by the result. |
| `a` | `const: @mpd_t` | [in] Decimal input used to compute the reciprocal square root of a. |
| `ctx` | `const: @mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qinvroot ( mpd_t * result , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `void`.

**Call shape [`mpd_qinvroot`](../number.lm2#L8805):**

```lm2
number\decimal\mpdecimal\qinvroot(input_result input_a input_ctx input_status)
```

**C implementation:** [mpdecimal.c:7996](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-7996)

Source: [mpdecimal.h.in:520](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-520) · [LMX adapter: number.lm2:8732](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8732) · [mpdecimal.c:7996](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-7996) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:8732](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8732)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_fabd6609c690af90"></a>
## `mpd_qln`

ln(a)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving the natural logarithm of a. The stored numeric value is replaced by the result. |
| `a` | `const: @mpd_t` | [in] Decimal input used to compute the natural logarithm of a. |
| `ctx` | `const: @mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qln ( mpd_t * result , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `void`.

**Call shape [`mpd_qln`](../number.lm2#L8817):**

```lm2
number\decimal\mpdecimal\qln(input_result input_a input_ctx input_status)
```

**C implementation:** [mpdecimal.c:5059](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-5059)

Source: [mpdecimal.c:5057](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-5057) · [mpdecimal.h.in:517](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-517) · [LMX adapter: number.lm2:8732](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8732) · [mpdecimal.c:5059](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-5059) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:8732](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8732)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_37a30720fef15926"></a>
## `mpd_qln10`

Set 'result' to log(10). Ulp error: abs(result - log(10)) < ulp(log(10)) Relative error: abs(result - log(10)) < 5 * 10**-prec * log(10)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `prec` | `mpd_ssize_t` | Requested arithmetic precision for the operation. † |
| `status` | `@uint32_t` | Bit-mask accumulator receiving arithmetic, conversion or allocation conditions via bitwise OR. † |

```c
void mpd_qln10 ( mpd_t * result , mpd_ssize_t prec , uint32_t * status )
```

**Native result:** `void`.

**Call shape [`mpd_qln10`](../number.lm2#L7960):**

```lm2
number\decimal\mpdecimal\qln10(input_result input_prec input_status)
```

<details>
<summary>Details from the library documentation</summary>

NOTE: The relative error is not derived from the ulp error, but
calculated separately using the fact that 23/10 < log(10) < 24/10.

</details>

**C implementation:** [mpdecimal.c:4753](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-4753)

Source: [mpdecimal.c:4744](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-4744) · [mpdecimal.h.in:516](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-516) · [LMX adapter: number.lm2:7948](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7948) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:7948](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7948)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_8a17312f63bd317b"></a>
## `mpd_qlog10`

log10(a)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving the base-10 logarithm of a. The stored numeric value is replaced by the result. |
| `a` | `const: @mpd_t` | [in] Decimal input used to compute the base-10 logarithm of a. |
| `ctx` | `const: @mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qlog10 ( mpd_t * result , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `void`.

**Call shape [`mpd_qlog10`](../number.lm2#L8829):**

```lm2
number\decimal\mpdecimal\qlog10(input_result input_a input_ctx input_status)
```

**C implementation:** [mpdecimal.c:5251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-5251)

Source: [mpdecimal.c:5249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-5249) · [mpdecimal.h.in:518](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-518) · [LMX adapter: number.lm2:8732](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8732) · [mpdecimal.c:5251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-5251) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:8732](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8732)

**Further reading:** [DevDocs: log10 (related C operation)](https://devdocs.io/c/numeric/math/log10) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_a5f5f85a75b8edd7"></a>
## `mpd_qlogb`

Exponent of the magnitude of the most significant digit of the operand.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving the adjusted decimal exponent of a as a decimal value. The stored numeric value is replaced by the result. |
| `a` | `const: @mpd_t` | [in] Decimal input used to compute the adjusted decimal exponent of a as a decimal value. |
| `ctx` | `const: @mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qlogb ( mpd_t * result , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `void`.

**Call shape [`mpd_qlogb`](../number.lm2#L8841):**

```lm2
number\decimal\mpdecimal\qlogb(input_result input_a input_ctx input_status)
```

**C implementation:** [mpdecimal.c:2850](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2850)

Source: [mpdecimal.c:2848](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2848) · [mpdecimal.h.in:447](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-447) · [LMX adapter: number.lm2:8732](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8732) · [mpdecimal.c:2850](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2850) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:8732](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8732)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_9e3d6c3a1bd9eabb"></a>
## `mpd_qmax`

Maximum of the two operands. Attention: If one operand is a quiet NaN and the other is numeric, the numeric operand is returned. This may not be what one expects.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving the greater of a and b. The stored numeric value is replaced by the result. |
| `a` | `const: @mpd_t` | [in] First candidate decimal value. |
| `b` | `const: @mpd_t` | [in] Second candidate decimal value. |
| `ctx` | `const: @mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qmax ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `void`.

**Call shape [`mpd_qmax`](../number.lm2#L9152):**

```lm2
number\decimal\mpdecimal\qmax(input_result input_a input_b input_ctx input_status)
```

**C implementation:** [mpdecimal.c:5416](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-5416)

Source: [mpdecimal.c:5410](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-5410) · [mpdecimal.h.in:475](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-475) · [LMX adapter: number.lm2:9106](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9106) · [mpdecimal.c:5416](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-5416) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:9106](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9106)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_0cb14819fcddb332"></a>
## `mpd_qmax_mag`

Maximum magnitude: Same as mpd_max(), but compares the operands with their sign ignored.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving the selected value with greater magnitude. The stored numeric value is replaced by the result. |
| `a` | `const: @mpd_t` | [in] First candidate compared by magnitude. |
| `b` | `const: @mpd_t` | [in] Second candidate compared by magnitude. |
| `ctx` | `const: @mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qmax_mag ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `void`.

**Call shape [`mpd_qmax_mag`](../number.lm2#L9165):**

```lm2
number\decimal\mpdecimal\qmax_mag(input_result input_a input_b input_ctx input_status)
```

**C implementation:** [mpdecimal.c:5452](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-5452)

Source: [mpdecimal.c:5447](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-5447) · [mpdecimal.h.in:476](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-476) · [LMX adapter: number.lm2:9106](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9106) · [mpdecimal.c:5452](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-5452) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:9106](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9106)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_93920f6cab7b1740"></a>
## `mpd_qmaxcoeff`

Set the coefficient to all nines.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `ctx` | `const: @mpd_context_t` | Decimal arithmetic context: precision, exponent limits, rounding mode, traps and status flags. |
| `status` | `@uint32_t` | Bit-mask accumulator receiving arithmetic, conversion or allocation conditions via bitwise OR. † |

```c
void mpd_qmaxcoeff ( mpd_t * result , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `void`.

**Call shape [`mpd_qmaxcoeff`](../number.lm2#L8047):**

```lm2
number\decimal\mpdecimal\qmaxcoeff(input_result input_ctx input_status)
```

**C implementation:** [mpdecimal.c:786](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-786)

Source: [mpdecimal.c:784](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-784) · [mpdecimal.h.in:399](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-399) · [LMX adapter: number.lm2:8024](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8024) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-203) · [LMX adapter: number.lm2:8024](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8024) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:8024](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8024)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_8a9ca3aa9ce56c3e"></a>
## `mpd_qmin`

Minimum of the two operands. Attention: If one operand is a quiet NaN and the other is numeric, the numeric operand is returned. This may not be what one expects.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving the lesser of a and b. The stored numeric value is replaced by the result. |
| `a` | `const: @mpd_t` | [in] First candidate decimal value. |
| `b` | `const: @mpd_t` | [in] Second candidate decimal value. |
| `ctx` | `const: @mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qmin ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `void`.

**Call shape [`mpd_qmin`](../number.lm2#L9179):**

```lm2
number\decimal\mpdecimal\qmin(input_result input_a input_b input_ctx input_status)
```

**C implementation:** [mpdecimal.c:5489](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-5489)

Source: [mpdecimal.c:5483](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-5483) · [mpdecimal.h.in:477](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-477) · [LMX adapter: number.lm2:9106](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9106) · [mpdecimal.c:5489](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-5489) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:9106](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9106)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_d2a60ea2ddc2db9a"></a>
## `mpd_qmin_mag`

Minimum magnitude: Same as mpd_min(), but compares the operands with their sign ignored.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving the selected value with lesser magnitude. The stored numeric value is replaced by the result. |
| `a` | `const: @mpd_t` | [in] First candidate compared by magnitude. |
| `b` | `const: @mpd_t` | [in] Second candidate compared by magnitude. |
| `ctx` | `const: @mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qmin_mag ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `void`.

**Call shape [`mpd_qmin_mag`](../number.lm2#L9192):**

```lm2
number\decimal\mpdecimal\qmin_mag(input_result input_a input_b input_ctx input_status)
```

**C implementation:** [mpdecimal.c:5525](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-5525)

Source: [mpdecimal.c:5520](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-5520) · [mpdecimal.h.in:478](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-478) · [LMX adapter: number.lm2:9106](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9106) · [mpdecimal.c:5525](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-5525) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:9106](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9106)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_ef03962884862062"></a>
## `mpd_qminus`

Like the minus operator.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving the negation of a. The stored numeric value is replaced by the result. |
| `a` | `const: @mpd_t` | [in] Decimal input used to compute the negation of a. |
| `ctx` | `const: @mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qminus ( mpd_t * result , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `void`.

**Call shape [`mpd_qminus`](../number.lm2#L8853):**

```lm2
number\decimal\mpdecimal\qminus(input_result input_a input_ctx input_status)
```

**C implementation:** [mpdecimal.c:6244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-6244)

Source: [mpdecimal.c:6242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-6242) · [mpdecimal.h.in:479](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-479) · [LMX adapter: number.lm2:8732](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8732) · [mpdecimal.c:6244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-6244) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:8732](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8732)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_d863b5fe7cab85b2"></a>
## `mpd_qmul`

Multiply a and b.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination whose value is replaced with a * b, rounded according to ctx. Supply decimal storage such as an object returned by mpd_qnew or mpd_new; its previous numeric value is not an operand. |
| `a` | `const: @mpd_t` | [in] First decimal factor. |
| `b` | `const: @mpd_t` | [in] Second decimal factor. |
| `ctx` | `const: @mpd_context_t` | [in] Arithmetic settings used for this result: decimal precision, exponent limits, rounding and clamp mode. This quiet operation reports new conditions through status. |
| `status` | `@uint32_t` | [in,out] Accumulator for decimal arithmetic condition flags raised by this operation, such as rounding, inexactness or division by zero. New bits are ORed into the existing value; start with 0 to collect only this call's conditions. |

```c
void mpd_qmul ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `void`.

**Call shape [`mpd_qmul`](../number.lm2#L9207):**

```lm2
number\decimal\mpdecimal\qmul(input_result input_a input_b input_ctx input_status)
```

**C implementation:** [mpdecimal.c:6135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-6135)

Source: [mpdecimal.c:6133](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-6133) · [mpdecimal.h.in:498](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-498) · [LMX adapter: number.lm2:9106](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9106) · [mpdecimal.c:6134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-6134) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-203) · [LMX adapter: number.lm2:9106](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9106) · [mpalloc.c:180](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpalloc.c&lang=en#line-180) · [mpdecimal.h.in:216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-216) · [LMX adapter: number.lm2:9106](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9106)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_19d79e50d213d26b"></a>
## `mpd_qmul_i32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a * b. The stored numeric value is replaced by the result. |
| `a` | `const: @mpd_t` | [in] First factor. |
| `b` | `int32_t` | [in] Second factor. This entry point receives b as a native integer and converts it to decimal for the arithmetic. |
| `ctx` | `const: @mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qmul_i32 ( mpd_t * result , const mpd_t * a , int32_t b , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `void`.

**Call shape [`mpd_qmul_i32`](../number.lm2#L8133):**

```lm2
number\decimal\mpdecimal\qmul_i32(input_result input_a input_b input_ctx input_status)
```

**C implementation:** [mpdecimal.c:6185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-6185)

Source: [mpdecimal.h.in:500](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-500) · [LMX adapter: number.lm2:8089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8089) · [mpdecimal.c:6185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-6185) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:8089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8089)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_ac9baed4b96110e0"></a>
## `mpd_qmul_i64`

Multiply decimal and int64_t.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a * b. The stored numeric value is replaced by the result. |
| `a` | `const: @mpd_t` | [in] First factor. |
| `b` | `int64_t` | [in] Second factor. This entry point receives b as a native integer and converts it to decimal for the arithmetic. |
| `ctx` | `const: @mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qmul_i64 ( mpd_t * result , const mpd_t * a , int64_t b , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `void`.

**Call shape [`mpd_qmul_i64`](../number.lm2#L8248):**

```lm2
number\decimal\mpdecimal\qmul_i64(input_result input_a input_b input_ctx input_status)
```

**C implementation — source variants:** [mpdecimal.c:6200](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-6200) · [mpdecimal.c:6215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-6215)

Source: [mpdecimal.c:6213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-6213) · [mpdecimal.h.in:526](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-526) · [LMX adapter: number.lm2:8203](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8203) · [mpdecimal.c:6200](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-6200) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:8203](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8203)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_5e29d02cfcb3c6b0"></a>
## `mpd_qmul_ssize`

Multiply decimal and mpd_ssize_t.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a * b. The stored numeric value is replaced by the result. |
| `a` | `const: @mpd_t` | [in] First factor. |
| `b` | `mpd_ssize_t` | [in] Second factor. This entry point receives b as a native integer and converts it to decimal for the arithmetic. |
| `ctx` | `const: @mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qmul_ssize ( mpd_t * result , const mpd_t * a , mpd_ssize_t b , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `void`.

**Call shape [`mpd_qmul_ssize`](../number.lm2#L8363):**

```lm2
number\decimal\mpdecimal\qmul_ssize(input_result input_a input_b input_ctx input_status)
```

**C implementation:** [mpdecimal.c:6158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-6158)

Source: [mpdecimal.c:6156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-6156) · [mpdecimal.h.in:499](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-499) · [LMX adapter: number.lm2:8318](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8318) · [mpdecimal.c:6158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-6158) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:8318](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8318)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_6f919e037927ea8c"></a>
## `mpd_qmul_u32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a * b. The stored numeric value is replaced by the result. |
| `a` | `const: @mpd_t` | [in] First factor. |
| `b` | `uint32_t` | [in] Second factor. This entry point receives b as a native integer and converts it to decimal for the arithmetic. |
| `ctx` | `const: @mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qmul_u32 ( mpd_t * result , const mpd_t * a , uint32_t b , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `void`.

**Call shape [`mpd_qmul_u32`](../number.lm2#L10039):**

```lm2
number\decimal\mpdecimal\qmul_u32(input_result input_a input_b input_ctx input_status)
```

**C implementation:** [mpdecimal.c:6192](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-6192)

Source: [mpdecimal.h.in:502](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-502) · [LMX adapter: number.lm2:9995](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9995) · [mpdecimal.c:6192](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-6192) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:9995](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9995)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_49006c534c2dcd4a"></a>
## `mpd_qmul_u64`

Multiply decimal and uint64_t.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a * b. The stored numeric value is replaced by the result. |
| `a` | `const: @mpd_t` | [in] First factor. |
| `b` | `uint64_t` | [in] Second factor. This entry point receives b as a native integer and converts it to decimal for the arithmetic. |
| `ctx` | `const: @mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qmul_u64 ( mpd_t * result , const mpd_t * a , uint64_t b , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `void`.

**Call shape [`mpd_qmul_u64`](../number.lm2#L10154):**

```lm2
number\decimal\mpdecimal\qmul_u64(input_result input_a input_b input_ctx input_status)
```

**C implementation — source variants:** [mpdecimal.c:6207](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-6207) · [mpdecimal.c:6229](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-6229)

Source: [mpdecimal.c:6227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-6227) · [mpdecimal.h.in:527](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-527) · [LMX adapter: number.lm2:10109](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10109) · [mpdecimal.c:6207](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-6207) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:10109](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10109)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_75a1678993e9aeb6"></a>
## `mpd_qmul_uint`

Multiply decimal and mpd_uint_t.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a * b. The stored numeric value is replaced by the result. |
| `a` | `const: @mpd_t` | [in] First factor. |
| `b` | `mpd_uint_t` | [in] Second factor. This entry point receives b as a native integer and converts it to decimal for the arithmetic. |
| `ctx` | `const: @mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qmul_uint ( mpd_t * result , const mpd_t * a , mpd_uint_t b , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `void`.

**Call shape [`mpd_qmul_uint`](../number.lm2#L8642):**

```lm2
number\decimal\mpdecimal\qmul_uint(input_result input_a input_b input_ctx input_status)
```

**C implementation:** [mpdecimal.c:6172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-6172)

Source: [mpdecimal.c:6170](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-6170) · [mpdecimal.h.in:501](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-501) · [LMX adapter: number.lm2:8597](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8597) · [mpdecimal.c:6172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-6172) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:8597](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8597)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_19c3ecc32242fd28"></a>
## `mpd_qncopy`

Return a newly allocated copy of the operand. In case of an error, status is set to MPD_Malloc_error and the return value is NULL.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |

**LMX result type:** `@mpd_t`.

```c
mpd_t * mpd_qncopy ( const mpd_t * a )
```

**Native result:** `mpd_t *`.

**Call shape [`mpd_qncopy`](../number.lm2#L10923):**

```lm2
number\decimal\mpdecimal\qncopy(input_a)
```

**C implementation:** [mpdecimal.c:2059](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2059)

Source: [mpdecimal.c:2054](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2054) · [mpdecimal.h.in:440](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-440) · [LMX adapter: number.lm2:10915](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10915) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:10915](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10915)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_b31e30c78061e850"></a>
## `mpd_qnew`

Allocate a new decimal with a coefficient of length MPD_MINALLOC. In case of an error the return value is NULL.

### Arguments

No arguments.

**LMX result type:** `@mpd_t`.

```c
mpd_t * mpd_qnew ( void )
```

**Native result:** `mpd_t *`.

**Call shape [`mpd_qnew`](../number.lm2#L10825):**

```lm2
number\decimal\mpdecimal\qnew()
```

**C implementation:** [mpalloc.c:181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpalloc.c&lang=en#line-181)

Source: [mpalloc.c:178](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpalloc.c&lang=en#line-178) · [mpdecimal.h.in:785](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-785) · [LMX adapter: number.lm2:10819](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10819)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_745e861197f94930"></a>
## `mpd_qnew_size`

Allocate a new decimal with a coefficient of length 'nwords'. In case of an error the return value is NULL.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `nwords` | `mpd_ssize_t` | Requested coefficient-storage capacity in mpd_uint_t words. † |

**LMX result type:** `@mpd_t`.

```c
mpd_t * mpd_qnew_size ( mpd_ssize_t nwords )
```

**Native result:** `mpd_t *`.

**Call shape [`mpd_qnew_size`](../number.lm2#L10725):**

```lm2
number\decimal\mpdecimal\qnew_size(input_nwords)
```

<a id="worked-capi_745e861197f94930"></a>
**LMX example · `mpd_qnew_size`**

Save the address returned by `qnew_size` and check it before accessing the data.

```lm2
@number\decimal\mpdecimal\mpd_t: address := number\decimal\mpdecimal\qnew_size(nwords)
int: hasAddress := address != 0
```

Zero means there is no address. For a nonzero result the library determines how long it is valid.

**C implementation:** [mpalloc.c:152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpalloc.c&lang=en#line-152)

Source: [mpalloc.c:149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpalloc.c&lang=en#line-149) · [mpdecimal.h.in:787](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-787) · [LMX adapter: number.lm2:10719](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10719)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_5b9fecbb7b8cfaf0"></a>
## `mpd_qnext_minus`

The largest representable number that is smaller than the operand.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving the largest representable decimal smaller than a. The stored numeric value is replaced by the result. |
| `a` | `const: @mpd_t` | [in] Decimal input used to compute the largest representable decimal smaller than a. |
| `ctx` | `const: @mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qnext_minus ( mpd_t * result , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `void`.

**Call shape [`mpd_qnext_minus`](../number.lm2#L8865):**

```lm2
number\decimal\mpdecimal\qnext_minus(input_result input_a input_ctx input_status)
```

**C implementation:** [mpdecimal.c:6286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-6286)

Source: [mpdecimal.c:6284](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-6284) · [mpdecimal.h.in:481](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-481) · [LMX adapter: number.lm2:8732](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8732) · [mpdecimal.c:6286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-6286) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:8732](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8732)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_96d85cd8365ae635"></a>
## `mpd_qnext_plus`

The smallest representable number that is larger than the operand.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving the smallest representable decimal larger than a. The stored numeric value is replaced by the result. |
| `a` | `const: @mpd_t` | [in] Decimal input used to compute the smallest representable decimal larger than a. |
| `ctx` | `const: @mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qnext_plus ( mpd_t * result , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `void`.

**Call shape [`mpd_qnext_plus`](../number.lm2#L8877):**

```lm2
number\decimal\mpdecimal\qnext_plus(input_result input_a input_ctx input_status)
```

**C implementation:** [mpdecimal.c:6333](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-6333)

Source: [mpdecimal.c:6331](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-6331) · [mpdecimal.h.in:482](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-482) · [LMX adapter: number.lm2:8732](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8732) · [mpdecimal.c:6333](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-6333) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:8732](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8732)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_e26da8851357f325"></a>
## `mpd_qnext_toward`

The number closest to the first operand that is in the direction towards the second operand.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving the next representable decimal from a in the direction of b. The stored numeric value is replaced by the result. |
| `a` | `const: @mpd_t` | [in] Starting decimal value. |
| `b` | `const: @mpd_t` | [in] Target value that determines the direction of the representable-number step. |
| `ctx` | `const: @mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qnext_toward ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `void`.

**Call shape [`mpd_qnext_toward`](../number.lm2#L9220):**

```lm2
number\decimal\mpdecimal\qnext_toward(input_result input_a input_b input_ctx input_status)
```

**C implementation:** [mpdecimal.c:6383](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-6383)

Source: [mpdecimal.c:6378](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-6378) · [mpdecimal.h.in:483](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-483) · [LMX adapter: number.lm2:9106](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9106) · [mpdecimal.c:6383](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-6383) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:9106](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9106)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_488391b1388b7c4c"></a>
## `mpd_qor`

Logical Or

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving the digitwise logical OR of a and b. The stored numeric value is replaced by the result. |
| `a` | `const: @mpd_t` | [in] First logical decimal operand: nonnegative, exponent zero, and coefficient digits 0 or 1. |
| `b` | `const: @mpd_t` | [in] Second logical decimal operand: nonnegative, exponent zero, and coefficient digits 0 or 1. |
| `ctx` | `const: @mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qor ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `void`.

**Call shape [`mpd_qor`](../number.lm2#L9235):**

```lm2
number\decimal\mpdecimal\qor(input_result input_a input_b input_ctx input_status)
```

**C implementation:** [mpdecimal.c:2870](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2870)

Source: [mpdecimal.c:2868](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2868) · [mpdecimal.h.in:448](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-448) · [LMX adapter: number.lm2:9106](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9106) · [mpdecimal.c:2870](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2870) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:9106](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9106)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_6466e823e524dba1"></a>
## `mpd_qplus`

Like the plus operator.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a under the context rounding rules. The stored numeric value is replaced by the result. |
| `a` | `const: @mpd_t` | [in] Decimal input used to compute a under the context rounding rules. |
| `ctx` | `const: @mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qplus ( mpd_t * result , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `void`.

**Call shape [`mpd_qplus`](../number.lm2#L8889):**

```lm2
number\decimal\mpdecimal\qplus(input_result input_a input_ctx input_status)
```

**C implementation:** [mpdecimal.c:6265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-6265)

Source: [mpdecimal.c:6263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-6263) · [mpdecimal.h.in:480](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-480) · [LMX adapter: number.lm2:8732](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8732) · [mpdecimal.c:6265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-6265) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:8732](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8732)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_79193ceb05a901f3"></a>
## `mpd_qpow`

The power function: base**exp

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving base raised to exp. The stored numeric value is replaced by the result. |
| `base` | `const: @mpd_t` | [in] Decimal base of the power. |
| `exp` | `const: @mpd_t` | [in] Decimal exponent of the power. |
| `ctx` | `const: @mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qpow ( mpd_t * result , const mpd_t * base , const mpd_t * exp , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `void`.

**Call shape [`mpd_qpow`](../number.lm2#L9341):**

```lm2
number\decimal\mpdecimal\qpow(input_result input_base input_exp input_ctx input_status)
```

**C implementation:** [mpdecimal.c:6851](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-6851)

Source: [mpdecimal.c:6849](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-6849) · [mpdecimal.h.in:513](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-513) · [LMX adapter: number.lm2:9326](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9326) · [mpdecimal.c:6851](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-6851) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:9326](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9326)

**Further reading:** [DevDocs: pow (related C operation)](https://devdocs.io/c/numeric/math/pow) · [Wikipedia: Exponentiation](https://en.wikipedia.org/wiki/Exponentiation) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_af078543fe38acf7"></a>
## `mpd_qpowmod`

The powmod function: (base**exp) % mod

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving base raised to exp modulo mod. The stored numeric value is replaced by the result. |
| `base` | `const: @mpd_t` | [in] Decimal base of the power. |
| `exp` | `const: @mpd_t` | [in] Decimal exponent of the power. |
| `mod` | `const: @mpd_t` | [in] Modulus used to reduce the power result; the modular-power operands must be integral values. |
| `ctx` | `const: @mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qpowmod ( mpd_t * result , const mpd_t * base , const mpd_t * exp , const mpd_t * mod , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `void`.

**Call shape [`mpd_qpowmod`](../number.lm2#L9383):**

```lm2
number\decimal\mpdecimal\qpowmod(input_result input_base input_exp input_mod input_ctx input_status)
```

**C implementation:** [mpdecimal.c:6972](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-6972)

Source: [mpdecimal.c:6970](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-6970) · [mpdecimal.h.in:514](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-514) · [LMX adapter: number.lm2:9366](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9366) · [mpdecimal.c:6972](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-6972) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:9366](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9366)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Exponentiation](https://en.wikipedia.org/wiki/Exponentiation) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_67cacf9280bf8050"></a>
## `mpd_qquantize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a rounded to the exponent specified by b. The stored numeric value is replaced by the result. |
| `a` | `const: @mpd_t` | [in] Decimal value to round to the requested quantum. |
| `b` | `const: @mpd_t` | [in] Decimal value whose exponent specifies the result quantum; its coefficient does not supply the result value. |
| `ctx` | `const: @mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qquantize ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `void`.

**Call shape [`mpd_qquantize`](../number.lm2#L9248):**

```lm2
number\decimal\mpdecimal\qquantize(input_result input_a input_b input_ctx input_status)
```

**C implementation:** [mpdecimal.c:7104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-7104)

Source: [mpdecimal.h.in:484](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-484) · [LMX adapter: number.lm2:9106](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9106) · [mpdecimal.c:7104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-7104) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:9106](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9106)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Rounding](https://en.wikipedia.org/wiki/Rounding) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

<a id="scenario-more_science_round_money_to_cents"></a>
**Rounding a monetary amount to cents**

Round decimal 1.005 to two places. HALF_EVEN rounds an exact midpoint to the nearest value whose final digit is even.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/extensions/base_mpdecimal.lm2"

RoundMoneyToCents:
    return: int
    run:
        number\decimal\mpdecimal\mpd_context_t: context
        uint32_t: status := 0
        number\decimal\defaultcontext(@context)
        context\prec := 28
        context\round := MpDecimalNative\roundHalfEven()
        context\traps := 0
        @number\decimal\mpdecimal\mpd_t:
            amount := number\decimal\qnew()
            quantum := number\decimal\qnew()
            rounded := number\decimal\qnew()
        Standard\assert(amount != 0 && quantum != 0 && rounded != 0)
        number\decimal\qset_string(amount "1.005" @context @status)
        number\decimal\qset_string(quantum "0.01" @context @status)
        Standard\assert(status = 0)
        number\decimal\qquantize(rounded amount quantum @context @status)
        Standard\assert(status = (MpDecimalNative\roundedFlag() | MpDecimalNative\inexactFlag()))
        @char: text := number\decimal\to_sci(rounded 1)
        Standard\assert(text != 0)
        Standard\assert(Standard\strcmp(text "1.00") = 0)
        MpDecimalNative\freeText(text)
        number\decimal\del(rounded)
        number\decimal\del(quantum)
        number\decimal\del(amount)
        Standard\puts("HALF_EVEN: 1.005 -> 1.00; Rounded + Inexact")
        return: 0
```

The result is 1.00. Rounded and Inexact flags show that rounding occurred and changed the value; free the string and decimal objects.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_round_money_to_cents.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_round_money_to_cents.lm3&lang=en&ref=main#line-1)


<a id="method-capi_e485cf6bd2ae63ed"></a>
## `mpd_qreduce`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a with unnecessary trailing coefficient zeros removed. The stored numeric value is replaced by the result. |
| `a` | `const: @mpd_t` | [in] Decimal input used to compute a with unnecessary trailing coefficient zeros removed. |
| `ctx` | `const: @mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qreduce ( mpd_t * result , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `void`.

**Call shape [`mpd_qreduce`](../number.lm2#L8900):**

```lm2
number\decimal\mpdecimal\qreduce(input_result input_a input_ctx input_status)
```

**C implementation:** [mpdecimal.c:7178](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-7178)

Source: [mpdecimal.h.in:487](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-487) · [LMX adapter: number.lm2:8732](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8732) · [mpdecimal.c:7178](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-7178) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:8732](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8732)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_1673691791886939"></a>
## `mpd_qrem`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@mpd_t` | [out] Initialized decimal destination receiving the remainder of a divided by b. The stored numeric value is replaced by the result. |
| `a` | `const: @mpd_t` | [in] Dividend whose remainder is computed. |
| `b` | `const: @mpd_t` | [in] Divisor used to compute the remainder. |
| `ctx` | `const: @mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qrem ( mpd_t * r , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `void`.

**Call shape [`mpd_qrem`](../number.lm2#L9052):**

```lm2
number\decimal\mpdecimal\qrem(input_r input_a input_b input_ctx input_status)
```

**C implementation:** [mpdecimal.c:7215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-7215)

Source: [mpdecimal.h.in:510](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-510) · [LMX adapter: number.lm2:9038](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9038) · [mpdecimal.c:7215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-7215) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:9038](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9038)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_df72f2e9d547c6ed"></a>
## `mpd_qrem_near`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@mpd_t` | [out] Initialized decimal destination receiving the remainder using the nearest integer quotient, with ties to an even quotient. The stored numeric value is replaced by the result. |
| `a` | `const: @mpd_t` | [in] Dividend. |
| `b` | `const: @mpd_t` | [in] Divisor. |
| `ctx` | `const: @mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qrem_near ( mpd_t * r , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `void`.

**Call shape [`mpd_qrem_near`](../number.lm2#L9064):**

```lm2
number\decimal\mpdecimal\qrem_near(input_r input_a input_b input_ctx input_status)
```

**C implementation:** [mpdecimal.c:7252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-7252)

Source: [mpdecimal.h.in:511](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-511) · [LMX adapter: number.lm2:9038](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9038) · [mpdecimal.c:7252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-7252) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:9038](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9038)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_c04bca4415f09a4d"></a>
## `mpd_qrescale`

Rescale a number so that it has exponent 'exp'. Does not regard context precision, emax, emin, but uses the rounding mode. Special numbers are quietly copied. Restrictions:

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a rescaled to decimal exponent exp. The stored numeric value is replaced by the result. |
| `a` | `const: @mpd_t` | [in] Decimal value whose quantum is changed. |
| `exp` | `mpd_ssize_t` | [in] Requested decimal exponent of the result, determining the position of its least significant coefficient digit. |
| `ctx` | `const: @mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qrescale ( mpd_t * result , const mpd_t * a , mpd_ssize_t exp , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `void`.

**Call shape [`mpd_qrescale`](../number.lm2#L8399):**

```lm2
number\decimal\mpdecimal\qrescale(input_result input_a input_exp input_ctx input_status)
```

<details>
<summary>Details from the library documentation</summary>

MPD_MIN_ETINY <= exp <= MPD_MAX_EMAX+1
result->digits <= MPD_MAX_PREC+1

</details>

**C implementation:** [mpdecimal.c:7403](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-7403)

Source: [mpdecimal.c:7394](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-7394) · [mpdecimal.h.in:485](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-485) · [LMX adapter: number.lm2:8381](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8381) · [mpdecimal.c:7403](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-7403) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:8381](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8381)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Rounding](https://en.wikipedia.org/wiki/Rounding) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_c39d576f5003d26d"></a>
## `mpd_qrescale_fmt`

Same as mpd_qrescale, but with relaxed restrictions. The result of this function should only be used for formatting a number and never as input for other operations.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a rescaled to decimal exponent exp. The stored numeric value is replaced by the result. |
| `a` | `const: @mpd_t` | [in] Decimal value whose quantum is changed. |
| `exp` | `mpd_ssize_t` | [in] Requested decimal exponent of the result, determining the position of its least significant coefficient digit. |
| `ctx` | `const: @mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qrescale_fmt ( mpd_t * result , const mpd_t * a , mpd_ssize_t exp , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `void`.

**Call shape [`mpd_qrescale_fmt`](../number.lm2#L8414):**

```lm2
number\decimal\mpdecimal\qrescale_fmt(input_result input_a input_exp input_ctx input_status)
```

<details>
<summary>Details from the library documentation</summary>

MPD_MIN_ETINY-MPD_MAX_PREC <= exp <= MPD_MAX_EMAX+1
result->digits <= MPD_MAX_PREC+1

</details>

**C implementation:** [mpdecimal.c:7423](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-7423)

Source: [mpdecimal.c:7414](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-7414) · [mpdecimal.h.in:486](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-486) · [LMX adapter: number.lm2:8381](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8381) · [mpdecimal.c:7423](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-7423) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:8381](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8381)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Rounding](https://en.wikipedia.org/wiki/Rounding) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_920e4c6e112d2fa5"></a>
## `mpd_qresize`

Resize the coefficient. Existing data up to 'nwords' is left untouched. Return 1 on success, 0 otherwise.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `nwords` | `mpd_ssize_t` | Requested coefficient-storage capacity in mpd_uint_t words. † |
| `status` | `@uint32_t` | Bit-mask accumulator receiving arithmetic, conversion or allocation conditions via bitwise OR. † |

**LMX result type:** `int`.

```c
int mpd_qresize ( mpd_t * result , mpd_ssize_t nwords , uint32_t * status )
```

**Native result:** `int`.

**Call shape [`mpd_qresize`](../number.lm2#L7934):**

```lm2
number\decimal\mpdecimal\qresize(input_result input_nwords input_status)
```

<details>
<summary>Details from the library documentation</summary>

Input invariant: MPD_MINALLOC <= result->alloc.

Case nwords == result->alloc:
'result' is unchanged. Return 1.

Case nwords > result->alloc:
Case realloc success:
The value of 'result' does not change. Return 1.
Case realloc failure:
'result' is NaN, status is updated with MPD_Malloc_error. Return 0.

Case nwords < result->alloc:
Case is_static_data or realloc failure [1]:
'result' is unchanged. Return 1.
Case realloc success:
The value of result is undefined (expected). Return 1.

[1] In that case the old (now oversized) area is still valid.

</details>

**C implementation:** [mpdecimal.c:498](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-498)

Source: [mpdecimal.c:473](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-473) · [mpdecimal.h.in:791](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-791) · [LMX adapter: number.lm2:7922](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7922) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:7922](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7922)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_3a751992f1d4af59"></a>
## `mpd_qresize_zero`

Same as mpd_qresize, but the complete coefficient (including the old memory area!) is initialized to zero.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `nwords` | `mpd_ssize_t` | Requested coefficient-storage capacity in mpd_uint_t words. † |
| `status` | `@uint32_t` | Bit-mask accumulator receiving arithmetic, conversion or allocation conditions via bitwise OR. † |

**LMX result type:** `int`.

```c
int mpd_qresize_zero ( mpd_t * result , mpd_ssize_t nwords , uint32_t * status )
```

**Native result:** `int`.

**Call shape [`mpd_qresize_zero`](../number.lm2#L7944):**

```lm2
number\decimal\mpdecimal\qresize_zero(input_result input_nwords input_status)
```

**C implementation:** [mpdecimal.c:543](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-543)

Source: [mpdecimal.c:540](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-540) · [mpdecimal.h.in:792](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-792) · [LMX adapter: number.lm2:7922](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7922) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:7922](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7922)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_c9a9330bfe182707"></a>
## `mpd_qrotate`

Rotate the coefficient of 'a' by 'b' digits. 'b' must be an integer with exponent 0.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving the coefficient of a rotated by b decimal digits within the context precision. The stored numeric value is replaced by the result. |
| `a` | `const: @mpd_t` | [in] Decimal value whose coefficient digits are rotated. |
| `b` | `const: @mpd_t` | [in] Signed digit count, represented as an integer with exponent zero; positive rotates left and negative rotates right. |
| `ctx` | `const: @mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qrotate ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `void`.

**Call shape [`mpd_qrotate`](../number.lm2#L9262):**

```lm2
number\decimal\mpdecimal\qrotate(input_result input_a input_b input_ctx input_status)
```

**C implementation:** [mpdecimal.c:2966](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2966)

Source: [mpdecimal.c:2961](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2961) · [mpdecimal.h.in:453](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-453) · [LMX adapter: number.lm2:9106](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9106) · [mpdecimal.c:2966](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2966) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:9106](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9106)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_6ac06cb7ec3cc9c9"></a>
## `mpd_qround_to_int`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a rounded to an integral value with the context rounding mode. The stored numeric value is replaced by the result. |
| `a` | `const: @mpd_t` | [in] Decimal input used to compute a rounded to an integral value with the context rounding mode. |
| `ctx` | `const: @mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qround_to_int ( mpd_t * result , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `void`.

**Call shape [`mpd_qround_to_int`](../number.lm2#L8912):**

```lm2
number\decimal\mpdecimal\qround_to_int(input_result input_a input_ctx input_status)
```

**C implementation:** [mpdecimal.c:7483](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-7483)

Source: [mpdecimal.h.in:469](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-469) · [LMX adapter: number.lm2:8732](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8732) · [mpdecimal.c:7483](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-7483) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:8732](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8732)

**Further reading:** [DevDocs: Numeric conversions (related C reference)](https://devdocs.io/c/language/conversion) · [Wikipedia: Rounding](https://en.wikipedia.org/wiki/Rounding) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_8956a9c8b7048a50"></a>
## `mpd_qround_to_intx`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a rounded to an integral value, reporting inexact/rounded conditions. The stored numeric value is replaced by the result. |
| `a` | `const: @mpd_t` | [in] Decimal input used to compute a rounded to an integral value, reporting inexact/rounded conditions. |
| `ctx` | `const: @mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qround_to_intx ( mpd_t * result , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `void`.

**Call shape [`mpd_qround_to_intx`](../number.lm2#L8924):**

```lm2
number\decimal\mpdecimal\qround_to_intx(input_result input_a input_ctx input_status)
```

**C implementation:** [mpdecimal.c:7476](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-7476)

Source: [mpdecimal.h.in:468](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-468) · [LMX adapter: number.lm2:8732](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8732) · [mpdecimal.c:7476](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-7476) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:8732](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8732)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Rounding](https://en.wikipedia.org/wiki/Rounding) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_2db6aa67476e26f4"></a>
## `mpd_qscaleb`

b must be an integer with exponent 0 and in the range +-2*(emax + prec). XXX: In my opinion +-(2*emax + prec) would be more sensible. The result is a with the value of b added to its exponent.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a multiplied by 10 to the power b. The stored numeric value is replaced by the result. |
| `a` | `const: @mpd_t` | [in] Decimal value whose exponent is adjusted. |
| `b` | `const: @mpd_t` | [in] Integer exponent increment, represented with decimal exponent zero; the implementation checks the context-dependent allowed range. |
| `ctx` | `const: @mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qscaleb ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `void`.

**Call shape [`mpd_qscaleb`](../number.lm2#L9277):**

```lm2
number\decimal\mpdecimal\qscaleb(input_result input_a input_b input_ctx input_status)
```

**C implementation:** [mpdecimal.c:3042](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3042)

Source: [mpdecimal.c:3036](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3036) · [mpdecimal.h.in:449](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-449) · [LMX adapter: number.lm2:9106](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9106) · [mpdecimal.c:3042](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3042) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:9106](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9106)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_30a11435d6e09686"></a>
## `mpd_qset_i32`

quietly set a decimal from an int32_t

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving the supplied native integer as a decimal value. The stored numeric value is replaced by the result. |
| `a` | `int32_t` | [in] Native integer value to store in the decimal destination. |
| `ctx` | `const: @mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qset_i32 ( mpd_t * result , int32_t a , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `void`.

**Call shape [`mpd_qset_i32`](../number.lm2#L7708):**

```lm2
number\decimal\mpdecimal\qset_i32(input_result input_a input_ctx input_status)
```

**C implementation:** [mpdecimal.c:1183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1183)

Source: [mpdecimal.c:1181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1181) · [mpdecimal.h.in:403](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-403) · [LMX adapter: number.lm2:7694](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7694) · [mpdecimal.c:1183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1183) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:7694](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7694)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_e90730f1fcd7cc7e"></a>
## `mpd_qset_i64`

quietly set a decimal from an int64_t

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving the supplied native integer as a decimal value. The stored numeric value is replaced by the result. |
| `a` | `int64_t` | [in] Native integer value to store in the decimal destination. |
| `ctx` | `const: @mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qset_i64 ( mpd_t * result , int64_t a , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `void`.

**Call shape [`mpd_qset_i64`](../number.lm2#L7765):**

```lm2
number\decimal\mpdecimal\qset_i64(input_result input_a input_ctx input_status)
```

**C implementation:** [mpdecimal.c:1262](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1262)

Source: [mpdecimal.c:1260](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1260) · [mpdecimal.h.in:407](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-407) · [LMX adapter: number.lm2:7751](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7751) · [mpdecimal.c:1262](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1262) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:7751](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7751)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_c79286b082b0cf21"></a>
## `mpd_qset_i64_exact`

quietly set a decimal from an int64_t, use a maxcontext for conversion

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `a` | `int64_t` | Native 64-bit integer assigned exactly to the decimal destination. † |
| `status` | `@uint32_t` | Bit-mask accumulator receiving arithmetic, conversion or allocation conditions via bitwise OR. † |

```c
void mpd_qset_i64_exact ( mpd_t * result , int64_t a , uint32_t * status )
```

**Native result:** `void`.

**Call shape [`mpd_qset_i64_exact`](../number.lm2#L7819):**

```lm2
number\decimal\mpdecimal\qset_i64_exact(input_result input_a input_status)
```

**C implementation:** [mpdecimal.c:1274](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1274)

Source: [mpdecimal.c:1272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1272) · [mpdecimal.h.in:409](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-409) · [LMX adapter: number.lm2:7808](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7808) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:7808](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7808)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_a477bc711ace37b5"></a>
## `mpd_qset_ssize`

quietly assign a C integer type to an mpd_t

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving the supplied native integer as a decimal value. The stored numeric value is replaced by the result. |
| `a` | `mpd_ssize_t` | [in] Native integer value to store in the decimal destination. |
| `ctx` | `const: @mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qset_ssize ( mpd_t * result , mpd_ssize_t a , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `void`.

**Call shape [`mpd_qset_ssize`](../number.lm2#L7853):**

```lm2
number\decimal\mpdecimal\qset_ssize(input_result input_a input_ctx input_status)
```

<details>
<summary>Details from the library documentation</summary>

quietly set a decimal from an mpd_ssize_t

</details>

**C implementation:** [mpdecimal.c:1165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1165)

Source: [mpdecimal.c:1163](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1163) · [mpdecimal.h.in:401](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-401) · [LMX adapter: number.lm2:7839](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7839) · [mpdecimal.h.in:402](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-402) · [LMX adapter: number.lm2:7839](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7839) · [mpdecimal.c:1165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1165) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:7839](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7839)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_b790c46b3c00b5e5"></a>
## `mpd_qset_string`

assignment from a string

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `@mpd_t` | [out] Initialized decimal destination receiving the decimal value parsed from s. The stored numeric value is replaced by the result. |
| `s` | `const: @char` | [in] Zero-terminated decimal text to parse, including its sign, coefficient and optional exponent or supported special-value spelling. |
| `ctx` | `const: @mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qset_string ( mpd_t * dec , const char * s , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `void`.

**Call shape [`mpd_qset_string`](../number.lm2#L7562):**

```lm2
number\decimal\mpdecimal\qset_string(input_dec input_s input_ctx input_status)
```

<details>
<summary>Details from the library documentation</summary>

convert a character string to a decimal

</details>

**C implementation:** [io.c:198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=en#line-198)

Source: [io.c:196](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=en#line-196) · [mpdecimal.h.in:389](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-389) · [LMX adapter: number.lm2:7547](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7547) · [mpdecimal.h.in:390](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-390) · [LMX adapter: number.lm2:7547](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7547) · [io.c:198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=en#line-198) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:7547](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7547)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Scientific notation](https://en.wikipedia.org/wiki/Scientific_notation) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_9c6a984297435eba"></a>
## `mpd_qset_string_exact`

convert a character string to a decimal, use a maxcontext for conversion

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `@mpd_t` | [out] Initialized decimal destination receiving the decimal value parsed from s. The stored numeric value is replaced by the result. |
| `s` | `const: @char` | [in] Zero-terminated decimal text to parse, including its sign, coefficient and optional exponent or supported special-value spelling. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qset_string_exact ( mpd_t * dec , const char * s , uint32_t * status )
```

**Native result:** `void`.

**Call shape [`mpd_qset_string_exact`](../number.lm2#L7595):**

```lm2
number\decimal\mpdecimal\qset_string_exact(input_dec input_s input_status)
```

**C implementation:** [io.c:330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=en#line-330)

Source: [io.c:328](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=en#line-328) · [mpdecimal.h.in:391](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-391) · [LMX adapter: number.lm2:7583](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7583) · [io.c:330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=en#line-330) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:7583](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7583)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Scientific notation](https://en.wikipedia.org/wiki/Scientific_notation) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_ac12e26543937568"></a>
## `mpd_qset_u32`

quietly set a decimal from a uint32_t

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving the supplied native integer as a decimal value. The stored numeric value is replaced by the result. |
| `a` | `uint32_t` | [in] Native integer value to store in the decimal destination. |
| `ctx` | `const: @mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qset_u32 ( mpd_t * result , uint32_t a , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `void`.

**Call shape [`mpd_qset_u32`](../number.lm2#L10312):**

```lm2
number\decimal\mpdecimal\qset_u32(input_result input_a input_ctx input_status)
```

**C implementation:** [mpdecimal.c:1191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1191)

Source: [mpdecimal.c:1189](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1189) · [mpdecimal.h.in:405](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-405) · [LMX adapter: number.lm2:10298](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10298) · [mpdecimal.c:1191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1191) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:10298](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10298)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_beabe232dc00a5ce"></a>
## `mpd_qset_u64`

quietly set a decimal from a uint64_t

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving the supplied native integer as a decimal value. The stored numeric value is replaced by the result. |
| `a` | `uint64_t` | [in] Native integer value to store in the decimal destination. |
| `ctx` | `const: @mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qset_u64 ( mpd_t * result , uint64_t a , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `void`.

**Call shape [`mpd_qset_u64`](../number.lm2#L10386):**

```lm2
number\decimal\mpdecimal\qset_u64(input_result input_a input_ctx input_status)
```

**C implementation:** [mpdecimal.c:1295](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1295)

Source: [mpdecimal.c:1293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1293) · [mpdecimal.h.in:408](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-408) · [LMX adapter: number.lm2:10372](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10372) · [mpdecimal.c:1295](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1295) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:10372](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10372)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_b38e775e5300a3e0"></a>
## `mpd_qset_u64_exact`

quietly set a decimal from a uint64_t, use a maxcontext for conversion

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `a` | `uint64_t` | Native 64-bit integer assigned exactly to the decimal destination. † |
| `status` | `@uint32_t` | Bit-mask accumulator receiving arithmetic, conversion or allocation conditions via bitwise OR. † |

```c
void mpd_qset_u64_exact ( mpd_t * result , uint64_t a , uint32_t * status )
```

**Native result:** `void`.

**Call shape [`mpd_qset_u64_exact`](../number.lm2#L10440):**

```lm2
number\decimal\mpdecimal\qset_u64_exact(input_result input_a input_status)
```

**C implementation:** [mpdecimal.c:1307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1307)

Source: [mpdecimal.c:1305](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1305) · [mpdecimal.h.in:410](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-410) · [LMX adapter: number.lm2:10429](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10429) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:10429](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10429)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_9e47ba39072b00e2"></a>
## `mpd_qset_uint`

quietly set a decimal from an mpd_uint_t

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving the supplied native integer as a decimal value. The stored numeric value is replaced by the result. |
| `a` | `mpd_uint_t` | [in] Native integer value to store in the decimal destination. |
| `ctx` | `const: @mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qset_uint ( mpd_t * result , mpd_uint_t a , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `void`.

**Call shape [`mpd_qset_uint`](../number.lm2#L7979):**

```lm2
number\decimal\mpdecimal\qset_uint(input_result input_a input_ctx input_status)
```

**C implementation:** [mpdecimal.c:1174](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1174)

Source: [mpdecimal.c:1172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1172) · [mpdecimal.h.in:404](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-404) · [LMX adapter: number.lm2:7965](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7965) · [mpdecimal.c:1174](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1174) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:7965](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7965)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_7bc1d0ca456c40b5"></a>
## `mpd_qsetclamp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@mpd_context_t` | Decimal arithmetic context: precision, exponent limits, rounding mode, traps and status flags. |
| `c` | `int` | Boolean 0/1 setting for IEEE exponent clamping. † |

**LMX result type:** `int`.

```c
int mpd_qsetclamp ( mpd_context_t * ctx , int c )
```

**Native result:** `int`.

**Call shape [`mpd_qsetclamp`](../number.lm2#L7428):**

```lm2
number\decimal\mpdecimal\qsetclamp(input_ctx input_c)
```

**C implementation:** [context.c:257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=en#line-257)

Source: [mpdecimal.h.in:291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-291) · [LMX adapter: number.lm2:7420](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7420) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-203) · [LMX adapter: number.lm2:7420](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7420)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_b3defecdc90d59ac"></a>
## `mpd_qsetcr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@mpd_context_t` | Decimal arithmetic context: precision, exponent limits, rounding mode, traps and status flags. |
| `c` | `int` | Boolean 0/1 allcr setting requesting correctly rounded transcendental results. † |

**LMX result type:** `int`.

```c
int mpd_qsetcr ( mpd_context_t * ctx , int c )
```

**Native result:** `int`.

**Call shape [`mpd_qsetcr`](../number.lm2#L7435):**

```lm2
number\decimal\mpdecimal\qsetcr(input_ctx input_c)
```

**C implementation:** [context.c:267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=en#line-267)

Source: [mpdecimal.h.in:292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-292) · [LMX adapter: number.lm2:7420](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7420) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-203) · [LMX adapter: number.lm2:7420](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7420)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_badf01ca7f5be8f3"></a>
## `mpd_qsetemax`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@mpd_context_t` | Decimal arithmetic context: precision, exponent limits, rounding mode, traps and status flags. |
| `emax` | `mpd_ssize_t` | Maximum permitted adjusted decimal exponent in the arithmetic context. † |

**LMX result type:** `int`.

```c
int mpd_qsetemax ( mpd_context_t * ctx , mpd_ssize_t emax )
```

**Native result:** `int`.

**Call shape [`mpd_qsetemax`](../number.lm2#L7460):**

```lm2
number\decimal\mpdecimal\qsetemax(input_ctx input_emax)
```

**C implementation:** [context.c:207](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=en#line-207)

Source: [mpdecimal.h.in:286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-286) · [LMX adapter: number.lm2:7452](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7452) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-203) · [LMX adapter: number.lm2:7452](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7452)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_0dfc82c6c596b814"></a>
## `mpd_qsetemin`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@mpd_context_t` | Decimal arithmetic context: precision, exponent limits, rounding mode, traps and status flags. |
| `emin` | `mpd_ssize_t` | Minimum permitted adjusted decimal exponent in the arithmetic context. † |

**LMX result type:** `int`.

```c
int mpd_qsetemin ( mpd_context_t * ctx , mpd_ssize_t emin )
```

**Native result:** `int`.

**Call shape [`mpd_qsetemin`](../number.lm2#L7472):**

```lm2
number\decimal\mpdecimal\qsetemin(input_ctx input_emin)
```

**C implementation:** [context.c:217](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=en#line-217)

Source: [mpdecimal.h.in:287](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-287) · [LMX adapter: number.lm2:7464](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7464) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-203) · [LMX adapter: number.lm2:7464](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7464)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_5629f1f936262237"></a>
## `mpd_qsetprec`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@mpd_context_t` | Decimal arithmetic context: precision, exponent limits, rounding mode, traps and status flags. |
| `prec` | `mpd_ssize_t` | Requested arithmetic precision for the operation. † |

**LMX result type:** `int`.

```c
int mpd_qsetprec ( mpd_context_t * ctx , mpd_ssize_t prec )
```

**Native result:** `int`.

**Call shape [`mpd_qsetprec`](../number.lm2#L7484):**

```lm2
number\decimal\mpdecimal\qsetprec(input_ctx input_prec)
```

**C implementation:** [context.c:197](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=en#line-197)

Source: [mpdecimal.h.in:285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-285) · [LMX adapter: number.lm2:7476](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7476) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-203) · [LMX adapter: number.lm2:7476](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7476)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_efb307872f0d6af7"></a>
## `mpd_qsetround`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@mpd_context_t` | Decimal arithmetic context: precision, exponent limits, rounding mode, traps and status flags. |
| `newround` | `int` | New decimal rounding-mode selector. † |

**LMX result type:** `int`.

```c
int mpd_qsetround ( mpd_context_t * ctx , int newround )
```

**Native result:** `int`.

**Call shape [`mpd_qsetround`](../number.lm2#L7447):**

```lm2
number\decimal\mpdecimal\qsetround(input_ctx input_newround)
```

**C implementation:** [context.c:227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=en#line-227)

Source: [mpdecimal.h.in:288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-288) · [LMX adapter: number.lm2:7439](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7439) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-203) · [LMX adapter: number.lm2:7439](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7439)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Rounding](https://en.wikipedia.org/wiki/Rounding) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_00050a387be62d53"></a>
## `mpd_qsetstatus`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@mpd_context_t` | [in,out] Decimal context whose stored status flags are replaced by flags. |
| `flags` | `uint32_t` | [in] New complete status bit mask. Values greater than MPD_Max_status are rejected; this setter replaces the old mask rather than adding flags or raising a trap. |

**LMX result type:** `int`.

```c
int mpd_qsetstatus ( mpd_context_t * ctx , uint32_t flags )
```

**Native result:** `int`.

**Call shape [`mpd_qsetstatus`](../number.lm2#L7508):**

```lm2
number\decimal\mpdecimal\qsetstatus(input_ctx input_flags)
```

**C implementation:** [context.c:247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=en#line-247)

Source: [mpdecimal.h.in:290](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-290) · [LMX adapter: number.lm2:7500](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7500) · [context.c:246](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=en#line-246) · [mpdecimal.h.in:216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-216) · [LMX adapter: number.lm2:7500](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7500)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_33ac85a9f1945ec6"></a>
## `mpd_qsettraps`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@mpd_context_t` | Decimal arithmetic context: precision, exponent limits, rounding mode, traps and status flags. |
| `flags` | `uint32_t` | Bit mask of decimal conditions that should trigger traps. † |

**LMX result type:** `int`.

```c
int mpd_qsettraps ( mpd_context_t * ctx , uint32_t flags )
```

**Native result:** `int`.

**Call shape [`mpd_qsettraps`](../number.lm2#L7515):**

```lm2
number\decimal\mpdecimal\qsettraps(input_ctx input_flags)
```

**C implementation:** [context.c:237](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=en#line-237)

Source: [mpdecimal.h.in:289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-289) · [LMX adapter: number.lm2:7500](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7500) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-203) · [LMX adapter: number.lm2:7500](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7500)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_c8c308eeae705e29"></a>
## `mpd_qshift`

Same as mpd_shiftn(), but the shift is specified by the decimal b, which must be an integer with a zero exponent. Infinities remain infinities.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving the coefficient of a shifted by b decimal digits. The stored numeric value is replaced by the result. |
| `a` | `const: @mpd_t` | [in] Decimal value whose coefficient is shifted. |
| `b` | `const: @mpd_t` | [in] Signed decimal-digit shift count, represented as an integer with exponent zero; positive shifts left and negative shifts right. |
| `ctx` | `const: @mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qshift ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `void`.

**Call shape [`mpd_qshift`](../number.lm2#L9292):**

```lm2
number\decimal\mpdecimal\qshift(input_result input_a input_b input_ctx input_status)
```

**C implementation:** [mpdecimal.c:3144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3144)

Source: [mpdecimal.c:3139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3139) · [mpdecimal.h.in:457](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-457) · [LMX adapter: number.lm2:9106](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9106) · [mpdecimal.c:3144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3144) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:9106](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9106)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_658f87de6557b09a"></a>
## `mpd_qshiftl`

Shift the coefficient of the operand to the left, no check for specials. Both operands may be the same pointer. If the result length has to be increased, mpd_qresize() might fail with MPD_Malloc_error.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `a` | `const: @mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `n` | `mpd_ssize_t` | Number of decimal coefficient digits to shift left or right. † |
| `status` | `@uint32_t` | Bit-mask accumulator receiving arithmetic, conversion or allocation conditions via bitwise OR. † |

**LMX result type:** `int`.

```c
int mpd_qshiftl ( mpd_t * result , const mpd_t * a , mpd_ssize_t n , uint32_t * status )
```

**Native result:** `int`.

**Call shape [`mpd_qshiftl`](../number.lm2#L8571):**

```lm2
number\decimal\mpdecimal\qshiftl(input_result input_a input_n input_status)
```

**C implementation:** [mpdecimal.c:2503](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2503)

Source: [mpdecimal.c:2497](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2497) · [mpdecimal.h.in:454](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-454) · [LMX adapter: number.lm2:8555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8555) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:8555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8555)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_8eeb727359cdd77d"></a>
## `mpd_qshiftn`

Shift the coefficient by n digits, positive n is a left shift. In the case of a left shift, the result is decapitated to fit the context precision. If you don't want that, use mpd_shiftl().

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `a` | `const: @mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `n` | `mpd_ssize_t` | Signed decimal digit shift; the sign selects left versus right. † |
| `ctx` | `const: @mpd_context_t` | Decimal arithmetic context: precision, exponent limits, rounding mode, traps and status flags. |
| `status` | `@uint32_t` | Bit-mask accumulator receiving arithmetic, conversion or allocation conditions via bitwise OR. † |

```c
void mpd_qshiftn ( mpd_t * result , const mpd_t * a , mpd_ssize_t n , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `void`.

**Call shape [`mpd_qshiftn`](../number.lm2#L8436):**

```lm2
number\decimal\mpdecimal\qshiftn(input_result input_a input_n input_ctx input_status)
```

**C implementation:** [mpdecimal.c:3112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3112)

Source: [mpdecimal.c:3106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3106) · [mpdecimal.h.in:458](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-458) · [LMX adapter: number.lm2:8418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8418) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:8418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8418) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-203) · [LMX adapter: number.lm2:8418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8418)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_4f304f75db6656d5"></a>
## `mpd_qshiftr`

Shift the coefficient of the operand to the right, no check for specials. Both operands may be the same pointer. Returns the rounding indicator to be used by mpd_rnd_incr(). If the result length has to be increased, mpd_qcopy() or mpd_qresize() might fail with MPD_Malloc_error. In those cases, MPD_UINT_MAX is returned.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `a` | `const: @mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `n` | `mpd_ssize_t` | Number of decimal coefficient digits to shift left or right. † |
| `status` | `@uint32_t` | Bit-mask accumulator receiving arithmetic, conversion or allocation conditions via bitwise OR. † |

**LMX result type:** `mpd_uint_t`.

```c
mpd_uint_t mpd_qshiftr ( mpd_t * result , const mpd_t * a , mpd_ssize_t n , uint32_t * status )
```

**Native result:** `mpd_uint_t`.

**Call shape [`mpd_qshiftr`](../number.lm2#L8592):**

```lm2
number\decimal\mpdecimal\qshiftr(input_result input_a input_n input_status)
```

**C implementation:** [mpdecimal.c:2630](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2630)

Source: [mpdecimal.c:2622](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2622) · [mpdecimal.h.in:455](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-455) · [LMX adapter: number.lm2:8575](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8575) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:8575](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8575)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_749f22bbac3b28ab"></a>
## `mpd_qshiftr_inplace`

Inplace shift of the coefficient to the right, no check for specials. Returns the rounding indicator for mpd_rnd_incr(). The function cannot fail.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `n` | `mpd_ssize_t` | Number of decimal coefficient digits to shift left or right. † |

**LMX result type:** `mpd_uint_t`.

```c
mpd_uint_t mpd_qshiftr_inplace ( mpd_t * result , mpd_ssize_t n )
```

**Native result:** `mpd_uint_t`.

**Call shape [`mpd_qshiftr_inplace`](../number.lm2#L7834):**

```lm2
number\decimal\mpdecimal\qshiftr_inplace(input_result input_n)
```

<a id="worked-capi_749f22bbac3b28ab"></a>
**LMX example · `mpd_qshiftr_inplace`**

Collect the inputs of `qshiftr_inplace` in one method description.

```lm2
ReadQshiftrInplace:
    @number\decimal\mpdecimal\mpd_t: givenResult
    number\decimal\mpdecimal\mpd_ssize_t: n
    return: number\decimal\mpdecimal\mpd_uint_t
    run:
        return: number\decimal\mpdecimal\qshiftr_inplace(givenResult n)
```

Calling `run` yields a `mpd_uint_t` value that another method of the same input type can receive.

**C implementation:** [mpdecimal.c:2593](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2593)

Source: [mpdecimal.c:2587](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2587) · [mpdecimal.h.in:456](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-456) · [LMX adapter: number.lm2:7824](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7824) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:7824](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7824)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_f86e399e7488426c"></a>
## `mpd_qsqrt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving the square root of a. The stored numeric value is replaced by the result. |
| `a` | `const: @mpd_t` | [in] Decimal input used to compute the square root of a. |
| `ctx` | `const: @mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qsqrt ( mpd_t * result , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `void`.

**Call shape [`mpd_qsqrt`](../number.lm2#L8935):**

```lm2
number\decimal\mpdecimal\qsqrt(input_result input_a input_ctx input_status)
```

**C implementation:** [mpdecimal.c:8168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-8168)

Source: [mpdecimal.h.in:519](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-519) · [LMX adapter: number.lm2:8732](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8732) · [mpdecimal.c:8168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-8168) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:8732](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8732)

**Further reading:** [DevDocs: sqrt (related C operation)](https://devdocs.io/c/numeric/math/sqrt) · [Wikipedia: Nth root](https://en.wikipedia.org/wiki/Nth_root) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_e163903178c6d215"></a>
## `mpd_qsset_i32`

quietly set a static decimal from an int32_t

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Static decimal destination with existing coefficient storage for at least two mpd_uint_t words, receiving the supplied native integer as a decimal value. This setter uses the supplied storage directly. |
| `a` | `int32_t` | [in] Native integer value to store in the decimal destination. |
| `ctx` | `const: @mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qsset_i32 ( mpd_t * result , int32_t a , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `void`.

**Call shape [`mpd_qsset_i32`](../number.lm2#L7721):**

```lm2
number\decimal\mpdecimal\qsset_i32(input_result input_a input_ctx input_status)
```

**C implementation:** [mpdecimal.c:1131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1131)

Source: [mpdecimal.c:1129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1129) · [mpdecimal.h.in:415](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-415) · [LMX adapter: number.lm2:7694](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7694) · [mpdecimal.c:1131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1131) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:7694](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7694)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_13254895d9bdcdab"></a>
## `mpd_qsset_i64`

quietly set a static decimal from an int64_t

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Static decimal destination with existing coefficient storage for at least two mpd_uint_t words, receiving the supplied native integer as a decimal value. This setter uses the supplied storage directly. |
| `a` | `int64_t` | [in] Native integer value to store in the decimal destination. |
| `ctx` | `const: @mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qsset_i64 ( mpd_t * result , int64_t a , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `void`.

**Call shape [`mpd_qsset_i64`](../number.lm2#L7778):**

```lm2
number\decimal\mpdecimal\qsset_i64(input_result input_a input_ctx input_status)
```

**C implementation:** [mpdecimal.c:1148](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1148)

Source: [mpdecimal.c:1146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1146) · [mpdecimal.h.in:667](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-667) · [LMX adapter: number.lm2:7751](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7751) · [mpdecimal.c:1148](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1148) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:7751](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7751)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_0cebec6b55f2d282"></a>
## `mpd_qsset_ssize`

quietly assign a C integer type to an mpd_t with a static coefficient

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Static decimal destination with existing coefficient storage for at least two mpd_uint_t words, receiving the supplied native integer as a decimal value. This setter uses the supplied storage directly. |
| `a` | `mpd_ssize_t` | [in] Native integer value to store in the decimal destination. |
| `ctx` | `const: @mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qsset_ssize ( mpd_t * result , mpd_ssize_t a , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `void`.

**Call shape [`mpd_qsset_ssize`](../number.lm2#L7866):**

```lm2
number\decimal\mpdecimal\qsset_ssize(input_result input_a input_ctx input_status)
```

<details>
<summary>Details from the library documentation</summary>

quietly set a static decimal from an mpd_ssize_t

</details>

**C implementation:** [mpdecimal.c:1097](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1097)

Source: [mpdecimal.c:1095](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1095) · [mpdecimal.h.in:413](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-413) · [LMX adapter: number.lm2:7839](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7839) · [mpdecimal.h.in:414](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-414) · [LMX adapter: number.lm2:7839](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7839) · [mpdecimal.c:1097](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1097) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:7839](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7839)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_811b08b4f675a6e2"></a>
## `mpd_qsset_u32`

quietly set a static decimal from a uint32_t

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Static decimal destination with existing coefficient storage for at least two mpd_uint_t words, receiving the supplied native integer as a decimal value. This setter uses the supplied storage directly. |
| `a` | `uint32_t` | [in] Native integer value to store in the decimal destination. |
| `ctx` | `const: @mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qsset_u32 ( mpd_t * result , uint32_t a , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `void`.

**Call shape [`mpd_qsset_u32`](../number.lm2#L10325):**

```lm2
number\decimal\mpdecimal\qsset_u32(input_result input_a input_ctx input_status)
```

**C implementation:** [mpdecimal.c:1139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1139)

Source: [mpdecimal.c:1137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1137) · [mpdecimal.h.in:417](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-417) · [LMX adapter: number.lm2:10298](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10298) · [mpdecimal.c:1139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1139) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:10298](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10298)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_e942bb9198ed978d"></a>
## `mpd_qsset_u64`

quietly set a static decimal from a uint64_t

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Static decimal destination with existing coefficient storage for at least two mpd_uint_t words, receiving the supplied native integer as a decimal value. This setter uses the supplied storage directly. |
| `a` | `uint64_t` | [in] Native integer value to store in the decimal destination. |
| `ctx` | `const: @mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qsset_u64 ( mpd_t * result , uint64_t a , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `void`.

**Call shape [`mpd_qsset_u64`](../number.lm2#L10399):**

```lm2
number\decimal\mpdecimal\qsset_u64(input_result input_a input_ctx input_status)
```

**C implementation:** [mpdecimal.c:1156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1156)

Source: [mpdecimal.c:1154](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1154) · [mpdecimal.h.in:668](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-668) · [LMX adapter: number.lm2:10372](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10372) · [mpdecimal.c:1156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1156) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:10372](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10372)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_f37720e9e6a0f6bf"></a>
## `mpd_qsset_uint`

quietly set a static decimal from an mpd_uint_t

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Static decimal destination with existing coefficient storage for at least two mpd_uint_t words, receiving the supplied native integer as a decimal value. This setter uses the supplied storage directly. |
| `a` | `mpd_uint_t` | [in] Native integer value to store in the decimal destination. |
| `ctx` | `const: @mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qsset_uint ( mpd_t * result , mpd_uint_t a , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `void`.

**Call shape [`mpd_qsset_uint`](../number.lm2#L7992):**

```lm2
number\decimal\mpdecimal\qsset_uint(input_result input_a input_ctx input_status)
```

**C implementation:** [mpdecimal.c:1122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1122)

Source: [mpdecimal.c:1120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1120) · [mpdecimal.h.in:416](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-416) · [LMX adapter: number.lm2:7965](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7965) · [mpdecimal.c:1122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1122) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:7965](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7965)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_5fc2e21609a0d300"></a>
## `mpd_qsub`

Subtract b from a.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination whose value is replaced with a - b, rounded according to ctx. Supply decimal storage such as an object returned by mpd_qnew or mpd_new; its previous numeric value is not an operand. |
| `a` | `const: @mpd_t` | [in] Decimal minuend: the value from which b is subtracted. |
| `b` | `const: @mpd_t` | [in] Decimal subtrahend: the value subtracted from a. |
| `ctx` | `const: @mpd_context_t` | [in] Arithmetic settings used for this result: decimal precision, exponent limits, rounding and clamp mode. This quiet operation reports new conditions through status. |
| `status` | `@uint32_t` | [in,out] Accumulator for decimal arithmetic condition flags raised by this operation, such as rounding, inexactness or division by zero. New bits are ORed into the existing value; start with 0 to collect only this call's conditions. |

```c
void mpd_qsub ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `void`.

**Call shape [`mpd_qsub`](../number.lm2#L9307):**

```lm2
number\decimal\mpdecimal\qsub(input_result input_a input_b input_ctx input_status)
```

**C implementation:** [mpdecimal.c:3524](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3524)

Source: [mpdecimal.c:3522](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3522) · [mpdecimal.h.in:493](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-493) · [LMX adapter: number.lm2:9106](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9106) · [mpdecimal.c:3523](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3523) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-203) · [LMX adapter: number.lm2:9106](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9106) · [mpalloc.c:180](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpalloc.c&lang=en#line-180) · [mpdecimal.h.in:216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-216) · [LMX adapter: number.lm2:9106](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9106)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_424ad2423d51f09d"></a>
## `mpd_qsub_i32`

Subtract int32_t from decimal.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a - b. The stored numeric value is replaced by the result. |
| `a` | `const: @mpd_t` | [in] Minuend: value from which b is subtracted. |
| `b` | `int32_t` | [in] Subtrahend: value subtracted from a. This entry point receives b as a native integer and converts it to decimal for the arithmetic. |
| `ctx` | `const: @mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qsub_i32 ( mpd_t * result , const mpd_t * a , int32_t b , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `void`.

**Call shape [`mpd_qsub_i32`](../number.lm2#L8147):**

```lm2
number\decimal\mpdecimal\qsub_i32(input_result input_a input_b input_ctx input_status)
```

**C implementation:** [mpdecimal.c:3673](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3673)

Source: [mpdecimal.c:3671](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3671) · [mpdecimal.h.in:495](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-495) · [LMX adapter: number.lm2:8089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8089) · [mpdecimal.c:3673](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3673) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:8089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8089)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_bf4435d33ecb474c"></a>
## `mpd_qsub_i64`

Subtract int64_t from decimal.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a - b. The stored numeric value is replaced by the result. |
| `a` | `const: @mpd_t` | [in] Minuend: value from which b is subtracted. |
| `b` | `int64_t` | [in] Subtrahend: value subtracted from a. This entry point receives b as a native integer and converts it to decimal for the arithmetic. |
| `ctx` | `const: @mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qsub_i64 ( mpd_t * result , const mpd_t * a , int64_t b , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `void`.

**Call shape [`mpd_qsub_i64`](../number.lm2#L8262):**

```lm2
number\decimal\mpdecimal\qsub_i64(input_result input_a input_b input_ctx input_status)
```

**C implementation — source variants:** [mpdecimal.c:3690](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3690) · [mpdecimal.c:3706](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3706)

Source: [mpdecimal.c:3688](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3688) · [mpdecimal.h.in:524](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-524) · [LMX adapter: number.lm2:8203](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8203) · [mpdecimal.c:3690](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3690) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:8203](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8203)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_0c89616659ab257a"></a>
## `mpd_qsub_ssize`

Subtract mpd_ssize_t from decimal.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a - b. The stored numeric value is replaced by the result. |
| `a` | `const: @mpd_t` | [in] Minuend: value from which b is subtracted. |
| `b` | `mpd_ssize_t` | [in] Subtrahend: value subtracted from a. This entry point receives b as a native integer and converts it to decimal for the arithmetic. |
| `ctx` | `const: @mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qsub_ssize ( mpd_t * result , const mpd_t * a , mpd_ssize_t b , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `void`.

**Call shape [`mpd_qsub_ssize`](../number.lm2#L8377):**

```lm2
number\decimal\mpdecimal\qsub_ssize(input_result input_a input_b input_ctx input_status)
```

**C implementation:** [mpdecimal.c:3583](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3583)

Source: [mpdecimal.c:3581](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3581) · [mpdecimal.h.in:494](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-494) · [LMX adapter: number.lm2:8318](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8318) · [mpdecimal.c:3583](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3583) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:8318](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8318)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_373a884711400340"></a>
## `mpd_qsub_u32`

Subtract uint32_t from decimal.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a - b. The stored numeric value is replaced by the result. |
| `a` | `const: @mpd_t` | [in] Minuend: value from which b is subtracted. |
| `b` | `uint32_t` | [in] Subtrahend: value subtracted from a. This entry point receives b as a native integer and converts it to decimal for the arithmetic. |
| `ctx` | `const: @mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qsub_u32 ( mpd_t * result , const mpd_t * a , uint32_t b , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `void`.

**Call shape [`mpd_qsub_u32`](../number.lm2#L10053):**

```lm2
number\decimal\mpdecimal\qsub_u32(input_result input_a input_b input_ctx input_status)
```

**C implementation:** [mpdecimal.c:3681](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3681)

Source: [mpdecimal.c:3679](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3679) · [mpdecimal.h.in:497](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-497) · [LMX adapter: number.lm2:9995](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9995) · [mpdecimal.c:3681](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3681) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:9995](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9995)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_4dc04436fb9438c7"></a>
## `mpd_qsub_u64`

Subtract uint64_t from decimal.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a - b. The stored numeric value is replaced by the result. |
| `a` | `const: @mpd_t` | [in] Minuend: value from which b is subtracted. |
| `b` | `uint64_t` | [in] Subtrahend: value subtracted from a. This entry point receives b as a native integer and converts it to decimal for the arithmetic. |
| `ctx` | `const: @mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qsub_u64 ( mpd_t * result , const mpd_t * a , uint64_t b , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `void`.

**Call shape [`mpd_qsub_u64`](../number.lm2#L10168):**

```lm2
number\decimal\mpdecimal\qsub_u64(input_result input_a input_b input_ctx input_status)
```

**C implementation — source variants:** [mpdecimal.c:3698](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3698) · [mpdecimal.c:3720](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3720)

Source: [mpdecimal.c:3696](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3696) · [mpdecimal.h.in:525](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-525) · [LMX adapter: number.lm2:10109](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10109) · [mpdecimal.c:3698](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3698) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:10109](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10109)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_1b5f3e8fdb2876bb"></a>
## `mpd_qsub_uint`

Subtract mpd_uint_t from decimal.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a - b. The stored numeric value is replaced by the result. |
| `a` | `const: @mpd_t` | [in] Minuend: value from which b is subtracted. |
| `b` | `mpd_uint_t` | [in] Subtrahend: value subtracted from a. This entry point receives b as a native integer and converts it to decimal for the arithmetic. |
| `ctx` | `const: @mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qsub_uint ( mpd_t * result , const mpd_t * a , mpd_uint_t b , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `void`.

**Call shape [`mpd_qsub_uint`](../number.lm2#L8656):**

```lm2
number\decimal\mpdecimal\qsub_uint(input_result input_a input_b input_ctx input_status)
```

**C implementation:** [mpdecimal.c:3597](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3597)

Source: [mpdecimal.c:3595](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3595) · [mpdecimal.h.in:496](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-496) · [LMX adapter: number.lm2:8597](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8597) · [mpdecimal.c:3597](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3597) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:8597](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8597)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_e49e59c223fd51e0"></a>
## `mpd_qtrunc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving the integral part of a truncated toward zero. The stored numeric value is replaced by the result. |
| `a` | `const: @mpd_t` | [in] Decimal input used to compute the integral part of a truncated toward zero. |
| `ctx` | `const: @mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qtrunc ( mpd_t * result , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `void`.

**Call shape [`mpd_qtrunc`](../number.lm2#L8946):**

```lm2
number\decimal\mpdecimal\qtrunc(input_result input_a input_ctx input_status)
```

**C implementation:** [mpdecimal.c:7490](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-7490)

Source: [mpdecimal.h.in:470](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-470) · [LMX adapter: number.lm2:8732](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8732) · [mpdecimal.c:7490](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-7490) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:8732](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8732)

**Further reading:** [DevDocs: trunc (related C operation)](https://devdocs.io/c/numeric/math/trunc) · [Wikipedia: Rounding](https://en.wikipedia.org/wiki/Rounding) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_416c8d6d5b87b32e"></a>
## `mpd_quantize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `a` | `const: @mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `b` | `const: @mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `ctx` | `@mpd_context_t` | Decimal arithmetic context: precision, exponent limits, rounding mode, traps and status flags. |

```c
void mpd_quantize ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_quantize`](../number.lm2#L9638):**

```lm2
number\decimal\mpdecimal\quantize(input_result input_a input_b input_ctx)
```

**C implementation:** [mpsignal.c:873](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-873)

Source: [mpdecimal.h.in:638](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-638) · [LMX adapter: number.lm2:9517](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9517) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:9517](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9517) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-203) · [LMX adapter: number.lm2:9517](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9517)

**Further reading:** [DevDocs: Numeric conversions (related C reference)](https://devdocs.io/c/language/conversion) · [Wikipedia: Rounding](https://en.wikipedia.org/wiki/Rounding) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_cf938dd69d1ba55e"></a>
## `mpd_qxor`

Logical Xor

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving the digitwise logical XOR of a and b. The stored numeric value is replaced by the result. |
| `a` | `const: @mpd_t` | [in] First logical decimal operand: nonnegative, exponent zero, and coefficient digits 0 or 1. |
| `b` | `const: @mpd_t` | [in] Second logical decimal operand: nonnegative, exponent zero, and coefficient digits 0 or 1. |
| `ctx` | `const: @mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qxor ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `void`.

**Call shape [`mpd_qxor`](../number.lm2#L9322):**

```lm2
number\decimal\mpdecimal\qxor(input_result input_a input_b input_ctx input_status)
```

**C implementation:** [mpdecimal.c:3189](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3189)

Source: [mpdecimal.c:3187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3187) · [mpdecimal.h.in:450](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-450) · [LMX adapter: number.lm2:9106](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9106) · [mpdecimal.c:3189](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3189) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:9106](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9106)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_f065b1982630f0cd"></a>
## `mpd_radix`

Radix

### Arguments

No arguments.

**LMX result type:** `long`.

```c
long mpd_radix ( void )
```

**Native result:** `long`.

**Call shape [`mpd_radix`](../number.lm2#L10816):**

```lm2
number\decimal\mpdecimal\radix()
```

**C implementation:** [mpdecimal.c:398](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-398)

Source: [mpdecimal.c:396](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-396) · [mpdecimal.h.in:719](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-719) · [LMX adapter: number.lm2:10810](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10810)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_7432ef6918014c08"></a>
## `mpd_realloc`

realloc with overflow checking

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ptr` | `@` | Existing allocation to resize. † |
| `nmemb` | `mpd_size_t` | Number of allocation elements. † |
| `size` | `mpd_size_t` | Size of each allocation element in bytes. † |
| `err` | `@uint8_t` | Error flag set if size arithmetic overflows or reallocation fails. † |

**LMX result type:** `@`.

```c
void * mpd_realloc ( void * ptr , mpd_size_t nmemb , mpd_size_t size , uint8_t * err )
```

**Native result:** `void *`.

**Call shape [`mpd_realloc`](../number.lm2#L7008):**

```lm2
number\decimal\mpdecimal\realloc(input_ptr input_nmemb input_size input_err)
```

**C implementation:** [mpalloc.c:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpalloc.c&lang=en#line-109)

Source: [mpalloc.c:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpalloc.c&lang=en#line-107) · [mpdecimal.h.in:782](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-782) · [LMX adapter: number.lm2:6997](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6997)

**Further reading:** [DevDocs: realloc (related C operation)](https://devdocs.io/c/memory/realloc) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_9c6e3b286c77684b"></a>
## `mpd_reduce`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a with unnecessary trailing coefficient zeros removed. The stored numeric value is replaced by the result. |
| `a` | `const: @mpd_t` | [in] Decimal input used to compute a with unnecessary trailing coefficient zeros removed. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_reduce ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_reduce`](../number.lm2#L9915):**

```lm2
number\decimal\mpdecimal\reduce(input_result input_a input_ctx)
```

**C implementation:** [mpsignal.c:889](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-889)

Source: [mpdecimal.h.in:640](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-640) · [LMX adapter: number.lm2:9750](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9750) · [mpsignal.c:889](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-889) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:9750](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9750)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_930566aece8b5697"></a>
## `mpd_rem`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@mpd_t` | [out] Initialized decimal destination receiving the remainder of a divided by b. The stored numeric value is replaced by the result. |
| `a` | `const: @mpd_t` | [in] Dividend whose remainder is computed. |
| `b` | `const: @mpd_t` | [in] Divisor used to compute the remainder. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_rem ( mpd_t * r , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_rem`](../number.lm2#L9461):**

```lm2
number\decimal\mpdecimal\rem(input_r input_a input_b input_ctx)
```

**C implementation:** [mpsignal.c:897](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-897)

Source: [mpdecimal.h.in:641](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-641) · [LMX adapter: number.lm2:9450](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9450) · [mpsignal.c:897](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-897) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:9450](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9450)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_e3dfa222a01b0454"></a>
## `mpd_rem_near`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@mpd_t` | [out] Initialized decimal destination receiving the remainder using the nearest integer quotient, with ties to an even quotient. The stored numeric value is replaced by the result. |
| `a` | `const: @mpd_t` | [in] Dividend. |
| `b` | `const: @mpd_t` | [in] Divisor. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_rem_near ( mpd_t * r , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_rem_near`](../number.lm2#L9471):**

```lm2
number\decimal\mpdecimal\rem_near(input_r input_a input_b input_ctx)
```

**C implementation:** [mpsignal.c:905](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-905)

Source: [mpdecimal.h.in:642](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-642) · [LMX adapter: number.lm2:9450](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9450) · [mpsignal.c:905](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-905) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:9450](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9450)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_e46e832305fff667"></a>
## `mpd_rescale`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a rescaled to decimal exponent exp. The stored numeric value is replaced by the result. |
| `a` | `const: @mpd_t` | [in] Decimal value whose quantum is changed. |
| `exp` | `mpd_ssize_t` | [in] Requested decimal exponent of the result, determining the position of its least significant coefficient digit. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_rescale ( mpd_t * result , const mpd_t * a , mpd_ssize_t exp , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_rescale`](../number.lm2#L8504):**

```lm2
number\decimal\mpdecimal\rescale(input_result input_a input_exp input_ctx)
```

**C implementation:** [mpsignal.c:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-881)

Source: [mpdecimal.h.in:639](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-639) · [LMX adapter: number.lm2:8491](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8491) · [mpsignal.c:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-881) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:8491](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8491)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Rounding](https://en.wikipedia.org/wiki/Rounding) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_01ef105f22ef7c50"></a>
## `mpd_resize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `nwords` | `mpd_ssize_t` | Requested coefficient-storage capacity in mpd_uint_t words. † |
| `ctx` | `@mpd_context_t` | Decimal arithmetic context: precision, exponent limits, rounding mode, traps and status flags. |

**LMX result type:** `int`.

```c
int mpd_resize ( mpd_t * result , mpd_ssize_t nwords , mpd_context_t * ctx )
```

**Native result:** `int`.

**Call shape [`mpd_resize`](../number.lm2#L7908):**

```lm2
number\decimal\mpdecimal\resize(input_result input_nwords input_ctx)
```

**C implementation:** [mpdecimal.c:588](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-588)

Source: [mpdecimal.h.in:795](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-795) · [LMX adapter: number.lm2:7897](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7897) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-203) · [LMX adapter: number.lm2:7897](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7897) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:7897](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7897)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_887ddb8c87d29948"></a>
## `mpd_resize_zero`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `nwords` | `mpd_ssize_t` | Requested coefficient-storage capacity in mpd_uint_t words. † |
| `ctx` | `@mpd_context_t` | Decimal arithmetic context: precision, exponent limits, rounding mode, traps and status flags. |

**LMX result type:** `int`.

```c
int mpd_resize_zero ( mpd_t * result , mpd_ssize_t nwords , mpd_context_t * ctx )
```

**Native result:** `int`.

**Call shape [`mpd_resize_zero`](../number.lm2#L7917):**

```lm2
number\decimal\mpdecimal\resize_zero(input_result input_nwords input_ctx)
```

**C implementation:** [mpdecimal.c:599](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-599)

Source: [mpdecimal.h.in:796](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-796) · [LMX adapter: number.lm2:7897](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7897) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-203) · [LMX adapter: number.lm2:7897](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7897) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:7897](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7897)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_c5c5029b23f8741e"></a>
## `mpd_rotate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving the coefficient of a rotated by b decimal digits within the context precision. The stored numeric value is replaced by the result. |
| `a` | `const: @mpd_t` | [in] Decimal value whose coefficient digits are rotated. |
| `b` | `const: @mpd_t` | [in] Signed digit count, represented as an integer with exponent zero; positive rotates left and negative rotates right. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_rotate ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_rotate`](../number.lm2#L9649):**

```lm2
number\decimal\mpdecimal\rotate(input_result input_a input_b input_ctx)
```

**C implementation:** [mpsignal.c:398](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-398)

Source: [mpdecimal.h.in:590](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-590) · [LMX adapter: number.lm2:9517](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9517) · [mpsignal.c:398](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-398) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:9517](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9517)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_86352a1681e974ab"></a>
## `mpd_round_to_int`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a rounded to an integral value with the context rounding mode. The stored numeric value is replaced by the result. |
| `a` | `const: @mpd_t` | [in] Decimal input used to compute a rounded to an integral value with the context rounding mode. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_round_to_int ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_round_to_int`](../number.lm2#L9925):**

```lm2
number\decimal\mpdecimal\round_to_int(input_result input_a input_ctx)
```

**C implementation:** [mpsignal.c:921](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-921)

Source: [mpdecimal.h.in:644](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-644) · [LMX adapter: number.lm2:9750](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9750) · [mpsignal.c:921](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-921) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:9750](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9750)

**Further reading:** [DevDocs: Numeric conversions (related C reference)](https://devdocs.io/c/language/conversion) · [Wikipedia: Rounding](https://en.wikipedia.org/wiki/Rounding) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_b9c598e307f2610e"></a>
## `mpd_round_to_intx`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a rounded to an integral value, reporting inexact/rounded conditions. The stored numeric value is replaced by the result. |
| `a` | `const: @mpd_t` | [in] Decimal input used to compute a rounded to an integral value, reporting inexact/rounded conditions. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_round_to_intx ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_round_to_intx`](../number.lm2#L9935):**

```lm2
number\decimal\mpdecimal\round_to_intx(input_result input_a input_ctx)
```

**C implementation:** [mpsignal.c:913](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-913)

Source: [mpdecimal.h.in:643](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-643) · [LMX adapter: number.lm2:9750](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9750) · [mpsignal.c:913](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-913) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:9750](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9750)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Rounding](https://en.wikipedia.org/wiki/Rounding) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_efadacc0e1ed6a0d"></a>
## `mpd_same_quantum`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `b` | `const: @mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |

**LMX result type:** `int`.

```c
int mpd_same_quantum ( const mpd_t * a , const mpd_t * b )
```

**Native result:** `int`.

**Call shape [`mpd_same_quantum`](../number.lm2#L10953):**

```lm2
number\decimal\mpdecimal\same_quantum(input_a input_b)
```

**C implementation:** [mpdecimal.c:7536](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-7536)

Source: [mpdecimal.h.in:451](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-451) · [LMX adapter: number.lm2:10927](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10927) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:10927](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10927)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_5d7cba2ff2aa429f"></a>
## `mpd_scaleb`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a multiplied by 10 to the power b. The stored numeric value is replaced by the result. |
| `a` | `const: @mpd_t` | [in] Decimal value whose exponent is adjusted. |
| `b` | `const: @mpd_t` | [in] Integer exponent increment, represented with decimal exponent zero; the implementation checks the context-dependent allowed range. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_scaleb ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_scaleb`](../number.lm2#L9660):**

```lm2
number\decimal\mpdecimal\scaleb(input_result input_a input_b input_ctx)
```

**C implementation:** [mpsignal.c:406](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-406)

Source: [mpdecimal.h.in:591](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-591) · [LMX adapter: number.lm2:9517](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9517) · [mpsignal.c:406](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-406) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:9517](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9517)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_7cdd6d59b4a78de9"></a>
## `mpd_set_const_data`

Set data to const

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |

```c
void mpd_set_const_data ( mpd_t * result )
```

**Native result:** `void`.

**Call shape [`mpd_set_const_data`](../number.lm2#L11257):**

```lm2
number\decimal\mpdecimal\set_const_data(input_result)
```

**C implementation:** [mpdecimal.c:717](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-717)

Source: [mpdecimal.c:715](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-715) · [mpdecimal.h.in:748](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-748) · [LMX adapter: number.lm2:11235](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-11235) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:11235](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-11235)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_696c1de3b48d09ac"></a>
## `mpd_set_dynamic`

Set to dynamic

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |

```c
void mpd_set_dynamic ( mpd_t * result )
```

**Native result:** `void`.

**Call shape [`mpd_set_dynamic`](../number.lm2#L11264):**

```lm2
number\decimal\mpdecimal\set_dynamic(input_result)
```

**C implementation:** [mpdecimal.c:680](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-680)

Source: [mpdecimal.c:678](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-678) · [mpdecimal.h.in:743](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-743) · [LMX adapter: number.lm2:11235](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-11235) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:11235](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-11235)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_7fa2e124afca33ec"></a>
## `mpd_set_dynamic_data`

Set data to dynamic

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |

```c
void mpd_set_dynamic_data ( mpd_t * result )
```

**Native result:** `void`.

**Call shape [`mpd_set_dynamic_data`](../number.lm2#L11271):**

```lm2
number\decimal\mpdecimal\set_dynamic_data(input_result)
```

**C implementation:** [mpdecimal.c:694](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-694)

Source: [mpdecimal.c:692](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-692) · [mpdecimal.h.in:745](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-745) · [LMX adapter: number.lm2:11235](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-11235) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:11235](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-11235)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_4a879a9d551a11b3"></a>
## `mpd_set_flags`

Set flags, preserving memory attributes.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `flags` | `uint8_t` | Representation flags stored on the decimal object, distinct from arithmetic status flags. † |

```c
void mpd_set_flags ( mpd_t * result , uint8_t flags )
```

**Native result:** `void`.

**Call shape [`mpd_set_flags`](../number.lm2#L10453):**

```lm2
number\decimal\mpdecimal\set_flags(input_result input_flags)
```

**C implementation:** [mpdecimal.c:732](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-732)

Source: [mpdecimal.c:730](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-730) · [mpdecimal.h.in:750](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-750) · [LMX adapter: number.lm2:10445](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10445) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:10445](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10445)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_06e17d7748be1163"></a>
## `mpd_set_i32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving the supplied native integer as a decimal value. The stored numeric value is replaced by the result. |
| `a` | `int32_t` | [in] Native integer value to store in the decimal destination. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_set_i32 ( mpd_t * result , int32_t a , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_set_i32`](../number.lm2#L7736):**

```lm2
number\decimal\mpdecimal\set_i32(input_result input_a input_ctx)
```

**C implementation:** [mpsignal.c:197](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-197)

Source: [mpdecimal.h.in:565](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-565) · [LMX adapter: number.lm2:7726](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7726) · [mpsignal.c:197](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-197) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:7726](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7726)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_eb87744862b1323b"></a>
## `mpd_set_i64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving the supplied native integer as a decimal value. The stored numeric value is replaced by the result. |
| `a` | `int64_t` | [in] Native integer value to store in the decimal destination. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_set_i64 ( mpd_t * result , int64_t a , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_set_i64`](../number.lm2#L7793):**

```lm2
number\decimal\mpdecimal\set_i64(input_result input_a input_ctx)
```

**C implementation:** [mpsignal.c:206](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-206)

Source: [mpdecimal.h.in:569](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-569) · [LMX adapter: number.lm2:7783](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7783) · [mpsignal.c:206](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-206) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:7783](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7783)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_9c9572159f27bf97"></a>
## `mpd_set_infinity`

Set infinity

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |

```c
void mpd_set_infinity ( mpd_t * result )
```

**Native result:** `void`.

**Call shape [`mpd_set_infinity`](../number.lm2#L11278):**

```lm2
number\decimal\mpdecimal\set_infinity(input_result)
```

**C implementation:** [mpdecimal.c:642](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-642)

Source: [mpdecimal.c:640](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-640) · [mpdecimal.h.in:738](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-738) · [LMX adapter: number.lm2:11235](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-11235) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:11235](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-11235)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_fb680819e2214c44"></a>
## `mpd_set_negative`

Set to negative

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |

```c
void mpd_set_negative ( mpd_t * result )
```

**Native result:** `void`.

**Call shape [`mpd_set_negative`](../number.lm2#L11285):**

```lm2
number\decimal\mpdecimal\set_negative(input_result)
```

**C implementation:** [mpdecimal.c:666](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-666)

Source: [mpdecimal.c:664](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-664) · [mpdecimal.h.in:741](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-741) · [LMX adapter: number.lm2:11235](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-11235) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:11235](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-11235)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_62db07bba1f38cc0"></a>
## `mpd_set_positive`

Set to positive

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |

```c
void mpd_set_positive ( mpd_t * result )
```

**Native result:** `void`.

**Call shape [`mpd_set_positive`](../number.lm2#L11292):**

```lm2
number\decimal\mpdecimal\set_positive(input_result)
```

**C implementation:** [mpdecimal.c:673](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-673)

Source: [mpdecimal.c:671](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-671) · [mpdecimal.h.in:742](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-742) · [LMX adapter: number.lm2:11235](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-11235) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:11235](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-11235)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_c2f97f04a02f75a1"></a>
## `mpd_set_qnan`

Set qNaN

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |

```c
void mpd_set_qnan ( mpd_t * result )
```

**Native result:** `void`.

**Call shape [`mpd_set_qnan`](../number.lm2#L11299):**

```lm2
number\decimal\mpdecimal\set_qnan(input_result)
```

**C implementation:** [mpdecimal.c:650](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-650)

Source: [mpdecimal.c:648](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-648) · [mpdecimal.h.in:739](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-739) · [LMX adapter: number.lm2:11235](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-11235) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:11235](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-11235)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_845fb43957813535"></a>
## `mpd_set_shared_data`

Set data to shared

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |

```c
void mpd_set_shared_data ( mpd_t * result )
```

**Native result:** `void`.

**Call shape [`mpd_set_shared_data`](../number.lm2#L11306):**

```lm2
number\decimal\mpdecimal\set_shared_data(input_result)
```

**C implementation:** [mpdecimal.c:709](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-709)

Source: [mpdecimal.c:707](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-707) · [mpdecimal.h.in:747](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-747) · [LMX adapter: number.lm2:11235](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-11235) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:11235](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-11235)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_bcabcce5036cb73e"></a>
## `mpd_set_sign`

Set sign

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `sign` | `uint8_t` | Sign bit to apply to the decimal value. † |

```c
void mpd_set_sign ( mpd_t * result , uint8_t sign )
```

**Native result:** `void`.

**Call shape [`mpd_set_sign`](../number.lm2#L10465):**

```lm2
number\decimal\mpdecimal\set_sign(input_result input_sign)
```

**C implementation:** [mpdecimal.c:624](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-624)

Source: [mpdecimal.c:622](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-622) · [mpdecimal.h.in:735](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-735) · [LMX adapter: number.lm2:10457](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10457) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:10457](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10457)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_6f0371a9040fc06d"></a>
## `mpd_set_snan`

Set sNaN

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |

```c
void mpd_set_snan ( mpd_t * result )
```

**Native result:** `void`.

**Call shape [`mpd_set_snan`](../number.lm2#L11313):**

```lm2
number\decimal\mpdecimal\set_snan(input_result)
```

**C implementation:** [mpdecimal.c:658](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-658)

Source: [mpdecimal.c:656](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-656) · [mpdecimal.h.in:740](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-740) · [LMX adapter: number.lm2:11235](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-11235) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:11235](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-11235)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_a209d3fa84fe84a6"></a>
## `mpd_set_ssize`

set mpd from signed integer

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving the supplied native integer as a decimal value. The stored numeric value is replaced by the result. |
| `a` | `mpd_ssize_t` | [in] Native integer value to store in the decimal destination. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_set_ssize ( mpd_t * result , mpd_ssize_t a , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_set_ssize`](../number.lm2#L7882):**

```lm2
number\decimal\mpdecimal\set_ssize(input_result input_a input_ctx)
```

**C implementation:** [mpsignal.c:189](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-189)

Source: [mpsignal.c:187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-187) · [mpdecimal.h.in:564](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-564) · [LMX adapter: number.lm2:7871](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7871) · [mpsignal.c:189](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-189) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:7871](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7871)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_fe43a77da9c31e6d"></a>
## `mpd_set_static`

Set to static

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |

```c
void mpd_set_static ( mpd_t * result )
```

**Native result:** `void`.

**Call shape [`mpd_set_static`](../number.lm2#L11320):**

```lm2
number\decimal\mpdecimal\set_static(input_result)
```

**C implementation:** [mpdecimal.c:687](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-687)

Source: [mpdecimal.c:685](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-685) · [mpdecimal.h.in:744](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-744) · [LMX adapter: number.lm2:11235](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-11235) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:11235](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-11235)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_99cd67865d0c4ad2"></a>
## `mpd_set_static_data`

Set data to static

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |

```c
void mpd_set_static_data ( mpd_t * result )
```

**Native result:** `void`.

**Call shape [`mpd_set_static_data`](../number.lm2#L11327):**

```lm2
number\decimal\mpdecimal\set_static_data(input_result)
```

**C implementation:** [mpdecimal.c:701](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-701)

Source: [mpdecimal.c:699](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-699) · [mpdecimal.h.in:746](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-746) · [LMX adapter: number.lm2:11235](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-11235) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:11235](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-11235)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_eb39b3f1d3245c8c"></a>
## `mpd_set_string`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving the decimal value parsed from s. The stored numeric value is replaced by the result. |
| `s` | `const: @char` | [in] Zero-terminated decimal text to parse, including its sign, coefficient and optional exponent or supported special-value spelling. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_set_string ( mpd_t * result , const char * s , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_set_string`](../number.lm2#L7578):**

```lm2
number\decimal\mpdecimal\set_string(input_result input_s input_ctx)
```

**C implementation:** [mpsignal.c:118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-118)

Source: [mpdecimal.h.in:558](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-558) · [LMX adapter: number.lm2:7567](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7567) · [mpsignal.c:118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-118) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:7567](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7567)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Scientific notation](https://en.wikipedia.org/wiki/Scientific_notation) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_fa9d843549a2d233"></a>
## `mpd_set_u32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving the supplied native integer as a decimal value. The stored numeric value is replaced by the result. |
| `a` | `uint32_t` | [in] Native integer value to store in the decimal destination. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_set_u32 ( mpd_t * result , uint32_t a , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_set_u32`](../number.lm2#L10340):**

```lm2
number\decimal\mpdecimal\set_u32(input_result input_a input_ctx)
```

**C implementation:** [mpsignal.c:224](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-224)

Source: [mpdecimal.h.in:567](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-567) · [LMX adapter: number.lm2:10330](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10330) · [mpsignal.c:224](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-224) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:10330](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10330)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_ed1508852758315e"></a>
## `mpd_set_u64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving the supplied native integer as a decimal value. The stored numeric value is replaced by the result. |
| `a` | `uint64_t` | [in] Native integer value to store in the decimal destination. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_set_u64 ( mpd_t * result , uint64_t a , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_set_u64`](../number.lm2#L10414):**

```lm2
number\decimal\mpdecimal\set_u64(input_result input_a input_ctx)
```

**C implementation:** [mpsignal.c:233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-233)

Source: [mpdecimal.h.in:570](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-570) · [LMX adapter: number.lm2:10404](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10404) · [mpsignal.c:233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-233) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:10404](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10404)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_c061783771108727"></a>
## `mpd_set_uint`

set mpd from unsigned integer

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving the supplied native integer as a decimal value. The stored numeric value is replaced by the result. |
| `a` | `mpd_uint_t` | [in] Native integer value to store in the decimal destination. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_set_uint ( mpd_t * result , mpd_uint_t a , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_set_uint`](../number.lm2#L8008):**

```lm2
number\decimal\mpdecimal\set_uint(input_result input_a input_ctx)
```

**C implementation:** [mpsignal.c:216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-216)

Source: [mpsignal.c:214](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-214) · [mpdecimal.h.in:566](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-566) · [LMX adapter: number.lm2:7997](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7997) · [mpsignal.c:216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-216) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:7997](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7997)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_20c51e6173227caf"></a>
## `mpd_setdigits`

set number of decimal digits in the coefficient

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |

```c
void mpd_setdigits ( mpd_t * result )
```

**Native result:** `void`.

**Call shape [`mpd_setdigits`](../number.lm2#L11334):**

```lm2
number\decimal\mpdecimal\setdigits(input_result)
```

<details>
<summary>Details from the library documentation</summary>

Set digits. Assumption: result->len is initialized and > 0.

</details>

**C implementation:** [mpdecimal.c:616](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-616)

Source: [mpdecimal.c:614](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-614) · [mpdecimal.h.in:733](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-733) · [LMX adapter: number.lm2:11235](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-11235) · [mpdecimal.h.in:734](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-734) · [LMX adapter: number.lm2:11235](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-11235) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:11235](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-11235)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_d984798d3580c9d6"></a>
## `mpd_seterror`

set to NaN with error flags

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `flags` | `uint32_t` | Decimal condition bits to record and, for the signaling entry point, test against enabled traps. † |
| `status` | `@uint32_t` | Bit-mask accumulator receiving arithmetic, conversion or allocation conditions via bitwise OR. † |

```c
void mpd_seterror ( mpd_t * result , uint32_t flags , uint32_t * status )
```

**Native result:** `void`.

**Call shape [`mpd_seterror`](../number.lm2#L10367):**

```lm2
number\decimal\mpdecimal\seterror(input_result input_flags input_status)
```

<details>
<summary>Details from the library documentation</summary>

Set result of NaN with an error status

</details>

**C implementation:** [mpdecimal.c:1086](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1086)

Source: [mpdecimal.c:1084](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1084) · [mpdecimal.h.in:393](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-393) · [LMX adapter: number.lm2:10355](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10355) · [mpdecimal.h.in:394](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-394) · [LMX adapter: number.lm2:10355](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10355) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:10355](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10355)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_449b5b3db138e472"></a>
## `mpd_setminalloc`

Set guaranteed minimum number of coefficient words. The function may be used once at program start. Setting MPD_MINALLOC to out-of-bounds values is a catastrophic error, so in that case the function exits rather than relying on the user to check a return value.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `mpd_ssize_t` | Minimum coefficient allocation measured in mpd_uint_t words. † |

```c
void mpd_setminalloc ( mpd_ssize_t n )
```

**Native result:** `void`.

**Call shape [`mpd_setminalloc`](../number.lm2#L10715):**

```lm2
number\decimal\mpdecimal\setminalloc(input_n)
```

**C implementation:** [context.c:50](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=en#line-50)

Source: [context.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=en#line-45) · [mpdecimal.h.in:268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-268) · [LMX adapter: number.lm2:10708](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10708)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_73e9658e26b13252"></a>
## `mpd_setspecial`

set a special with sign and type

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `sign` | `uint8_t` | Sign bit to apply to the decimal value. † |
| `type` | `uint8_t` | Special-value category such as infinity or NaN. † |

```c
void mpd_setspecial ( mpd_t * result , uint8_t sign , uint8_t type )
```

**Native result:** `void`.

**Call shape [`mpd_setspecial`](../number.lm2#L10479):**

```lm2
number\decimal\mpdecimal\setspecial(input_result input_sign input_type)
```

<details>
<summary>Details from the library documentation</summary>

Set a special number from a triple

</details>

**C implementation:** [mpdecimal.c:1076](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1076)

Source: [mpdecimal.c:1074](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1074) · [mpdecimal.h.in:395](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-395) · [LMX adapter: number.lm2:10470](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10470) · [mpdecimal.h.in:396](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-396) · [LMX adapter: number.lm2:10470](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10470) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:10470](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10470)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_ff500135bebfbb6d"></a>
## `mpd_sh_alloc`

struct hack malloc with overflow checking

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `struct_size` | `mpd_size_t` | Additional leading structure storage, in bytes, allocated with the element array. † |
| `nmemb` | `mpd_size_t` | Number of allocation elements. † |
| `size` | `mpd_size_t` | Size of each allocation element in bytes. † |

**LMX result type:** `@`.

```c
void * mpd_sh_alloc ( mpd_size_t struct_size , mpd_size_t nmemb , mpd_size_t size )
```

**Native result:** `void *`.

**Call shape [`mpd_sh_alloc`](../number.lm2#L10659):**

```lm2
number\decimal\mpdecimal\sh_alloc(input_struct_size input_nmemb input_size)
```

**C implementation:** [mpalloc.c:131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpalloc.c&lang=en#line-131)

Source: [mpalloc.c:129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpalloc.c&lang=en#line-129) · [mpdecimal.h.in:783](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-783) · [LMX adapter: number.lm2:10651](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10651)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_ebbd3b7c86b18cb7"></a>
## `mpd_shift`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving the coefficient of a shifted by b decimal digits. The stored numeric value is replaced by the result. |
| `a` | `const: @mpd_t` | [in] Decimal value whose coefficient is shifted. |
| `b` | `const: @mpd_t` | [in] Signed decimal-digit shift count, represented as an integer with exponent zero; positive shifts left and negative shifts right. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_shift ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_shift`](../number.lm2#L9671):**

```lm2
number\decimal\mpdecimal\shift(input_result input_a input_b input_ctx)
```

**C implementation:** [mpsignal.c:441](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-441)

Source: [mpdecimal.h.in:595](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-595) · [LMX adapter: number.lm2:9517](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9517) · [mpsignal.c:441](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-441) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:9517](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9517)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_73d0eed52429178c"></a>
## `mpd_shiftl`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `a` | `const: @mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `n` | `mpd_ssize_t` | Number of decimal coefficient digits to shift left or right. † |
| `ctx` | `@mpd_context_t` | Decimal arithmetic context: precision, exponent limits, rounding mode, traps and status flags. |

```c
void mpd_shiftl ( mpd_t * result , const mpd_t * a , mpd_ssize_t n , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_shiftl`](../number.lm2#L8539):**

```lm2
number\decimal\mpdecimal\shiftl(input_result input_a input_n input_ctx)
```

**C implementation:** [mpsignal.c:414](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-414)

Source: [mpdecimal.h.in:592](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-592) · [LMX adapter: number.lm2:8526](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8526) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:8526](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8526) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-203) · [LMX adapter: number.lm2:8526](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8526)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_955eea628b7a2a13"></a>
## `mpd_shiftn`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `a` | `const: @mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `n` | `mpd_ssize_t` | Signed decimal digit shift; the sign selects left versus right. † |
| `ctx` | `@mpd_context_t` | Decimal arithmetic context: precision, exponent limits, rounding mode, traps and status flags. |

```c
void mpd_shiftn ( mpd_t * result , const mpd_t * a , mpd_ssize_t n , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_shiftn`](../number.lm2#L8550):**

```lm2
number\decimal\mpdecimal\shiftn(input_result input_a input_n input_ctx)
```

**C implementation:** [mpsignal.c:433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-433)

Source: [mpdecimal.h.in:594](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-594) · [LMX adapter: number.lm2:8526](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8526) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:8526](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8526) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-203) · [LMX adapter: number.lm2:8526](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8526)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_8af0624450a22123"></a>
## `mpd_shiftr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `a` | `const: @mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `n` | `mpd_ssize_t` | Number of decimal coefficient digits to shift left or right. † |
| `ctx` | `@mpd_context_t` | Decimal arithmetic context: precision, exponent limits, rounding mode, traps and status flags. |

**LMX result type:** `mpd_uint_t`.

```c
mpd_uint_t mpd_shiftr ( mpd_t * result , const mpd_t * a , mpd_ssize_t n , mpd_context_t * ctx )
```

**Native result:** `mpd_uint_t`.

**Call shape [`mpd_shiftr`](../number.lm2#L8522):**

```lm2
number\decimal\mpdecimal\shiftr(input_result input_a input_n input_ctx)
```

**C implementation:** [mpsignal.c:422](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-422)

Source: [mpdecimal.h.in:593](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-593) · [LMX adapter: number.lm2:8508](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8508) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:8508](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8508) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-203) · [LMX adapter: number.lm2:8508](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8508)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_d34a5e3ddeed4266"></a>
## `mpd_sign`

0 if dec is positive, 1 if dec is negative

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `const: @mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |

**LMX result type:** `uint8_t`.

```c
uint8_t mpd_sign ( const mpd_t * dec )
```

**Native result:** `uint8_t`.

**Call shape [`mpd_sign`](../number.lm2#L11158):**

```lm2
number\decimal\mpdecimal\sign(input_dec)
```

**C implementation:** [mpdecimal.c:384](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-384)

Source: [mpdecimal.c:382](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-382) · [mpdecimal.h.in:715](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-715) · [LMX adapter: number.lm2:11151](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-11151) · [mpdecimal.h.in:716](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-716) · [LMX adapter: number.lm2:11151](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-11151) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:11151](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-11151)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_6b30829bfd70e2c6"></a>
## `mpd_signcpy`

copy sign from another decimal

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `a` | `const: @mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |

```c
void mpd_signcpy ( mpd_t * result , const mpd_t * a )
```

**Native result:** `void`.

**Call shape [`mpd_signcpy`](../number.lm2#L8084):**

```lm2
number\decimal\mpdecimal\signcpy(input_result input_a)
```

<details>
<summary>Details from the library documentation</summary>

Copy sign from another decimal

</details>

**C implementation:** [mpdecimal.c:632](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-632)

Source: [mpdecimal.c:630](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-630) · [mpdecimal.h.in:736](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-736) · [LMX adapter: number.lm2:8066](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8066) · [mpdecimal.h.in:737](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-737) · [LMX adapter: number.lm2:8066](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8066) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:8066](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8066)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_ec944a3a3d0217e0"></a>
## `mpd_sizeinbase`

Space needed to represent an integer mpd_t in base 'base'.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `base` | `uint32_t` | Radix used for the external unsigned-digit representation. † |

**LMX result type:** `size_t`.

```c
size_t mpd_sizeinbase ( const mpd_t * a , uint32_t base )
```

**Native result:** `size_t`.

**Call shape [`mpd_sizeinbase`](../number.lm2#L7403):**

```lm2
number\decimal\mpdecimal\sizeinbase(input_a input_base)
```

**C implementation:** [mpdecimal.c:8225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-8225)

Source: [mpdecimal.c:8223](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-8223) · [mpdecimal.h.in:533](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-533) · [LMX adapter: number.lm2:7394](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7394) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:7394](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7394)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_2f8fb6fa09f49f91"></a>
## `mpd_snprint_flags`

print conditions to buffer, separated by spaces

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@char` | Destination buffer for the textual list of decimal condition names. † |
| `nmemb` | `int` | Capacity of the status-description destination buffer in characters. † |
| `flags` | `uint32_t` | Condition-bit mask whose enabled names are formatted. † |

**LMX result type:** `int`.

```c
int mpd_snprint_flags ( char * dest , int nmemb , uint32_t flags )
```

**Native result:** `int`.

**Call shape [`mpd_snprint_flags`](../number.lm2#L7023):**

```lm2
number\decimal\mpdecimal\snprint_flags(input_dest input_nmemb input_flags)
```

**C implementation:** [io.c:1478](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=en#line-1478)

Source: [io.c:1476](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=en#line-1476) · [mpdecimal.h.in:381](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-381) · [LMX adapter: number.lm2:7013](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7013)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_d37617e3865b5ae4"></a>
## `mpd_sqrt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving the square root of a. The stored numeric value is replaced by the result. |
| `a` | `const: @mpd_t` | [in] Decimal input used to compute the square root of a. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_sqrt ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_sqrt`](../number.lm2#L9944):**

```lm2
number\decimal\mpdecimal\sqrt(input_result input_a input_ctx)
```

**C implementation:** [mpsignal.c:953](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-953)

Source: [mpdecimal.h.in:648](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-648) · [LMX adapter: number.lm2:9750](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9750) · [mpsignal.c:953](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-953) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:9750](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9750)

**Further reading:** [DevDocs: sqrt (related C operation)](https://devdocs.io/c/numeric/math/sqrt) · [Wikipedia: Nth root](https://en.wikipedia.org/wiki/Nth_root) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_99e68c4ab8f4d054"></a>
## `mpd_sset_i32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Static decimal destination with existing coefficient storage for at least two mpd_uint_t words, receiving the supplied native integer as a decimal value. This setter uses the supplied storage directly. |
| `a` | `int32_t` | [in] Native integer value to store in the decimal destination. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_sset_i32 ( mpd_t * result , int32_t a , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_sset_i32`](../number.lm2#L7746):**

```lm2
number\decimal\mpdecimal\sset_i32(input_result input_a input_ctx)
```

**C implementation:** [mpsignal.c:143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-143)

Source: [mpdecimal.h.in:561](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-561) · [LMX adapter: number.lm2:7726](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7726) · [mpsignal.c:143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-143) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:7726](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7726)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_43d6f20a463f848f"></a>
## `mpd_sset_i64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Static decimal destination with existing coefficient storage for at least two mpd_uint_t words, receiving the supplied native integer as a decimal value. This setter uses the supplied storage directly. |
| `a` | `int64_t` | [in] Native integer value to store in the decimal destination. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_sset_i64 ( mpd_t * result , int64_t a , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_sset_i64`](../number.lm2#L7803):**

```lm2
number\decimal\mpdecimal\sset_i64(input_result input_a input_ctx)
```

**C implementation:** [mpsignal.c:152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-152)

Source: [mpdecimal.h.in:669](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-669) · [LMX adapter: number.lm2:7783](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7783) · [mpsignal.c:152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-152) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:7783](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7783)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_3d124cfe6ed39ab2"></a>
## `mpd_sset_ssize`

set static mpd from signed integer

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Static decimal destination with existing coefficient storage for at least two mpd_uint_t words, receiving the supplied native integer as a decimal value. This setter uses the supplied storage directly. |
| `a` | `mpd_ssize_t` | [in] Native integer value to store in the decimal destination. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_sset_ssize ( mpd_t * result , mpd_ssize_t a , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_sset_ssize`](../number.lm2#L7893):**

```lm2
number\decimal\mpdecimal\sset_ssize(input_result input_a input_ctx)
```

**C implementation:** [mpsignal.c:135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-135)

Source: [mpsignal.c:133](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-133) · [mpdecimal.h.in:560](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-560) · [LMX adapter: number.lm2:7871](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7871) · [mpsignal.c:135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-135) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:7871](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7871)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_db361987e08c9cc8"></a>
## `mpd_sset_u32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Static decimal destination with existing coefficient storage for at least two mpd_uint_t words, receiving the supplied native integer as a decimal value. This setter uses the supplied storage directly. |
| `a` | `uint32_t` | [in] Native integer value to store in the decimal destination. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_sset_u32 ( mpd_t * result , uint32_t a , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_sset_u32`](../number.lm2#L10350):**

```lm2
number\decimal\mpdecimal\sset_u32(input_result input_a input_ctx)
```

**C implementation:** [mpsignal.c:170](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-170)

Source: [mpdecimal.h.in:563](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-563) · [LMX adapter: number.lm2:10330](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10330) · [mpsignal.c:170](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-170) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:10330](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10330)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_03cd21ef3f5b8a7f"></a>
## `mpd_sset_u64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Static decimal destination with existing coefficient storage for at least two mpd_uint_t words, receiving the supplied native integer as a decimal value. This setter uses the supplied storage directly. |
| `a` | `uint64_t` | [in] Native integer value to store in the decimal destination. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_sset_u64 ( mpd_t * result , uint64_t a , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_sset_u64`](../number.lm2#L10424):**

```lm2
number\decimal\mpdecimal\sset_u64(input_result input_a input_ctx)
```

**C implementation:** [mpsignal.c:179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-179)

Source: [mpdecimal.h.in:670](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-670) · [LMX adapter: number.lm2:10404](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10404) · [mpsignal.c:179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-179) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:10404](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10404)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_c380eb506f2570ac"></a>
## `mpd_sset_uint`

set static mpd from unsigned integer

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Static decimal destination with existing coefficient storage for at least two mpd_uint_t words, receiving the supplied native integer as a decimal value. This setter uses the supplied storage directly. |
| `a` | `mpd_uint_t` | [in] Native integer value to store in the decimal destination. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_sset_uint ( mpd_t * result , mpd_uint_t a , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_sset_uint`](../number.lm2#L8019):**

```lm2
number\decimal\mpdecimal\sset_uint(input_result input_a input_ctx)
```

**C implementation:** [mpsignal.c:162](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-162)

Source: [mpsignal.c:160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-160) · [mpdecimal.h.in:562](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-562) · [LMX adapter: number.lm2:7997](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7997) · [mpsignal.c:162](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-162) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:7997](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7997)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_17e994e2adea7842"></a>
## `mpd_sub`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination whose value is replaced with a - b, rounded according to ctx. Supply decimal storage such as an object returned by mpd_qnew or mpd_new; its previous numeric value is not an operand. |
| `a` | `const: @mpd_t` | [in] Decimal minuend: the value from which b is subtracted. |
| `b` | `const: @mpd_t` | [in] Decimal subtrahend: the value subtracted from a. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic settings for precision, exponent limits, rounding and clamp. The operation also ORs its condition flags into ctx.status and invokes the trap handler for conditions selected by ctx.traps. |

```c
void mpd_sub ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_sub`](../number.lm2#L9683):**

```lm2
number\decimal\mpdecimal\sub(input_result input_a input_b input_ctx)
```

**C implementation:** [mpsignal.c:503](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-503)

Source: [mpdecimal.h.in:606](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-606) · [LMX adapter: number.lm2:9517](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9517) · [mpsignal.c:502](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-502) · [mpdecimal.h.in:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-203) · [LMX adapter: number.lm2:9517](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9517) · [context.c:277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=en#line-277) · [mpalloc.c:180](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpalloc.c&lang=en#line-180)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_6c7b4439dea41840"></a>
## `mpd_sub_i32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a - b. The stored numeric value is replaced by the result. |
| `a` | `const: @mpd_t` | [in] Minuend: value from which b is subtracted. |
| `b` | `int32_t` | [in] Subtrahend: value subtracted from a. This entry point receives b as a native integer and converts it to decimal for the arithmetic. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_sub_i32 ( mpd_t * result , const mpd_t * a , int32_t b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_sub_i32`](../number.lm2#L8198):**

```lm2
number\decimal\mpdecimal\sub_i32(input_result input_a input_b input_ctx)
```

**C implementation:** [mpsignal.c:571](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-571)

Source: [mpdecimal.h.in:608](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-608) · [LMX adapter: number.lm2:8152](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8152) · [mpsignal.c:571](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-571) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:8152](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8152)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_cf648ea1e37d78bf"></a>
## `mpd_sub_i64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a - b. The stored numeric value is replaced by the result. |
| `a` | `const: @mpd_t` | [in] Minuend: value from which b is subtracted. |
| `b` | `int64_t` | [in] Subtrahend: value subtracted from a. This entry point receives b as a native integer and converts it to decimal for the arithmetic. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_sub_i64 ( mpd_t * result , const mpd_t * a , int64_t b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_sub_i64`](../number.lm2#L8313):**

```lm2
number\decimal\mpdecimal\sub_i64(input_result input_a input_b input_ctx)
```

**C implementation:** [mpsignal.c:580](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-580)

Source: [mpdecimal.h.in:653](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-653) · [LMX adapter: number.lm2:8267](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8267) · [mpsignal.c:580](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-580) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:8267](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8267)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_48eeae7501a0b7f7"></a>
## `mpd_sub_ssize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a - b. The stored numeric value is replaced by the result. |
| `a` | `const: @mpd_t` | [in] Minuend: value from which b is subtracted. |
| `b` | `mpd_ssize_t` | [in] Subtrahend: value subtracted from a. This entry point receives b as a native integer and converts it to decimal for the arithmetic. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_sub_ssize ( mpd_t * result , const mpd_t * a , mpd_ssize_t b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_sub_ssize`](../number.lm2#L8487):**

```lm2
number\decimal\mpdecimal\sub_ssize(input_result input_a input_b input_ctx)
```

**C implementation:** [mpsignal.c:563](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-563)

Source: [mpdecimal.h.in:607](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-607) · [LMX adapter: number.lm2:8441](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8441) · [mpsignal.c:563](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-563) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:8441](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8441)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_f208c54809865e57"></a>
## `mpd_sub_u32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a - b. The stored numeric value is replaced by the result. |
| `a` | `const: @mpd_t` | [in] Minuend: value from which b is subtracted. |
| `b` | `uint32_t` | [in] Subtrahend: value subtracted from a. This entry point receives b as a native integer and converts it to decimal for the arithmetic. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_sub_u32 ( mpd_t * result , const mpd_t * a , uint32_t b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_sub_u32`](../number.lm2#L10104):**

```lm2
number\decimal\mpdecimal\sub_u32(input_result input_a input_b input_ctx)
```

**C implementation:** [mpsignal.c:597](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-597)

Source: [mpdecimal.h.in:610](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-610) · [LMX adapter: number.lm2:10058](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10058) · [mpsignal.c:597](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-597) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:10058](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10058)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_11a7b35a18b2263b"></a>
## `mpd_sub_u64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a - b. The stored numeric value is replaced by the result. |
| `a` | `const: @mpd_t` | [in] Minuend: value from which b is subtracted. |
| `b` | `uint64_t` | [in] Subtrahend: value subtracted from a. This entry point receives b as a native integer and converts it to decimal for the arithmetic. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_sub_u64 ( mpd_t * result , const mpd_t * a , uint64_t b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_sub_u64`](../number.lm2#L10219):**

```lm2
number\decimal\mpdecimal\sub_u64(input_result input_a input_b input_ctx)
```

**C implementation:** [mpsignal.c:606](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-606)

Source: [mpdecimal.h.in:654](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-654) · [LMX adapter: number.lm2:10173](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10173) · [mpsignal.c:606](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-606) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:10173](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10173)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_7aedc756f877e822"></a>
## `mpd_sub_uint`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a - b. The stored numeric value is replaced by the result. |
| `a` | `const: @mpd_t` | [in] Minuend: value from which b is subtracted. |
| `b` | `mpd_uint_t` | [in] Subtrahend: value subtracted from a. This entry point receives b as a native integer and converts it to decimal for the arithmetic. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_sub_uint ( mpd_t * result , const mpd_t * a , mpd_uint_t b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_sub_uint`](../number.lm2#L8707):**

```lm2
number\decimal\mpdecimal\sub_uint(input_result input_a input_b input_ctx)
```

**C implementation:** [mpsignal.c:589](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-589)

Source: [mpdecimal.h.in:609](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-609) · [LMX adapter: number.lm2:8661](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8661) · [mpsignal.c:589](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-589) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:8661](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-8661)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_be3b64fd80f351ac"></a>
## `mpd_to_eng`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `const: @mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `fmt` | `int` | Nonzero selects uppercase letters in the formatted number; zero selects lowercase. † |

**LMX result type:** `@char`.

```c
char * mpd_to_eng ( const mpd_t * dec , int fmt )
```

**Native result:** `char *`.

**Call shape [`mpd_to_eng`](../number.lm2#L7105):**

```lm2
number\decimal\mpdecimal\to_eng(input_dec input_fmt)
```

**C implementation:** [io.c:660](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=en#line-660)

Source: [mpdecimal.h.in:369](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-369) · [LMX adapter: number.lm2:7097](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7097) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:7097](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7097)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Scientific notation](https://en.wikipedia.org/wiki/Scientific_notation) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_27bc65fbb08e2ac4"></a>
## `mpd_to_eng_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `res` | `@@char` | Destination for the pointer to the generated numeric string. † |
| `dec` | `const: @mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `fmt` | `int` | Nonzero selects uppercase letters in the formatted number; zero selects lowercase. † |

**LMX result type:** `mpd_ssize_t`.

```c
mpd_ssize_t mpd_to_eng_size ( char * * res , const mpd_t * dec , int fmt )
```

**Native result:** `mpd_ssize_t`.

**Call shape [`mpd_to_eng_size`](../number.lm2#L10506):**

```lm2
number\decimal\mpdecimal\to_eng_size(input_res input_dec input_fmt)
```

**C implementation:** [io.c:680](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=en#line-680)

Source: [mpdecimal.h.in:371](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-371) · [LMX adapter: number.lm2:10496](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10496) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:10496](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10496)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Scientific notation](https://en.wikipedia.org/wiki/Scientific_notation) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_c66a0b2cee26d33b"></a>
## `mpd_to_sci`

output to a string

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `const: @mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `fmt` | `int` | Nonzero selects uppercase letters in the formatted number; zero selects lowercase. † |

**LMX result type:** `@char`.

```c
char * mpd_to_sci ( const mpd_t * dec , int fmt )
```

**Native result:** `char *`.

**Call shape [`mpd_to_sci`](../number.lm2#L7113):**

```lm2
number\decimal\mpdecimal\to_sci(input_dec input_fmt)
```

**C implementation:** [io.c:649](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=en#line-649)

Source: [mpdecimal.h.in:367](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-367) · [LMX adapter: number.lm2:7097](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7097) · [mpdecimal.h.in:368](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-368) · [LMX adapter: number.lm2:7097](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7097) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:7097](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-7097)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_bb338f5ca9b58195"></a>
## `mpd_to_sci_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `res` | `@@char` | Destination for the pointer to the generated numeric string. † |
| `dec` | `const: @mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `fmt` | `int` | Nonzero selects uppercase letters in the formatted number; zero selects lowercase. † |

**LMX result type:** `mpd_ssize_t`.

```c
mpd_ssize_t mpd_to_sci_size ( char * * res , const mpd_t * dec , int fmt )
```

**Native result:** `mpd_ssize_t`.

**Call shape [`mpd_to_sci_size`](../number.lm2#L10514):**

```lm2
number\decimal\mpdecimal\to_sci_size(input_res input_dec input_fmt)
```

**C implementation:** [io.c:671](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=en#line-671)

Source: [mpdecimal.h.in:370](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-370) · [LMX adapter: number.lm2:10496](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10496) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:10496](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10496)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_d473c0bb2cc674ce"></a>
## `mpd_trail_zeros`

Return number of trailing zeros. No errors are possible.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `const: @mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |

**LMX result type:** `mpd_ssize_t`.

```c
mpd_ssize_t mpd_trail_zeros ( const mpd_t * dec )
```

**Native result:** `mpd_ssize_t`.

**Call shape [`mpd_trail_zeros`](../number.lm2#L11136):**

```lm2
number\decimal\mpdecimal\trail_zeros(input_dec)
```

**C implementation:** [mpdecimal.c:927](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-927)

Source: [mpdecimal.c:925](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-925) · [mpdecimal.h.in:726](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-726) · [LMX adapter: number.lm2:11122](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-11122) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:11122](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-11122)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_3dd4a717653dfa48"></a>
## `mpd_trunc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving the integral part of a truncated toward zero. The stored numeric value is replaced by the result. |
| `a` | `const: @mpd_t` | [in] Decimal input used to compute the integral part of a truncated toward zero. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_trunc ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_trunc`](../number.lm2#L9953):**

```lm2
number\decimal\mpdecimal\trunc(input_result input_a input_ctx)
```

**C implementation:** [mpsignal.c:929](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-929)

Source: [mpdecimal.h.in:645](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-645) · [LMX adapter: number.lm2:9750](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9750) · [mpsignal.c:929](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-929) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:9750](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9750)

**Further reading:** [DevDocs: trunc (related C operation)](https://devdocs.io/c/numeric/math/trunc) · [Wikipedia: Rounding](https://en.wikipedia.org/wiki/Rounding) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_d88161a96035c632"></a>
## `mpd_uint_zero`

Fill destination with zeros

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@mpd_uint_t` | Coefficient-word array to fill with zeros. † |
| `len` | `mpd_size_t` | Number of coefficient words to clear. † |

```c
void mpd_uint_zero ( mpd_uint_t * dest , mpd_size_t len )
```

**Native result:** `void`.

**Call shape [`mpd_uint_zero`](../number.lm2#L10491):**

```lm2
number\decimal\mpdecimal\uint_zero(input_dest input_len)
```

**C implementation:** [mpdecimal.c:452](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-452)

Source: [mpdecimal.c:450](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-450) · [mpdecimal.h.in:790](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-790) · [LMX adapter: number.lm2:10484](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10484)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_3f01da1f9709f10c"></a>
## `mpd_validate_lconv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `spec` | `@mpd_spec_t` | Decimal formatting settings: field width, precision, numeric notation, alignment, sign and digit separators. |

**LMX result type:** `int`.

```c
int mpd_validate_lconv ( mpd_spec_t * spec )
```

**Native result:** `int`.

**Call shape [`mpd_validate_lconv`](../number.lm2#L11220):**

```lm2
number\decimal\mpdecimal\validate_lconv(input_spec)
```

**C implementation:** [io.c:767](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=en#line-767)

Source: [mpdecimal.h.in:372](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-372) · [LMX adapter: number.lm2:11214](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-11214) · [mpdecimal.h.in:354](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-354) · [LMX adapter: number.lm2:11214](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-11214)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_e8ef50354fd09630"></a>
## `mpd_version`

### Arguments

No arguments.

**LMX result type:** `const: @char`.

```c
const char * mpd_version ( void )
```

**Native result:** `const char *`.

**Call shape [`mpd_version`](../number.lm2#L10807):**

```lm2
number\decimal\mpdecimal\version()
```

**C implementation:** [mpdecimal.c:129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-129)

Source: [mpdecimal.h.in:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-76) · [LMX adapter: number.lm2:10802](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10802)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_d105d3542d797f06"></a>
## `mpd_word_digits`

Digits in a word, primarily useful for the most significant word.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `word` | `mpd_uint_t` | Internal coefficient word inspected for parity, extreme decimal digit or decimal digit count. † |

**LMX result type:** `int`.

```c
int mpd_word_digits ( mpd_uint_t word )
```

**Native result:** `int`.

**Call shape [`mpd_word_digits`](../number.lm2#L10798):**

```lm2
number\decimal\mpdecimal\word_digits(input_word)
```

**C implementation — source variants:** [mpdecimal.c:142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-142) · [mpdecimal.c:179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-179)

Source: [mpdecimal.c:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-140) · [mpdecimal.h.in:682](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-682) · [LMX adapter: number.lm2:10784](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-10784)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_89c6527768ba62f2"></a>
## `mpd_xor`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving the digitwise logical XOR of a and b. The stored numeric value is replaced by the result. |
| `a` | `const: @mpd_t` | [in] First logical decimal operand: nonnegative, exponent zero, and coefficient digits 0 or 1. |
| `b` | `const: @mpd_t` | [in] Second logical decimal operand: nonnegative, exponent zero, and coefficient digits 0 or 1. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_xor ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_xor`](../number.lm2#L9695):**

```lm2
number\decimal\mpdecimal\xor(input_result input_a input_b input_ctx)
```

**C implementation:** [mpsignal.c:449](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-449)

Source: [mpdecimal.h.in:596](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-596) · [LMX adapter: number.lm2:9517](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9517) · [mpsignal.c:449](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-449) · [mpdecimal.h.in:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-1) · [LMX adapter: number.lm2:9517](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-9517)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_535f4954735a01ca"></a>
## `mpd_zerocoeff`

set coefficient to zero or all nines

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |

```c
void mpd_zerocoeff ( mpd_t * result )
```

**Native result:** `void`.

**Call shape [`mpd_zerocoeff`](../number.lm2#L11341):**

```lm2
number\decimal\mpdecimal\zerocoeff(input_result)
```

<details>
<summary>Details from the library documentation</summary>

Set coefficient to zero

</details>

**C implementation:** [mpdecimal.c:776](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-776)

Source: [mpdecimal.c:774](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-774) · [mpdecimal.h.in:397](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-397) · [LMX adapter: number.lm2:11235](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-11235) · [mpdecimal.h.in:398](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-398) · [LMX adapter: number.lm2:11235](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-11235) · [mpdecimal.h.in:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=en#line-300) · [LMX adapter: number.lm2:11235](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-11235)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)
