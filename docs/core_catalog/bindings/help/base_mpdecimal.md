# base:mpdecimal — method reference

Pinned source version: `4.0.1`. License: BSD-2-Clause.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a reviewed interpretation from the argument name, type and function context; supporting sources appear with the function.

<a id="method-capi_54c0703bc5f4dc8d"></a>
## `mpd_abs`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving the absolute value of a. The stored numeric value is replaced by the result. |
| `a` | `@const_mpd_t` | [in] Decimal input used to compute the absolute value of a. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_abs ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_abs`](../number.lm2#L9569):**

```lm2
number\decimal\mpdecimal\abs(input_result input_a input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpsignal.c:457](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-457)

Source: [mpdecimal.h.in:597](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L597) · [mpsignal.c:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L457) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_d83777c31763d2b4"></a>
## `mpd_abs_uint`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_mpd_t` | [in] Decimal value whose absolute magnitude is converted to the returned unsigned native integer; the sign is ignored. Nonintegral, special or out-of-range values report an invalid-operation condition. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

**LMX result type:** `mpd_uint_t`.

```c
mpd_uint_t mpd_abs_uint ( const mpd_t * a , mpd_context_t * ctx )
```

**Native result:** `mpd_uint_t`.

**Call shape [`mpd_abs_uint`](../number.lm2#L7140):**

```lm2
number\decimal\mpdecimal\abs_uint(input_a input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpsignal.c:289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-289)

Source: [mpdecimal.h.in:574](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L574) · [mpsignal.c:289](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L289) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_d87a24f4dd762bd7"></a>
## `mpd_add`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination whose value is replaced with a + b, rounded according to ctx. Supply decimal storage such as an object returned by mpd_qnew or mpd_new; its previous numeric value is not an operand. |
| `a` | `@const_mpd_t` | [in] First decimal addend. |
| `b` | `@const_mpd_t` | [in] Second decimal addend. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic settings for precision, exponent limits, rounding and clamp. The operation also ORs its condition flags into ctx.status and invokes the trap handler for conditions selected by ctx.traps. |

```c
void mpd_add ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_add`](../number.lm2#L9342):**

```lm2
number\decimal\mpdecimal\add(input_result input_a input_b input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpsignal.c:495](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-495)

Source: [mpdecimal.h.in:601](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L601) · [mpsignal.c:494](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L494) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203) · [context.c:277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/context.c#L277) · [mpalloc.c:180](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpalloc.c#L180)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_68ad8e1a4e9c673c"></a>
## `mpd_add_i32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a + b. The stored numeric value is replaced by the result. |
| `a` | `@const_mpd_t` | [in] First addend. |
| `b` | `int32_t` | [in] Second addend. This entry point receives b as a native integer and converts it to decimal for the arithmetic. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_add_i32 ( mpd_t * result , const mpd_t * a , int32_t b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_add_i32`](../number.lm2#L8003):**

```lm2
number\decimal\mpdecimal\add_i32(input_result input_a input_b input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpsignal.c:519](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-519)

Source: [mpdecimal.h.in:603](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L603) · [mpsignal.c:519](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L519) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_ff35a1f3c059c417"></a>
## `mpd_add_i64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a + b. The stored numeric value is replaced by the result. |
| `a` | `@const_mpd_t` | [in] First addend. |
| `b` | `int64_t` | [in] Second addend. This entry point receives b as a native integer and converts it to decimal for the arithmetic. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_add_i64 ( mpd_t * result , const mpd_t * a , int64_t b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_add_i64`](../number.lm2#L8118):**

```lm2
number\decimal\mpdecimal\add_i64(input_result input_a input_b input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpsignal.c:528](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-528)

Source: [mpdecimal.h.in:651](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L651) · [mpsignal.c:528](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L528) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_5ab9787ad4aaa6f6"></a>
## `mpd_add_ssize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a + b. The stored numeric value is replaced by the result. |
| `a` | `@const_mpd_t` | [in] First addend. |
| `b` | `mpd_ssize_t` | [in] Second addend. This entry point receives b as a native integer and converts it to decimal for the arithmetic. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_add_ssize ( mpd_t * result , const mpd_t * a , mpd_ssize_t b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_add_ssize`](../number.lm2#L8289):**

```lm2
number\decimal\mpdecimal\add_ssize(input_result input_a input_b input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpsignal.c:511](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-511)

Source: [mpdecimal.h.in:602](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L602) · [mpsignal.c:511](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L511) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_934ac655faad512b"></a>
## `mpd_add_u32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a + b. The stored numeric value is replaced by the result. |
| `a` | `@const_mpd_t` | [in] First addend. |
| `b` | `uint32_t` | [in] Second addend. This entry point receives b as a native integer and converts it to decimal for the arithmetic. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_add_u32 ( mpd_t * result , const mpd_t * a , uint32_t b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_add_u32`](../number.lm2#L9878):**

```lm2
number\decimal\mpdecimal\add_u32(input_result input_a input_b input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpsignal.c:545](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-545)

Source: [mpdecimal.h.in:605](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L605) · [mpsignal.c:545](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L545) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_d6030886b3dd0a2d"></a>
## `mpd_add_u64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a + b. The stored numeric value is replaced by the result. |
| `a` | `@const_mpd_t` | [in] First addend. |
| `b` | `uint64_t` | [in] Second addend. This entry point receives b as a native integer and converts it to decimal for the arithmetic. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_add_u64 ( mpd_t * result , const mpd_t * a , uint64_t b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_add_u64`](../number.lm2#L9993):**

```lm2
number\decimal\mpdecimal\add_u64(input_result input_a input_b input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpsignal.c:554](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-554)

Source: [mpdecimal.h.in:652](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L652) · [mpsignal.c:554](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L554) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_47dc88f2ac17b13d"></a>
## `mpd_add_uint`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a + b. The stored numeric value is replaced by the result. |
| `a` | `@const_mpd_t` | [in] First addend. |
| `b` | `mpd_uint_t` | [in] Second addend. This entry point receives b as a native integer and converts it to decimal for the arithmetic. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_add_uint ( mpd_t * result , const mpd_t * a , mpd_uint_t b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_add_uint`](../number.lm2#L8497):**

```lm2
number\decimal\mpdecimal\add_uint(input_result input_a input_b input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpsignal.c:537](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-537)

Source: [mpdecimal.h.in:604](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L604) · [mpsignal.c:537](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L537) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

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

**Call shape [`mpd_addstatus_raise`](../number.lm2#L7390):**

```lm2
number\decimal\mpdecimal\addstatus_raise(input_ctx input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [context.c:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=en#line-278)

Source: [mpdecimal.h.in:293](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L293) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_5115331037ec5e03"></a>
## `mpd_adjexp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `@const_mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |

**LMX result type:** `mpd_ssize_t`.

```c
mpd_ssize_t mpd_adjexp ( const mpd_t * dec )
```

Adjusted exponent

**Native result:** `mpd_ssize_t`.

**Call shape [`mpd_adjexp`](../number.lm2#L10871):**

```lm2
number\decimal\mpdecimal\adjexp(input_dec)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-201)

Source: [mpdecimal.c:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L199) · [mpdecimal.h.in:678](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L678) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_5b44749eaae8e04f"></a>
## `mpd_alloc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `nmemb` | `mpd_size_t` | Number of allocation elements. † |
| `size` | `mpd_size_t` | Size of each allocation element in bytes. † |

**LMX result type:** `@`.

```c
void * mpd_alloc ( mpd_size_t nmemb , mpd_size_t size )
```

malloc with overflow checking

**Native result:** `void *`.

**Call shape [`mpd_alloc`](../number.lm2#L10425):**

```lm2
number\decimal\mpdecimal\alloc(input_nmemb input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpalloc.c:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpalloc.c&lang=en#line-81)

Source: [mpalloc.c:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpalloc.c#L79) · [mpdecimal.h.in:780](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L780)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_76fc50d7bdb2d43c"></a>
## `mpd_and`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving the digitwise logical AND of a and b. The stored numeric value is replaced by the result. |
| `a` | `@const_mpd_t` | [in] First logical decimal operand: nonnegative, exponent zero, and coefficient digits 0 or 1. |
| `b` | `@const_mpd_t` | [in] Second logical decimal operand: nonnegative, exponent zero, and coefficient digits 0 or 1. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_and ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_and`](../number.lm2#L9354):**

```lm2
number\decimal\mpdecimal\and(input_result input_a input_b input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpsignal.c:324](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-324)

Source: [mpdecimal.h.in:581](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L581) · [mpsignal.c:324](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L324) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_2be2cd5f09d47060"></a>
## `mpd_arith_sign`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `@const_mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |

**LMX result type:** `int`.

```c
int mpd_arith_sign ( const mpd_t * dec )
```

1 if dec is positive, -1 if dec is negative

**Native result:** `int`.

**Call shape [`mpd_arith_sign`](../number.lm2#L10729):**

```lm2
number\decimal\mpdecimal\arith_sign(input_dec)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:391](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-391)

Source: [mpdecimal.c:389](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L389) · [mpdecimal.h.in:717](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L717) · [mpdecimal.h.in:718](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L718) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_a40066e5124980e8"></a>
## `mpd_as_uint128_triple`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |

**LMX result type:** `mpd_uint128_triple_t`.

```c
mpd_uint128_triple_t mpd_as_uint128_triple ( const mpd_t * a )
```

**Native result:** `mpd_uint128_triple_t`.

**Call shape [`mpd_as_uint128_triple`](../number.lm2#L10683):**

```lm2
number\decimal\mpdecimal\as_uint128_triple(input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:9140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-9140)

Source: [mpdecimal.h.in:346](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L346) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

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

**Call shape [`mpd_basiccontext`](../number.lm2#L10935):**

```lm2
number\decimal\mpdecimal\basiccontext(input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [context.c:114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=en#line-114)

Source: [mpdecimal.h.in:273](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L273) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_c6b7d5595383d43f"></a>
## `mpd_calloc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `nmemb` | `mpd_size_t` | Number of allocation elements. † |
| `size` | `mpd_size_t` | Size of each allocation element in bytes. † |

**LMX result type:** `@`.

```c
void * mpd_calloc ( mpd_size_t nmemb , mpd_size_t size )
```

calloc with overflow checking

**Native result:** `void *`.

**Call shape [`mpd_calloc`](../number.lm2#L10432):**

```lm2
number\decimal\mpdecimal\calloc(input_nmemb input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpalloc.c:95](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpalloc.c&lang=en#line-95)

Source: [mpalloc.c:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpalloc.c#L93) · [mpdecimal.h.in:781](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L781)

**Further reading:** [DevDocs: calloc (related C operation)](https://devdocs.io/c/memory/calloc) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_bedc06eac1fdc8ca"></a>
## `mpd_callocfunc_em`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `nmemb` | `size_t` | Number of allocation elements. † |
| `size` | `size_t` | Size of each allocation element in bytes. † |

**LMX result type:** `@`.

```c
void * mpd_callocfunc_em ( size_t nmemb , size_t size )
```

emulate calloc if it is not available

**Native result:** `void *`.

**Call shape [`mpd_callocfunc_em`](../number.lm2#L11076):**

```lm2
number\decimal\mpdecimal\callocfunc_em(input_nmemb input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpalloc.c:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpalloc.c&lang=en#line-56)

Source: [mpalloc.c:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpalloc.c#L54) · [mpdecimal.h.in:778](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L778)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_0f5a5ffbe62022d2"></a>
## `mpd_canonical`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `a` | `@const_mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `ctx` | `@mpd_context_t` | Decimal arithmetic context: precision, exponent limits, rounding mode, traps and status flags. |

```c
void mpd_canonical ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_canonical`](../number.lm2#L9577):**

```lm2
number\decimal\mpdecimal\canonical(input_result input_a input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpsignal.c:341](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-341)

Source: [mpdecimal.h.in:583](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L583) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_1f59d9a8652c9d20"></a>
## `mpd_ceil`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving the least integral value not less than a. The stored numeric value is replaced by the result. |
| `a` | `@const_mpd_t` | [in] Decimal input used to compute the least integral value not less than a. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_ceil ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_ceil`](../number.lm2#L9586):**

```lm2
number\decimal\mpdecimal\ceil(input_result input_a input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpsignal.c:945](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-945)

Source: [mpdecimal.h.in:647](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L647) · [mpsignal.c:945](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L945) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: ceil (related C operation)](https://devdocs.io/c/numeric/math/ceil) · [Wikipedia: Rounding](https://en.wikipedia.org/wiki/Rounding) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_fc7cb7e461644a1c"></a>
## `mpd_check_nan`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `a` | `@const_mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `ctx` | `@mpd_context_t` | Decimal arithmetic context: precision, exponent limits, rounding mode, traps and status flags. |

**LMX result type:** `int`.

```c
int mpd_check_nan ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Native result:** `int`.

**Call shape [`mpd_check_nan`](../number.lm2#L9555):**

```lm2
number\decimal\mpdecimal\check_nan(input_result input_a input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpsignal.c:96](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-96)

Source: [mpdecimal.h.in:556](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L556) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_238596d59f321874"></a>
## `mpd_check_nans`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `a` | `@const_mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `b` | `@const_mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `ctx` | `@mpd_context_t` | Decimal arithmetic context: precision, exponent limits, rounding mode, traps and status flags. |

**LMX result type:** `int`.

```c
int mpd_check_nans ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Native result:** `int`.

**Call shape [`mpd_check_nans`](../number.lm2#L9306):**

```lm2
number\decimal\mpdecimal\check_nans(input_result input_a input_b input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpsignal.c:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-107)

Source: [mpdecimal.h.in:557](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L557) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_210e99190114787b"></a>
## `mpd_class`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `ctx` | `@const_mpd_context_t` | Decimal arithmetic context: precision, exponent limits, rounding mode, traps and status flags. |

**LMX result type:** `const_char_ptr`.

```c
const char * mpd_class ( const mpd_t * a , const mpd_context_t * ctx )
```

Class of an operand. Returns a pointer to the constant name.

**Native result:** `const char *`.

**Call shape [`mpd_class`](../number.lm2#L7014):**

```lm2
number\decimal\mpdecimal\class(input_a input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:2770](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2770)

Source: [mpdecimal.c:2768](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L2768) · [mpdecimal.h.in:436](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L436) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_3ab4989bee4c367e"></a>
## `mpd_clear_flags`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |

```c
void mpd_clear_flags ( mpd_t * result )
```

Clear flags, preserving memory attributes.

**Native result:** `void`.

**Call shape [`mpd_clear_flags`](../number.lm2#L10977):**

```lm2
number\decimal\mpdecimal\clear_flags(input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:725](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-725)

Source: [mpdecimal.c:723](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L723) · [mpdecimal.h.in:749](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L749) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_f8f815a30849e2a4"></a>
## `mpd_cmp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `b` | `@const_mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `ctx` | `@mpd_context_t` | Decimal arithmetic context: precision, exponent limits, rounding mode, traps and status flags. |

**LMX result type:** `int`.

```c
int mpd_cmp ( const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Native result:** `int`.

**Call shape [`mpd_cmp`](../number.lm2#L7070):**

```lm2
number\decimal\mpdecimal\cmp(input_a input_b input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpsignal.c:465](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-465)

Source: [mpdecimal.h.in:598](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L598) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_8889ab3be814e46d"></a>
## `mpd_cmp_total`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `b` | `@const_mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |

**LMX result type:** `int`.

```c
int mpd_cmp_total ( const mpd_t * a , const mpd_t * b )
```

Compare the operands using a total order.

**Native result:** `int`.

**Call shape [`mpd_cmp_total`](../number.lm2#L10706):**

```lm2
number\decimal\mpdecimal\cmp_total(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:2381](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2381)

Source: [mpdecimal.c:2379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L2379) · [mpdecimal.h.in:463](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L463) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_cf962dd08bc51b90"></a>
## `mpd_cmp_total_mag`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `b` | `@const_mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |

**LMX result type:** `int`.

```c
int mpd_cmp_total_mag ( const mpd_t * a , const mpd_t * b )
```

Compare the magnitude of the operands using a total order.

**Native result:** `int`.

**Call shape [`mpd_cmp_total_mag`](../number.lm2#L10713):**

```lm2
number\decimal\mpdecimal\cmp_total_mag(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:2444](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2444)

Source: [mpdecimal.c:2442](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L2442) · [mpdecimal.h.in:464](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L464) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_513390e4d0eabf7c"></a>
## `mpd_compare`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `a` | `@const_mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `b` | `@const_mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `ctx` | `@mpd_context_t` | Decimal arithmetic context: precision, exponent limits, rounding mode, traps and status flags. |

**LMX result type:** `int`.

```c
int mpd_compare ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Native result:** `int`.

**Call shape [`mpd_compare`](../number.lm2#L9315):**

```lm2
number\decimal\mpdecimal\compare(input_result input_a input_b input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpsignal.c:475](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-475)

Source: [mpdecimal.h.in:599](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L599) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_940d8725ef7370e8"></a>
## `mpd_compare_signal`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `a` | `@const_mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `b` | `@const_mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `ctx` | `@mpd_context_t` | Decimal arithmetic context: precision, exponent limits, rounding mode, traps and status flags. |

**LMX result type:** `int`.

```c
int mpd_compare_signal ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Native result:** `int`.

**Call shape [`mpd_compare_signal`](../number.lm2#L9324):**

```lm2
number\decimal\mpdecimal\compare_signal(input_result input_a input_b input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpsignal.c:485](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-485)

Source: [mpdecimal.h.in:600](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L600) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_14e96d582e165003"></a>
## `mpd_compare_total`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `a` | `@const_mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `b` | `@const_mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |

**LMX result type:** `int`.

```c
int mpd_compare_total ( mpd_t * result , const mpd_t * a , const mpd_t * b )
```

Compare a and b according to a total order, convert the usual integer result to a decimal and store it in 'result'. For convenience, the integer result of the comparison is returned.

**Native result:** `int`.

**Call shape [`mpd_compare_total`](../number.lm2#L8782):**

```lm2
number\decimal\mpdecimal\compare_total(input_result input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:2433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2433)

Source: [mpdecimal.c:2427](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L2427) · [mpdecimal.h.in:465](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L465) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_e6a9e9adeb873489"></a>
## `mpd_compare_total_mag`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `a` | `@const_mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `b` | `@const_mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |

**LMX result type:** `int`.

```c
int mpd_compare_total_mag ( mpd_t * result , const mpd_t * a , const mpd_t * b )
```

Compare the magnitude of a and b according to a total order, convert the the usual integer result to a decimal and store it in 'result'. For convenience, the integer result of the comparison is returned.

**Native result:** `int`.

**Call shape [`mpd_compare_total_mag`](../number.lm2#L8791):**

```lm2
number\decimal\mpdecimal\compare_total_mag(input_result input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:2463](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2463)

Source: [mpdecimal.c:2457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L2457) · [mpdecimal.h.in:466](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L466) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_b98bc7f7cfa2925c"></a>
## `mpd_copy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a. The stored numeric value is replaced by the result. |
| `a` | `@const_mpd_t` | [in] Source decimal value to copy. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_copy ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_copy`](../number.lm2#L9595):**

```lm2
number\decimal\mpdecimal\copy(input_result input_a input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpsignal.c:332](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-332)

Source: [mpdecimal.h.in:582](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L582) · [mpsignal.c:332](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L332) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_c9321b91f625da4d"></a>
## `mpd_copy_abs`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving the absolute value of a. The stored numeric value is replaced by the result. |
| `a` | `@const_mpd_t` | [in] Source decimal value to copy. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_copy_abs ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_copy_abs`](../number.lm2#L9604):**

```lm2
number\decimal\mpdecimal\copy_abs(input_result input_a input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpsignal.c:347](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-347)

Source: [mpdecimal.h.in:584](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L584) · [mpsignal.c:347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L347) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_3e9e565af4d31c34"></a>
## `mpd_copy_flags`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `a` | `@const_mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |

```c
void mpd_copy_flags ( mpd_t * result , const mpd_t * a )
```

Copy flags, preserving memory attributes of result.

**Native result:** `void`.

**Call shape [`mpd_copy_flags`](../number.lm2#L7915):**

```lm2
number\decimal\mpdecimal\copy_flags(input_result input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:740](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-740)

Source: [mpdecimal.c:738](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L738) · [mpdecimal.h.in:751](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L751) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_547d9548bddad85a"></a>
## `mpd_copy_negate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a with its sign reversed. The stored numeric value is replaced by the result. |
| `a` | `@const_mpd_t` | [in] Source decimal value to copy. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_copy_negate ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_copy_negate`](../number.lm2#L9613):**

```lm2
number\decimal\mpdecimal\copy_negate(input_result input_a input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpsignal.c:356](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-356)

Source: [mpdecimal.h.in:585](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L585) · [mpsignal.c:356](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L356) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_143cf3cda58797c6"></a>
## `mpd_copy_sign`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving the value of a with the sign of b. The stored numeric value is replaced by the result. |
| `a` | `@const_mpd_t` | [in] Source decimal value to copy. |
| `b` | `@const_mpd_t` | [in] Decimal value supplying only the sign of the copied result. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_copy_sign ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_copy_sign`](../number.lm2#L9364):**

```lm2
number\decimal\mpdecimal\copy_sign(input_result input_a input_b input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpsignal.c:365](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-365)

Source: [mpdecimal.h.in:586](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L586) · [mpsignal.c:365](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L365) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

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

**Call shape [`mpd_defaultcontext`](../number.lm2#L10941):**

```lm2
number\decimal\mpdecimal\defaultcontext(input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [context.c:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=en#line-100)

Source: [mpdecimal.h.in:272](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L272) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_61aef8140fda7f80"></a>
## `mpd_del`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `@mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |

```c
void mpd_del ( mpd_t * dec )
```

Free a decimal

**Native result:** `void`.

**Call shape [`mpd_del`](../number.lm2#L10968):**

```lm2
number\decimal\mpdecimal\del(input_dec)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:463](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-463)

Source: [mpdecimal.c:461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L461) · [mpdecimal.h.in:788](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L788) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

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

**Call shape [`mpd_dflt_traphandler`](../number.lm2#L10915):**

```lm2
number\decimal\mpdecimal\dflt_traphandler(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [context.c:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=en#line-36)

Source: [mpdecimal.h.in:266](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L266) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_d2ebf9001f6855f8"></a>
## `mpd_digits_to_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `digits` | `mpd_ssize_t` | Number of decimal coefficient digits to convert to a storage-word count. † |

**LMX result type:** `mpd_ssize_t`.

```c
mpd_ssize_t mpd_digits_to_size ( mpd_ssize_t digits )
```

coefficient size needed to store 'digits'

Coefficient size needed to store 'digits'

**Native result:** `mpd_ssize_t`.

**Call shape [`mpd_digits_to_size`](../number.lm2#L10477):**

```lm2
number\decimal\mpdecimal\digits_to_size(input_digits)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-247)

Source: [mpdecimal.c:245](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L245) · [mpdecimal.h.in:687](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L687) · [mpdecimal.h.in:688](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L688)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_60e1bbab199aaa2e"></a>
## `mpd_div`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `q` | `@mpd_t` | [out] Initialized decimal destination whose value is replaced with a / b, rounded according to ctx. Supply decimal storage such as an object returned by mpd_qnew or mpd_new; its previous numeric value is not an operand. |
| `a` | `@const_mpd_t` | [in] Decimal dividend: the numerator of the quotient. |
| `b` | `@const_mpd_t` | [in] Decimal divisor: the denominator of the quotient; zero is handled by the decimal arithmetic status rules. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic settings for precision, exponent limits, rounding and clamp. The operation also ORs its condition flags into ctx.status and invokes the trap handler for conditions selected by ctx.traps. |

```c
void mpd_div ( mpd_t * q , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_div`](../number.lm2#L9254):**

```lm2
number\decimal\mpdecimal\div(input_q input_a input_b input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpsignal.c:615](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-615)

Source: [mpdecimal.h.in:611](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L611) · [mpsignal.c:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L614) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203) · [context.c:277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/context.c#L277) · [mpalloc.c:180](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpalloc.c#L180)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_4087326395df3b88"></a>
## `mpd_div_i32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a / b. The stored numeric value is replaced by the result. |
| `a` | `@const_mpd_t` | [in] Dividend (numerator). |
| `b` | `int32_t` | [in] Divisor (denominator). This entry point receives b as a native integer and converts it to decimal for the arithmetic. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_div_i32 ( mpd_t * result , const mpd_t * a , int32_t b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_div_i32`](../number.lm2#L8014):**

```lm2
number\decimal\mpdecimal\div_i32(input_result input_a input_b input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpsignal.c:631](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-631)

Source: [mpdecimal.h.in:613](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L613) · [mpsignal.c:631](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L631) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_450753ba58feee93"></a>
## `mpd_div_i64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a / b. The stored numeric value is replaced by the result. |
| `a` | `@const_mpd_t` | [in] Dividend (numerator). |
| `b` | `int64_t` | [in] Divisor (denominator). This entry point receives b as a native integer and converts it to decimal for the arithmetic. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_div_i64 ( mpd_t * result , const mpd_t * a , int64_t b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_div_i64`](../number.lm2#L8129):**

```lm2
number\decimal\mpdecimal\div_i64(input_result input_a input_b input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpsignal.c:640](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-640)

Source: [mpdecimal.h.in:655](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L655) · [mpsignal.c:640](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L640) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_34bd045475ff1594"></a>
## `mpd_div_ssize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a / b. The stored numeric value is replaced by the result. |
| `a` | `@const_mpd_t` | [in] Dividend (numerator). |
| `b` | `mpd_ssize_t` | [in] Divisor (denominator). This entry point receives b as a native integer and converts it to decimal for the arithmetic. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_div_ssize ( mpd_t * result , const mpd_t * a , mpd_ssize_t b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_div_ssize`](../number.lm2#L8300):**

```lm2
number\decimal\mpdecimal\div_ssize(input_result input_a input_b input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpsignal.c:623](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-623)

Source: [mpdecimal.h.in:612](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L612) · [mpsignal.c:623](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L623) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_b7f6baae61fd6c0d"></a>
## `mpd_div_u32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a / b. The stored numeric value is replaced by the result. |
| `a` | `@const_mpd_t` | [in] Dividend (numerator). |
| `b` | `uint32_t` | [in] Divisor (denominator). This entry point receives b as a native integer and converts it to decimal for the arithmetic. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_div_u32 ( mpd_t * result , const mpd_t * a , uint32_t b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_div_u32`](../number.lm2#L9889):**

```lm2
number\decimal\mpdecimal\div_u32(input_result input_a input_b input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpsignal.c:657](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-657)

Source: [mpdecimal.h.in:615](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L615) · [mpsignal.c:657](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L657) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_b42ee3d1a7292eef"></a>
## `mpd_div_u64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a / b. The stored numeric value is replaced by the result. |
| `a` | `@const_mpd_t` | [in] Dividend (numerator). |
| `b` | `uint64_t` | [in] Divisor (denominator). This entry point receives b as a native integer and converts it to decimal for the arithmetic. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_div_u64 ( mpd_t * result , const mpd_t * a , uint64_t b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_div_u64`](../number.lm2#L10004):**

```lm2
number\decimal\mpdecimal\div_u64(input_result input_a input_b input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpsignal.c:666](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-666)

Source: [mpdecimal.h.in:656](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L656) · [mpsignal.c:666](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L666) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_1ef91d7a09b0ec73"></a>
## `mpd_div_uint`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a / b. The stored numeric value is replaced by the result. |
| `a` | `@const_mpd_t` | [in] Dividend (numerator). |
| `b` | `mpd_uint_t` | [in] Divisor (denominator). This entry point receives b as a native integer and converts it to decimal for the arithmetic. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_div_uint ( mpd_t * result , const mpd_t * a , mpd_uint_t b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_div_uint`](../number.lm2#L8508):**

```lm2
number\decimal\mpdecimal\div_uint(input_result input_a input_b input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpsignal.c:649](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-649)

Source: [mpdecimal.h.in:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L614) · [mpsignal.c:649](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L649) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_bb54c979b38dde56"></a>
## `mpd_divint`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `q` | `@mpd_t` | [out] Initialized decimal destination receiving the integer quotient of a / b. The stored numeric value is replaced by the result. |
| `a` | `@const_mpd_t` | [in] Dividend. |
| `b` | `@const_mpd_t` | [in] Divisor. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_divint ( mpd_t * q , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_divint`](../number.lm2#L9264):**

```lm2
number\decimal\mpdecimal\divint(input_q input_a input_b input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpsignal.c:683](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-683)

Source: [mpdecimal.h.in:617](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L617) · [mpsignal.c:683](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L683) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_d7be5b6faaabec8e"></a>
## `mpd_divmod`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `q` | `@mpd_t` | [out] Initialized decimal destination for the integer quotient. |
| `r` | `@mpd_t` | [out] Initialized decimal destination for the remainder. |
| `a` | `@const_mpd_t` | [in] Dividend used for both quotient and remainder. |
| `b` | `@const_mpd_t` | [in] Divisor used for both quotient and remainder. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_divmod ( mpd_t * q , mpd_t * r , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_divmod`](../number.lm2#L10100):**

```lm2
number\decimal\mpdecimal\divmod(input_q input_r input_a input_b input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpsignal.c:675](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-675)

Source: [mpdecimal.h.in:616](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L616) · [mpsignal.c:675](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L675) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_4d622cdac52ff6a9"></a>
## `mpd_etiny`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@const_mpd_context_t` | Decimal arithmetic context: precision, exponent limits, rounding mode, traps and status flags. |

**LMX result type:** `mpd_ssize_t`.

```c
mpd_ssize_t mpd_etiny ( const mpd_context_t * ctx )
```

Etiny

**Native result:** `mpd_ssize_t`.

**Call shape [`mpd_etiny`](../number.lm2#L10632):**

```lm2
number\decimal\mpdecimal\etiny(input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-208)

Source: [mpdecimal.c:206](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L206) · [mpdecimal.h.in:679](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L679) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_9af891476ec58b63"></a>
## `mpd_etop`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@const_mpd_context_t` | Decimal arithmetic context: precision, exponent limits, rounding mode, traps and status flags. |

**LMX result type:** `mpd_ssize_t`.

```c
mpd_ssize_t mpd_etop ( const mpd_context_t * ctx )
```

Etop: used for folding down in IEEE clamping

**Native result:** `mpd_ssize_t`.

**Call shape [`mpd_etop`](../number.lm2#L10639):**

```lm2
number\decimal\mpdecimal\etop(input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-215)

Source: [mpdecimal.c:213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L213) · [mpdecimal.h.in:680](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L680) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_911d210cfafc27e6"></a>
## `mpd_exp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving the natural exponential of a. The stored numeric value is replaced by the result. |
| `a` | `@const_mpd_t` | [in] Decimal input used to compute the natural exponential of a. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_exp ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_exp`](../number.lm2#L9622):**

```lm2
number\decimal\mpdecimal\exp(input_result input_a input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpsignal.c:691](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-691)

Source: [mpdecimal.h.in:618](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L618) · [mpsignal.c:691](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L691) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: exp (related C operation)](https://devdocs.io/c/numeric/math/exp) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_fae44d789ee3a2fa"></a>
## `mpd_exp_digits`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `exp` | `mpd_ssize_t` | Decimal exponent whose textual digit count is requested. † |

**LMX result type:** `int`.

```c
int mpd_exp_digits ( mpd_ssize_t exp )
```

number of digits in the exponent, undefined for MPD_SSIZE_MIN

Number of digits in the exponent. Not defined for MPD_SSIZE_MIN.

**Native result:** `int`.

**Call shape [`mpd_exp_digits`](../number.lm2#L10487):**

```lm2
number\decimal\mpdecimal\exp_digits(input_exp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-257)

Source: [mpdecimal.c:255](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L255) · [mpdecimal.h.in:689](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L689) · [mpdecimal.h.in:690](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L690)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_13ce664c69c3655c"></a>
## `mpd_export_u16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rdata` | `@@uint16_t` | Address of the output digit-array pointer; export fills the array with digits in the selected radix. † |
| `rlen` | `size_t` | Available output array length measured in uint16_t or uint32_t digits. † |
| `base` | `uint32_t` | Radix used for the external unsigned-digit representation. † |
| `src` | `@const_mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `ctx` | `@mpd_context_t` | Decimal arithmetic context: precision, exponent limits, rounding mode, traps and status flags. |

**LMX result type:** `size_t`.

```c
size_t mpd_export_u16 ( uint16_t * * rdata , size_t rlen , uint32_t base , const mpd_t * src , mpd_context_t * ctx )
```

**Native result:** `size_t`.

**Call shape [`mpd_export_u16`](../number.lm2#L10331):**

```lm2
number\decimal\mpdecimal\export_u16(input_rdata input_rlen input_base input_src input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpsignal.c:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-66)

Source: [mpdecimal.h.in:553](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L553) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_6a144a1d01f65d62"></a>
## `mpd_export_u32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rdata` | `@@uint32_t` | Address of the output digit-array pointer; export fills the array with digits in the selected radix. † |
| `rlen` | `size_t` | Available output array length measured in uint16_t or uint32_t digits. † |
| `base` | `uint32_t` | Radix used for the external unsigned-digit representation. † |
| `src` | `@const_mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `ctx` | `@mpd_context_t` | Decimal arithmetic context: precision, exponent limits, rounding mode, traps and status flags. |

**LMX result type:** `size_t`.

```c
size_t mpd_export_u32 ( uint32_t * * rdata , size_t rlen , uint32_t base , const mpd_t * src , mpd_context_t * ctx )
```

**Native result:** `size_t`.

**Call shape [`mpd_export_u32`](../number.lm2#L10371):**

```lm2
number\decimal\mpdecimal\export_u32(input_rdata input_rlen input_base input_src input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpsignal.c:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-77)

Source: [mpdecimal.h.in:554](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L554) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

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

**Call shape [`mpd_finalize`](../number.lm2#L10053):**

```lm2
number\decimal\mpdecimal\finalize(input_result input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpsignal.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-88)

Source: [mpdecimal.h.in:555](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L555) · [mpsignal.c:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L88) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_ed38237e0b8e590b"></a>
## `mpd_floor`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving the greatest integral value not greater than a. The stored numeric value is replaced by the result. |
| `a` | `@const_mpd_t` | [in] Decimal input used to compute the greatest integral value not greater than a. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_floor ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_floor`](../number.lm2#L9631):**

```lm2
number\decimal\mpdecimal\floor(input_result input_a input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpsignal.c:937](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-937)

Source: [mpdecimal.h.in:646](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L646) · [mpsignal.c:937](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L937) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: floor (related C operation)](https://devdocs.io/c/numeric/math/floor) · [Wikipedia: Rounding](https://en.wikipedia.org/wiki/Rounding) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_01bc734b808fcb23"></a>
## `mpd_fma`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a * b + c with one final rounding. The stored numeric value is replaced by the result. |
| `a` | `@const_mpd_t` | [in] First multiplicative operand. |
| `b` | `@const_mpd_t` | [in] Second multiplicative operand. |
| `c` | `@const_mpd_t` | [in] Value added to the exact product before the final rounding. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_fma ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_t * c , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_fma`](../number.lm2#L9215):**

```lm2
number\decimal\mpdecimal\fma(input_result input_a input_b input_c input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpsignal.c:699](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-699)

Source: [mpdecimal.h.in:619](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L619) · [mpsignal.c:699](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L699) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_7b783662234827b7"></a>
## `mpd_format`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `@const_mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `fmt` | `const_char_ptr` | Format string describing the conversion of values to or from text. † |
| `ctx` | `@mpd_context_t` | Decimal arithmetic context: precision, exponent limits, rounding mode, traps and status flags. |

**LMX result type:** `@char`.

```c
char * mpd_format ( const mpd_t * dec , const char * fmt , mpd_context_t * ctx )
```

Signaling wrappers for the quiet functions in mpdecimal.c.

**Native result:** `char *`.

**Call shape [`mpd_format`](../number.lm2#L6981):**

```lm2
number\decimal\mpdecimal\format(input_dec input_fmt input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpsignal.c:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-38)

Source: [mpsignal.c:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L34) · [mpdecimal.h.in:550](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L550) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: Scientific notation](https://en.wikipedia.org/wiki/Scientific_notation) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_d38f4f547251826e"></a>
## `mpd_fprint`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `@FILE` | C file stream used by the operation. † |
| `dec` | `@const_mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |

```c
void mpd_fprint ( FILE * file , const mpd_t * dec )
```

output to a file

The following two functions are mainly intended for debugging.

**Native result:** `void`.

**Call shape [`mpd_fprint`](../number.lm2#L6883):**

```lm2
number\decimal\mpdecimal\fprint(input_file input_dec)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [io.c:1583](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=en#line-1583)

Source: [io.c:1581](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/io.c#L1581) · [mpdecimal.h.in:385](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L385) · [mpdecimal.h.in:386](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L386) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_1bbb20a34c40ade4"></a>
## `mpd_from_uint128_triple`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `triple` | `@const_mpd_uint128_triple_t` | Structured sign, 128-bit coefficient and decimal exponent representation to import. † |
| `status` | `@uint32_t` | Bit-mask accumulator receiving arithmetic, conversion or allocation conditions via bitwise OR. † |

**LMX result type:** `int`.

```c
int mpd_from_uint128_triple ( mpd_t * result , const mpd_uint128_triple_t * triple , uint32_t * status )
```

**Native result:** `int`.

**Call shape [`mpd_from_uint128_triple`](../number.lm2#L10040):**

```lm2
number\decimal\mpdecimal\from_uint128_triple(input_result input_triple input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:8916](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-8916)

Source: [mpdecimal.h.in:345](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L345) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_435e1aecebe478d0"></a>
## `mpd_get_i32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_mpd_t` | [in] Decimal value to convert to the native integer returned by this entry point. Conversion conditions are reported through status or ctx. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

**LMX result type:** `int32_t`.

```c
int32_t mpd_get_i32 ( const mpd_t * a , mpd_context_t * ctx )
```

**Native result:** `int32_t`.

**Call shape [`mpd_get_i32`](../number.lm2#L7099):**

```lm2
number\decimal\mpdecimal\get_i32(input_a input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpsignal.c:254](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-254)

Source: [mpdecimal.h.in:575](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L575) · [mpsignal.c:254](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L254) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_0afad6e2901594f6"></a>
## `mpd_get_i64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_mpd_t` | [in] Decimal value to convert to the native integer returned by this entry point. Conversion conditions are reported through status or ctx. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

**LMX result type:** `int64_t`.

```c
int64_t mpd_get_i64 ( const mpd_t * a , mpd_context_t * ctx )
```

**Native result:** `int64_t`.

**Call shape [`mpd_get_i64`](../number.lm2#L7112):**

```lm2
number\decimal\mpdecimal\get_i64(input_a input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpsignal.c:266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-266)

Source: [mpdecimal.h.in:578](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L578) · [mpsignal.c:266](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L266) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_5242fb07e1bc2329"></a>
## `mpd_get_ssize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_mpd_t` | [in] Decimal value to convert to the native integer returned by this entry point. Conversion conditions are reported through status or ctx. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

**LMX result type:** `mpd_ssize_t`.

```c
mpd_ssize_t mpd_get_ssize ( const mpd_t * a , mpd_context_t * ctx )
```

convert mpd to signed integer

**Native result:** `mpd_ssize_t`.

**Call shape [`mpd_get_ssize`](../number.lm2#L7126):**

```lm2
number\decimal\mpdecimal\get_ssize(input_a input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpsignal.c:243](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-243)

Source: [mpsignal.c:241](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L241) · [mpdecimal.h.in:572](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L572) · [mpsignal.c:243](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L243) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_5b6b75c11601fb0b"></a>
## `mpd_get_u32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_mpd_t` | [in] Decimal value to convert to the native integer returned by this entry point. Conversion conditions are reported through status or ctx. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

**LMX result type:** `uint32_t`.

```c
uint32_t mpd_get_u32 ( const mpd_t * a , mpd_context_t * ctx )
```

**Native result:** `uint32_t`.

**Call shape [`mpd_get_u32`](../number.lm2#L7161):**

```lm2
number\decimal\mpdecimal\get_u32(input_a input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpsignal.c:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-300)

Source: [mpdecimal.h.in:576](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L576) · [mpsignal.c:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L300) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_712d27a88a56aeaa"></a>
## `mpd_get_u64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_mpd_t` | [in] Decimal value to convert to the native integer returned by this entry point. Conversion conditions are reported through status or ctx. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

**LMX result type:** `uint64_t`.

```c
uint64_t mpd_get_u64 ( const mpd_t * a , mpd_context_t * ctx )
```

**Native result:** `uint64_t`.

**Call shape [`mpd_get_u64`](../number.lm2#L7174):**

```lm2
number\decimal\mpdecimal\get_u64(input_a input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpsignal.c:312](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-312)

Source: [mpdecimal.h.in:579](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L579) · [mpsignal.c:312](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L312) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_70c1fc322c4abf05"></a>
## `mpd_get_uint`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_mpd_t` | [in] Decimal value to convert to the native integer returned by this entry point. Conversion conditions are reported through status or ctx. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

**LMX result type:** `mpd_uint_t`.

```c
mpd_uint_t mpd_get_uint ( const mpd_t * a , mpd_context_t * ctx )
```

**Native result:** `mpd_uint_t`.

**Call shape [`mpd_get_uint`](../number.lm2#L7148):**

```lm2
number\decimal\mpdecimal\get_uint(input_a input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpsignal.c:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-278)

Source: [mpdecimal.h.in:573](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L573) · [mpsignal.c:278](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L278) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_13172771ffe6e2ab"></a>
## `mpd_getclamp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@const_mpd_context_t` | Decimal arithmetic context: precision, exponent limits, rounding mode, traps and status flags. |

**LMX result type:** `int`.

```c
int mpd_getclamp ( const mpd_context_t * ctx )
```

**Native result:** `int`.

**Call shape [`mpd_getclamp`](../number.lm2#L10609):**

```lm2
number\decimal\mpdecimal\getclamp(input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [context.c:184](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=en#line-184)

Source: [mpdecimal.h.in:282](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L282) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_145070c7718f46fe"></a>
## `mpd_getcr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@const_mpd_context_t` | Decimal arithmetic context: precision, exponent limits, rounding mode, traps and status flags. |

**LMX result type:** `int`.

```c
int mpd_getcr ( const mpd_context_t * ctx )
```

**Native result:** `int`.

**Call shape [`mpd_getcr`](../number.lm2#L10615):**

```lm2
number\decimal\mpdecimal\getcr(input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [context.c:190](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=en#line-190)

Source: [mpdecimal.h.in:283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L283) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_6fedd5139b965241"></a>
## `mpd_getemax`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@const_mpd_context_t` | Decimal arithmetic context: precision, exponent limits, rounding mode, traps and status flags. |

**LMX result type:** `mpd_ssize_t`.

```c
mpd_ssize_t mpd_getemax ( const mpd_context_t * ctx )
```

**Native result:** `mpd_ssize_t`.

**Call shape [`mpd_getemax`](../number.lm2#L10645):**

```lm2
number\decimal\mpdecimal\getemax(input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [context.c:154](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=en#line-154)

Source: [mpdecimal.h.in:277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L277) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_4a1f18758f1a2cb7"></a>
## `mpd_getemin`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@const_mpd_context_t` | Decimal arithmetic context: precision, exponent limits, rounding mode, traps and status flags. |

**LMX result type:** `mpd_ssize_t`.

```c
mpd_ssize_t mpd_getemin ( const mpd_context_t * ctx )
```

**Native result:** `mpd_ssize_t`.

**Call shape [`mpd_getemin`](../number.lm2#L10651):**

```lm2
number\decimal\mpdecimal\getemin(input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [context.c:160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=en#line-160)

Source: [mpdecimal.h.in:278](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L278) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_08b7c7e3c17d284b"></a>
## `mpd_getprec`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@const_mpd_context_t` | Decimal arithmetic context: precision, exponent limits, rounding mode, traps and status flags. |

**LMX result type:** `mpd_ssize_t`.

```c
mpd_ssize_t mpd_getprec ( const mpd_context_t * ctx )
```

**Native result:** `mpd_ssize_t`.

**Call shape [`mpd_getprec`](../number.lm2#L10657):**

```lm2
number\decimal\mpdecimal\getprec(input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [context.c:148](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=en#line-148)

Source: [mpdecimal.h.in:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L276) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_7c729c39c08813ba"></a>
## `mpd_getround`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@const_mpd_context_t` | Decimal arithmetic context: precision, exponent limits, rounding mode, traps and status flags. |

**LMX result type:** `int`.

```c
int mpd_getround ( const mpd_context_t * ctx )
```

**Native result:** `int`.

**Call shape [`mpd_getround`](../number.lm2#L10621):**

```lm2
number\decimal\mpdecimal\getround(input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [context.c:166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=en#line-166)

Source: [mpdecimal.h.in:279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L279) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Rounding](https://en.wikipedia.org/wiki/Rounding) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_ff82cbb5d5755068"></a>
## `mpd_getstatus`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@const_mpd_context_t` | Decimal arithmetic context: precision, exponent limits, rounding mode, traps and status flags. |

**LMX result type:** `uint32_t`.

```c
uint32_t mpd_getstatus ( const mpd_context_t * ctx )
```

**Native result:** `uint32_t`.

**Call shape [`mpd_getstatus`](../number.lm2#L10667):**

```lm2
number\decimal\mpdecimal\getstatus(input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [context.c:178](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=en#line-178)

Source: [mpdecimal.h.in:281](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L281) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_529227235a96e38d"></a>
## `mpd_gettraps`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@const_mpd_context_t` | Decimal arithmetic context: precision, exponent limits, rounding mode, traps and status flags. |

**LMX result type:** `uint32_t`.

```c
uint32_t mpd_gettraps ( const mpd_context_t * ctx )
```

**Native result:** `uint32_t`.

**Call shape [`mpd_gettraps`](../number.lm2#L10673):**

```lm2
number\decimal\mpdecimal\gettraps(input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [context.c:172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=en#line-172)

Source: [mpdecimal.h.in:280](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L280) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203)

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

**Call shape [`mpd_ieee_context`](../number.lm2#L7280):**

```lm2
number\decimal\mpdecimal\ieee_context(input_ctx input_bits)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [context.c:128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=en#line-128)

Source: [mpdecimal.h.in:274](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L274) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_08e799d296751bd7"></a>
## `mpd_import_u16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `srcdata` | `const_uint16_t_ptr` | Source array of unsigned digits in the supplied radix, least significant first. † |
| `srclen` | `size_t` | Number of source radix digits in srcdata. † |
| `srcsign` | `uint8_t` | Sign to attach to the imported magnitude. † |
| `base` | `uint32_t` | Radix used for the external unsigned-digit representation. † |
| `ctx` | `@mpd_context_t` | Decimal arithmetic context: precision, exponent limits, rounding mode, traps and status flags. |

```c
void mpd_import_u16 ( mpd_t * result , const uint16_t * srcdata , size_t srclen , uint8_t srcsign , uint32_t base , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_import_u16`](../number.lm2#L7502):**

```lm2
number\decimal\mpdecimal\import_u16(input_result input_srcdata input_srclen input_srcsign input_base input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpsignal.c:48](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-48)

Source: [mpdecimal.h.in:551](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L551) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_eccd2c01e9a87a8f"></a>
## `mpd_import_u32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `srcdata` | `const_uint32_t_ptr` | Source array of unsigned digits in the supplied radix, least significant first. † |
| `srclen` | `size_t` | Number of source radix digits in srcdata. † |
| `srcsign` | `uint8_t` | Sign to attach to the imported magnitude. † |
| `base` | `uint32_t` | Radix used for the external unsigned-digit representation. † |
| `ctx` | `@mpd_context_t` | Decimal arithmetic context: precision, exponent limits, rounding mode, traps and status flags. |

```c
void mpd_import_u32 ( mpd_t * result , const uint32_t * srcdata , size_t srclen , uint8_t srcsign , uint32_t base , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_import_u32`](../number.lm2#L7546):**

```lm2
number\decimal\mpdecimal\import_u32(input_result input_srcdata input_srclen input_srcsign input_base input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpsignal.c:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-57)

Source: [mpdecimal.h.in:552](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L552) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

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

**Call shape [`mpd_init`](../number.lm2#L7359):**

```lm2
number\decimal\mpdecimal\init(input_ctx input_prec)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [context.c:67](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=en#line-67)

Source: [mpdecimal.h.in:269](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L269) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_ac06d3393d94ae30"></a>
## `mpd_invert`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving the digitwise logical complement of a. The stored numeric value is replaced by the result. |
| `a` | `@const_mpd_t` | [in] Logical decimal operand: a nonnegative integer with exponent zero and coefficient digits restricted to 0 or 1. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_invert ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_invert`](../number.lm2#L9641):**

```lm2
number\decimal\mpdecimal\invert(input_result input_a input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpsignal.c:374](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-374)

Source: [mpdecimal.h.in:587](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L587) · [mpsignal.c:374](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L374) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_e22525231df81cfb"></a>
## `mpd_invroot`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving the reciprocal square root of a. The stored numeric value is replaced by the result. |
| `a` | `@const_mpd_t` | [in] Decimal input used to compute the reciprocal square root of a. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_invroot ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_invroot`](../number.lm2#L9650):**

```lm2
number\decimal\mpdecimal\invroot(input_result input_a input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpsignal.c:961](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-961)

Source: [mpdecimal.h.in:649](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L649) · [mpsignal.c:961](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L961) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_a2f12331cb3937ba"></a>
## `mpd_iscanonical`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `@const_mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |

**LMX result type:** `int`.

```c
int mpd_iscanonical ( const mpd_t * dec )
```

Canonical

**Native result:** `int`.

**Call shape [`mpd_iscanonical`](../number.lm2#L10735):**

```lm2
number\decimal\mpdecimal\iscanonical(input_dec)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-265)

Source: [mpdecimal.c:263](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L263) · [mpdecimal.h.in:691](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L691) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_71ec1312554d65d6"></a>
## `mpd_isconst_data`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `@const_mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |

**LMX result type:** `int`.

```c
int mpd_isconst_data ( const mpd_t * dec )
```

Data of decimal is const

**Native result:** `int`.

**Call shape [`mpd_isconst_data`](../number.lm2#L10741):**

```lm2
number\decimal\mpdecimal\isconst_data(input_dec)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:440](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-440)

Source: [mpdecimal.c:438](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L438) · [mpdecimal.h.in:725](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L725) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_5e5c6e384e7409b8"></a>
## `mpd_isdynamic`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `@const_mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |

**LMX result type:** `int`.

```c
int mpd_isdynamic ( const mpd_t * dec )
```

Dynamic decimal

**Native result:** `int`.

**Call shape [`mpd_isdynamic`](../number.lm2#L10747):**

```lm2
number\decimal\mpdecimal\isdynamic(input_dec)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:405](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-405)

Source: [mpdecimal.c:403](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L403) · [mpdecimal.h.in:720](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L720) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_d73a84583b8f4765"></a>
## `mpd_isdynamic_data`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `@const_mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |

**LMX result type:** `int`.

```c
int mpd_isdynamic_data ( const mpd_t * dec )
```

Data of decimal is dynamic

**Native result:** `int`.

**Call shape [`mpd_isdynamic_data`](../number.lm2#L10753):**

```lm2
number\decimal\mpdecimal\isdynamic_data(input_dec)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:419](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-419)

Source: [mpdecimal.c:417](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L417) · [mpdecimal.h.in:722](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L722) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_f5dd710f31057ab6"></a>
## `mpd_iseven`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `@const_mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |

**LMX result type:** `int`.

```c
int mpd_iseven ( const mpd_t * dec )
```

even decimal, only defined for integers

Even: Undefined for non-integers!

**Native result:** `int`.

**Call shape [`mpd_iseven`](../number.lm2#L10759):**

```lm2
number\decimal\mpdecimal\iseven(input_dec)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:1042](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1042)

Source: [mpdecimal.c:1040](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1040) · [mpdecimal.h.in:713](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L713) · [mpdecimal.h.in:714](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L714) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_6a6b415d6a11242a"></a>
## `mpd_isfinite`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `@const_mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |

**LMX result type:** `int`.

```c
int mpd_isfinite ( const mpd_t * dec )
```

Finite

**Native result:** `int`.

**Call shape [`mpd_isfinite`](../number.lm2#L10765):**

```lm2
number\decimal\mpdecimal\isfinite(input_dec)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:273](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-273)

Source: [mpdecimal.c:271](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L271) · [mpdecimal.h.in:692](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L692) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_c7b483e2e0620cda"></a>
## `mpd_isinfinite`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `@const_mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |

**LMX result type:** `int`.

```c
int mpd_isinfinite ( const mpd_t * dec )
```

Infinite

**Native result:** `int`.

**Call shape [`mpd_isinfinite`](../number.lm2#L10771):**

```lm2
number\decimal\mpdecimal\isinfinite(input_dec)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:280](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-280)

Source: [mpdecimal.c:278](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L278) · [mpdecimal.h.in:693](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L693) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_fd44a07c1065ed64"></a>
## `mpd_isinteger`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `@const_mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |

**LMX result type:** `int`.

```c
int mpd_isinteger ( const mpd_t * dec )
```

Integer

**Native result:** `int`.

**Call shape [`mpd_isinteger`](../number.lm2#L10777):**

```lm2
number\decimal\mpdecimal\isinteger(input_dec)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:963](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-963)

Source: [mpdecimal.c:961](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L961) · [mpdecimal.h.in:694](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L694) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_f9b9bcda6a9ed3b3"></a>
## `mpd_isnan`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `@const_mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |

**LMX result type:** `int`.

```c
int mpd_isnan ( const mpd_t * dec )
```

NaN

**Native result:** `int`.

**Call shape [`mpd_isnan`](../number.lm2#L10783):**

```lm2
number\decimal\mpdecimal\isnan(input_dec)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:287](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-287)

Source: [mpdecimal.c:285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L285) · [mpdecimal.h.in:695](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L695) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_592e38f9dfe2d49d"></a>
## `mpd_isnegative`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `@const_mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |

**LMX result type:** `int`.

```c
int mpd_isnegative ( const mpd_t * dec )
```

Negative

**Native result:** `int`.

**Call shape [`mpd_isnegative`](../number.lm2#L10789):**

```lm2
number\decimal\mpdecimal\isnegative(input_dec)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-294)

Source: [mpdecimal.c:292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L292) · [mpdecimal.h.in:696](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L696) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_0475f1eeda7df703"></a>
## `mpd_isnormal`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `@const_mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `ctx` | `@const_mpd_context_t` | Decimal arithmetic context: precision, exponent limits, rounding mode, traps and status flags. |

**LMX result type:** `int`.

```c
int mpd_isnormal ( const mpd_t * dec , const mpd_context_t * ctx )
```

Normal

**Native result:** `int`.

**Call shape [`mpd_isnormal`](../number.lm2#L7027):**

```lm2
number\decimal\mpdecimal\isnormal(input_dec input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:350](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-350)

Source: [mpdecimal.c:348](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L348) · [mpdecimal.h.in:705](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L705) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_e615780f3b646b67"></a>
## `mpd_isodd`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `@const_mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |

**LMX result type:** `int`.

```c
int mpd_isodd ( const mpd_t * dec )
```

odd decimal, only defined for integers

Odd decimal: Undefined for non-integers!

**Native result:** `int`.

**Call shape [`mpd_isodd`](../number.lm2#L10795):**

```lm2
number\decimal\mpdecimal\isodd(input_dec)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:1027](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1027)

Source: [mpdecimal.c:1025](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1025) · [mpdecimal.h.in:711](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L711) · [mpdecimal.h.in:712](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L712) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_68c290204d363445"></a>
## `mpd_isoddcoeff`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `@const_mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |

**LMX result type:** `int`.

```c
int mpd_isoddcoeff ( const mpd_t * dec )
```

odd coefficient

Odd coefficient

**Native result:** `int`.

**Call shape [`mpd_isoddcoeff`](../number.lm2#L10801):**

```lm2
number\decimal\mpdecimal\isoddcoeff(input_dec)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:377](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-377)

Source: [mpdecimal.c:375](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L375) · [mpdecimal.h.in:709](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L709) · [mpdecimal.h.in:710](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L710) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_c03cff54fa9a8e02"></a>
## `mpd_isoddword`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `word` | `mpd_uint_t` | Internal coefficient word inspected for parity, extreme decimal digit or decimal digit count. † |

**LMX result type:** `int`.

```c
int mpd_isoddword ( mpd_uint_t word )
```

odd word

Odd word

**Native result:** `int`.

**Call shape [`mpd_isoddword`](../number.lm2#L10565):**

```lm2
number\decimal\mpdecimal\isoddword(input_word)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:370](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-370)

Source: [mpdecimal.c:368](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L368) · [mpdecimal.h.in:707](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L707) · [mpdecimal.h.in:708](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L708)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_e041158fb91b2036"></a>
## `mpd_ispositive`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `@const_mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |

**LMX result type:** `int`.

```c
int mpd_ispositive ( const mpd_t * dec )
```

Positive

**Native result:** `int`.

**Call shape [`mpd_ispositive`](../number.lm2#L10807):**

```lm2
number\decimal\mpdecimal\ispositive(input_dec)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:301](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-301)

Source: [mpdecimal.c:299](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L299) · [mpdecimal.h.in:697](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L697) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_8f6cb5d4c8418cfc"></a>
## `mpd_isqnan`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `@const_mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |

**LMX result type:** `int`.

```c
int mpd_isqnan ( const mpd_t * dec )
```

qNaN

**Native result:** `int`.

**Call shape [`mpd_isqnan`](../number.lm2#L10813):**

```lm2
number\decimal\mpdecimal\isqnan(input_dec)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:308](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-308)

Source: [mpdecimal.c:306](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L306) · [mpdecimal.h.in:698](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L698) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_1a75c510f43ce698"></a>
## `mpd_isshared_data`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `@const_mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |

**LMX result type:** `int`.

```c
int mpd_isshared_data ( const mpd_t * dec )
```

Data of decimal is shared

**Native result:** `int`.

**Call shape [`mpd_isshared_data`](../number.lm2#L10819):**

```lm2
number\decimal\mpdecimal\isshared_data(input_dec)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-433)

Source: [mpdecimal.c:431](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L431) · [mpdecimal.h.in:724](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L724) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_358fd1cd648c302d"></a>
## `mpd_issigned`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `@const_mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |

**LMX result type:** `int`.

```c
int mpd_issigned ( const mpd_t * dec )
```

Signed

**Native result:** `int`.

**Call shape [`mpd_issigned`](../number.lm2#L10825):**

```lm2
number\decimal\mpdecimal\issigned(input_dec)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:315](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-315)

Source: [mpdecimal.c:313](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L313) · [mpdecimal.h.in:699](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L699) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_20e50fd967f98896"></a>
## `mpd_issnan`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `@const_mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |

**LMX result type:** `int`.

```c
int mpd_issnan ( const mpd_t * dec )
```

sNaN

**Native result:** `int`.

**Call shape [`mpd_issnan`](../number.lm2#L10831):**

```lm2
number\decimal\mpdecimal\issnan(input_dec)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:322](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-322)

Source: [mpdecimal.c:320](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L320) · [mpdecimal.h.in:700](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L700) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_5061a32c3bfa2262"></a>
## `mpd_isspecial`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `@const_mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |

**LMX result type:** `int`.

```c
int mpd_isspecial ( const mpd_t * dec )
```

Special

**Native result:** `int`.

**Call shape [`mpd_isspecial`](../number.lm2#L10837):**

```lm2
number\decimal\mpdecimal\isspecial(input_dec)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:329](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-329)

Source: [mpdecimal.c:327](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L327) · [mpdecimal.h.in:701](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L701) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_bcc6e5530a67a0fb"></a>
## `mpd_isstatic`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `@const_mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |

**LMX result type:** `int`.

```c
int mpd_isstatic ( const mpd_t * dec )
```

Static decimal

**Native result:** `int`.

**Call shape [`mpd_isstatic`](../number.lm2#L10843):**

```lm2
number\decimal\mpdecimal\isstatic(input_dec)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:412](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-412)

Source: [mpdecimal.c:410](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L410) · [mpdecimal.h.in:721](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L721) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_262d570a2a8963ff"></a>
## `mpd_isstatic_data`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `@const_mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |

**LMX result type:** `int`.

```c
int mpd_isstatic_data ( const mpd_t * dec )
```

Data of decimal is static

**Native result:** `int`.

**Call shape [`mpd_isstatic_data`](../number.lm2#L10849):**

```lm2
number\decimal\mpdecimal\isstatic_data(input_dec)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:426](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-426)

Source: [mpdecimal.c:424](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L424) · [mpdecimal.h.in:723](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L723) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_e046a8b57bffed16"></a>
## `mpd_issubnormal`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `@const_mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `ctx` | `@const_mpd_context_t` | Decimal arithmetic context: precision, exponent limits, rounding mode, traps and status flags. |

**LMX result type:** `int`.

```c
int mpd_issubnormal ( const mpd_t * dec , const mpd_context_t * ctx )
```

Subnormal

**Native result:** `int`.

**Call shape [`mpd_issubnormal`](../number.lm2#L7035):**

```lm2
number\decimal\mpdecimal\issubnormal(input_dec input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:360](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-360)

Source: [mpdecimal.c:358](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L358) · [mpdecimal.h.in:706](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L706) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_e851652c9faba5b2"></a>
## `mpd_iszero`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `@const_mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |

**LMX result type:** `int`.

```c
int mpd_iszero ( const mpd_t * dec )
```

Zero

**Native result:** `int`.

**Call shape [`mpd_iszero`](../number.lm2#L10855):**

```lm2
number\decimal\mpdecimal\iszero(input_dec)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:336](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-336)

Source: [mpdecimal.c:334](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L334) · [mpdecimal.h.in:702](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L702) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_a8f774903c308497"></a>
## `mpd_iszerocoeff`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `@const_mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |

**LMX result type:** `int`.

```c
int mpd_iszerocoeff ( const mpd_t * dec )
```

undefined for special numbers

Test for zero when specials have been ruled out already

**Native result:** `int`.

**Call shape [`mpd_iszerocoeff`](../number.lm2#L10861):**

```lm2
number\decimal\mpdecimal\iszerocoeff(input_dec)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:343](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-343)

Source: [mpdecimal.c:341](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L341) · [mpdecimal.h.in:703](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L703) · [mpdecimal.h.in:704](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L704) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_9852f93ef4ffacc6"></a>
## `mpd_ln`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving the natural logarithm of a. The stored numeric value is replaced by the result. |
| `a` | `@const_mpd_t` | [in] Decimal input used to compute the natural logarithm of a. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_ln ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_ln`](../number.lm2#L9659):**

```lm2
number\decimal\mpdecimal\ln(input_result input_a input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpsignal.c:708](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-708)

Source: [mpdecimal.h.in:620](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L620) · [mpsignal.c:708](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L708) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_0592de724d7cafab"></a>
## `mpd_log10`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving the base-10 logarithm of a. The stored numeric value is replaced by the result. |
| `a` | `@const_mpd_t` | [in] Decimal input used to compute the base-10 logarithm of a. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_log10 ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_log10`](../number.lm2#L9668):**

```lm2
number\decimal\mpdecimal\log10(input_result input_a input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpsignal.c:716](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-716)

Source: [mpdecimal.h.in:621](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L621) · [mpsignal.c:716](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L716) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: log10 (related C operation)](https://devdocs.io/c/numeric/math/log10) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_6056ebc35b53b4b3"></a>
## `mpd_logb`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving the adjusted decimal exponent of a as a decimal value. The stored numeric value is replaced by the result. |
| `a` | `@const_mpd_t` | [in] Decimal input used to compute the adjusted decimal exponent of a as a decimal value. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_logb ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_logb`](../number.lm2#L9677):**

```lm2
number\decimal\mpdecimal\logb(input_result input_a input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpsignal.c:382](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-382)

Source: [mpdecimal.h.in:588](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L588) · [mpsignal.c:382](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L382) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_acb9bf6efca24a86"></a>
## `mpd_lsd`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `word` | `mpd_uint_t` | Internal coefficient word inspected for parity, extreme decimal digit or decimal digit count. † |

**LMX result type:** `mpd_uint_t`.

```c
mpd_uint_t mpd_lsd ( mpd_uint_t word )
```

least significant digit of a word

Least significant digit of a word

**Native result:** `mpd_uint_t`.

**Call shape [`mpd_lsd`](../number.lm2#L10549):**

```lm2
number\decimal\mpdecimal\lsd(input_word)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-240)

Source: [mpdecimal.c:238](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L238) · [mpdecimal.h.in:685](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L685) · [mpdecimal.h.in:686](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L686)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_e760e0d7a553359f"></a>
## `mpd_lsnprint_flags`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@char` | Destination buffer for the textual list of decimal condition names. † |
| `nmemb` | `int` | Capacity of the status-description destination buffer in characters. † |
| `flags` | `uint32_t` | Condition-bit mask whose enabled names are formatted. † |
| `flag_string` | `const_char_ptr_array_parameter` | Lookup table supplying names for decimal condition bits or signals. † |

**LMX result type:** `int`.

```c
int mpd_lsnprint_flags ( char * dest , int nmemb , uint32_t flags , const char * flag_string [ ] )
```

print conditions to buffer, in list form

**Native result:** `int`.

**Call shape [`mpd_lsnprint_flags`](../number.lm2#L6932):**

```lm2
number\decimal\mpdecimal\lsnprint_flags(input_dest input_nmemb input_flags input_flag_string)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [io.c:1503](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=en#line-1503)

Source: [io.c:1501](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/io.c#L1501) · [mpdecimal.h.in:382](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L382)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_36313788b7d65c73"></a>
## `mpd_lsnprint_signals`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@char` | Destination buffer for the textual list of decimal condition names. † |
| `nmemb` | `int` | Capacity of the status-description destination buffer in characters. † |
| `flags` | `uint32_t` | Condition-bit mask whose enabled names are formatted. † |
| `signal_string` | `const_char_ptr_array_parameter` | Lookup table supplying names for decimal condition bits or signals. † |

**LMX result type:** `int`.

```c
int mpd_lsnprint_signals ( char * dest , int nmemb , uint32_t flags , const char * signal_string [ ] )
```

print signals to buffer, in list form

**Native result:** `int`.

**Call shape [`mpd_lsnprint_signals`](../number.lm2#L6948):**

```lm2
number\decimal\mpdecimal\lsnprint_signals(input_dest input_nmemb input_flags input_signal_string)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [io.c:1539](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=en#line-1539)

Source: [io.c:1537](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/io.c#L1537) · [mpdecimal.h.in:383](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L383)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_93d79bb5ae1d6dfb"></a>
## `mpd_max`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving the greater of a and b. The stored numeric value is replaced by the result. |
| `a` | `@const_mpd_t` | [in] First candidate decimal value. |
| `b` | `@const_mpd_t` | [in] Second candidate decimal value. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_max ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_max`](../number.lm2#L9374):**

```lm2
number\decimal\mpdecimal\max(input_result input_a input_b input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpsignal.c:724](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-724)

Source: [mpdecimal.h.in:622](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L622) · [mpsignal.c:724](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L724) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_a91ab4677f5752cc"></a>
## `mpd_max_mag`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving the selected value with greater magnitude. The stored numeric value is replaced by the result. |
| `a` | `@const_mpd_t` | [in] First candidate compared by magnitude. |
| `b` | `@const_mpd_t` | [in] Second candidate compared by magnitude. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_max_mag ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_max_mag`](../number.lm2#L9384):**

```lm2
number\decimal\mpdecimal\max_mag(input_result input_a input_b input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpsignal.c:732](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-732)

Source: [mpdecimal.h.in:623](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L623) · [mpsignal.c:732](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L732) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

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

**Call shape [`mpd_maxcoeff`](../number.lm2#L10060):**

```lm2
number\decimal\mpdecimal\maxcoeff(input_result input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpsignal.c:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-126)

Source: [mpdecimal.h.in:559](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L559) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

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

**Call shape [`mpd_maxcontext`](../number.lm2#L10947):**

```lm2
number\decimal\mpdecimal\maxcontext(input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [context.c:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=en#line-86)

Source: [mpdecimal.h.in:271](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L271) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_02d329312e25acd8"></a>
## `mpd_min`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving the lesser of a and b. The stored numeric value is replaced by the result. |
| `a` | `@const_mpd_t` | [in] First candidate decimal value. |
| `b` | `@const_mpd_t` | [in] Second candidate decimal value. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_min ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_min`](../number.lm2#L9394):**

```lm2
number\decimal\mpdecimal\min(input_result input_a input_b input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpsignal.c:740](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-740)

Source: [mpdecimal.h.in:624](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L624) · [mpsignal.c:740](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L740) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_f4a3d6c350632d60"></a>
## `mpd_min_mag`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving the selected value with lesser magnitude. The stored numeric value is replaced by the result. |
| `a` | `@const_mpd_t` | [in] First candidate compared by magnitude. |
| `b` | `@const_mpd_t` | [in] Second candidate compared by magnitude. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_min_mag ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_min_mag`](../number.lm2#L9404):**

```lm2
number\decimal\mpdecimal\min_mag(input_result input_a input_b input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpsignal.c:748](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-748)

Source: [mpdecimal.h.in:625](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L625) · [mpsignal.c:748](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L748) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_992d33353bcc8903"></a>
## `mpd_minalloc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |

```c
void mpd_minalloc ( mpd_t * result )
```

Reduce memory size for the coefficient to MPD_MINALLOC. In theory, realloc may fail even when reducing the memory size. But in that case the old memory area is always big enough, so checking for MPD_Malloc_error is not imperative.

**Native result:** `void`.

**Call shape [`mpd_minalloc`](../number.lm2#L10985):**

```lm2
number\decimal\mpdecimal\minalloc(input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:572](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-572)

Source: [mpdecimal.c:565](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L565) · [mpdecimal.h.in:793](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L793) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_ee73ef4823f9361a"></a>
## `mpd_minus`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving the negation of a. The stored numeric value is replaced by the result. |
| `a` | `@const_mpd_t` | [in] Decimal input used to compute the negation of a. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_minus ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_minus`](../number.lm2#L9686):**

```lm2
number\decimal\mpdecimal\minus(input_result input_a input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpsignal.c:756](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-756)

Source: [mpdecimal.h.in:626](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L626) · [mpsignal.c:756](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L756) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_751febe7d1019078"></a>
## `mpd_msd`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `word` | `mpd_uint_t` | Internal coefficient word inspected for parity, extreme decimal digit or decimal digit count. † |

**LMX result type:** `mpd_uint_t`.

```c
mpd_uint_t mpd_msd ( mpd_uint_t word )
```

most significant digit of a word

Most significant digit of a word

**Native result:** `mpd_uint_t`.

**Call shape [`mpd_msd`](../number.lm2#L10555):**

```lm2
number\decimal\mpdecimal\msd(input_word)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-230)

Source: [mpdecimal.c:228](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L228) · [mpdecimal.h.in:683](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L683) · [mpdecimal.h.in:684](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L684)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_e04b279200f89c9e"></a>
## `mpd_msword`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `@const_mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |

**LMX result type:** `mpd_uint_t`.

```c
mpd_uint_t mpd_msword ( const mpd_t * dec )
```

Most significant word

**Native result:** `mpd_uint_t`.

**Call shape [`mpd_msword`](../number.lm2#L10887):**

```lm2
number\decimal\mpdecimal\msword(input_dec)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:222](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-222)

Source: [mpdecimal.c:220](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L220) · [mpdecimal.h.in:681](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L681) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_658171793694bd94"></a>
## `mpd_mul`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination whose value is replaced with a * b, rounded according to ctx. Supply decimal storage such as an object returned by mpd_qnew or mpd_new; its previous numeric value is not an operand. |
| `a` | `@const_mpd_t` | [in] First decimal factor. |
| `b` | `@const_mpd_t` | [in] Second decimal factor. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic settings for precision, exponent limits, rounding and clamp. The operation also ORs its condition flags into ctx.status and invokes the trap handler for conditions selected by ctx.traps. |

```c
void mpd_mul ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_mul`](../number.lm2#L9416):**

```lm2
number\decimal\mpdecimal\mul(input_result input_a input_b input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpsignal.c:764](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-764)

Source: [mpdecimal.h.in:627](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L627) · [mpsignal.c:763](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L763) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203) · [context.c:277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/context.c#L277) · [mpalloc.c:180](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpalloc.c#L180)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_7d4fbb46411386b2"></a>
## `mpd_mul_i32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a * b. The stored numeric value is replaced by the result. |
| `a` | `@const_mpd_t` | [in] First factor. |
| `b` | `int32_t` | [in] Second factor. This entry point receives b as a native integer and converts it to decimal for the arithmetic. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_mul_i32 ( mpd_t * result , const mpd_t * a , int32_t b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_mul_i32`](../number.lm2#L8025):**

```lm2
number\decimal\mpdecimal\mul_i32(input_result input_a input_b input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpsignal.c:780](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-780)

Source: [mpdecimal.h.in:629](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L629) · [mpsignal.c:780](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L780) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_6dfc76af2e264aa9"></a>
## `mpd_mul_i64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a * b. The stored numeric value is replaced by the result. |
| `a` | `@const_mpd_t` | [in] First factor. |
| `b` | `int64_t` | [in] Second factor. This entry point receives b as a native integer and converts it to decimal for the arithmetic. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_mul_i64 ( mpd_t * result , const mpd_t * a , int64_t b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_mul_i64`](../number.lm2#L8140):**

```lm2
number\decimal\mpdecimal\mul_i64(input_result input_a input_b input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpsignal.c:789](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-789)

Source: [mpdecimal.h.in:657](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L657) · [mpsignal.c:789](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L789) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_7163c5353185566f"></a>
## `mpd_mul_ssize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a * b. The stored numeric value is replaced by the result. |
| `a` | `@const_mpd_t` | [in] First factor. |
| `b` | `mpd_ssize_t` | [in] Second factor. This entry point receives b as a native integer and converts it to decimal for the arithmetic. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_mul_ssize ( mpd_t * result , const mpd_t * a , mpd_ssize_t b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_mul_ssize`](../number.lm2#L8311):**

```lm2
number\decimal\mpdecimal\mul_ssize(input_result input_a input_b input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpsignal.c:772](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-772)

Source: [mpdecimal.h.in:628](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L628) · [mpsignal.c:772](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L772) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_1b7c6b1492f30dbf"></a>
## `mpd_mul_u32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a * b. The stored numeric value is replaced by the result. |
| `a` | `@const_mpd_t` | [in] First factor. |
| `b` | `uint32_t` | [in] Second factor. This entry point receives b as a native integer and converts it to decimal for the arithmetic. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_mul_u32 ( mpd_t * result , const mpd_t * a , uint32_t b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_mul_u32`](../number.lm2#L9900):**

```lm2
number\decimal\mpdecimal\mul_u32(input_result input_a input_b input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpsignal.c:806](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-806)

Source: [mpdecimal.h.in:631](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L631) · [mpsignal.c:806](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L806) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_93dce99ed77f0eba"></a>
## `mpd_mul_u64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a * b. The stored numeric value is replaced by the result. |
| `a` | `@const_mpd_t` | [in] First factor. |
| `b` | `uint64_t` | [in] Second factor. This entry point receives b as a native integer and converts it to decimal for the arithmetic. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_mul_u64 ( mpd_t * result , const mpd_t * a , uint64_t b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_mul_u64`](../number.lm2#L10015):**

```lm2
number\decimal\mpdecimal\mul_u64(input_result input_a input_b input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpsignal.c:815](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-815)

Source: [mpdecimal.h.in:658](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L658) · [mpsignal.c:815](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L815) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_8fddc64a4c26fa30"></a>
## `mpd_mul_uint`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a * b. The stored numeric value is replaced by the result. |
| `a` | `@const_mpd_t` | [in] First factor. |
| `b` | `mpd_uint_t` | [in] Second factor. This entry point receives b as a native integer and converts it to decimal for the arithmetic. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_mul_uint ( mpd_t * result , const mpd_t * a , mpd_uint_t b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_mul_uint`](../number.lm2#L8519):**

```lm2
number\decimal\mpdecimal\mul_uint(input_result input_a input_b input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpsignal.c:798](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-798)

Source: [mpdecimal.h.in:630](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L630) · [mpsignal.c:798](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L798) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_a5ecc508be7676bd"></a>
## `mpd_new`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@mpd_context_t` | Decimal arithmetic context: precision, exponent limits, rounding mode, traps and status flags. |

**LMX result type:** `@mpd_t`.

```c
mpd_t * mpd_new ( mpd_context_t * ctx )
```

Allocate new decimal. Caller can check for NULL or MPD_Malloc_error. Raises on error.

**Native result:** `mpd_t *`.

**Call shape [`mpd_new`](../number.lm2#L10926):**

```lm2
number\decimal\mpdecimal\new(input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpalloc.c:189](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpalloc.c&lang=en#line-189)

Source: [mpalloc.c:186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpalloc.c#L186) · [mpdecimal.h.in:786](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L786) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_6ac4f06f9d02a7f7"></a>
## `mpd_next_minus`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving the largest representable decimal smaller than a. The stored numeric value is replaced by the result. |
| `a` | `@const_mpd_t` | [in] Decimal input used to compute the largest representable decimal smaller than a. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_next_minus ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_next_minus`](../number.lm2#L9695):**

```lm2
number\decimal\mpdecimal\next_minus(input_result input_a input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpsignal.c:824](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-824)

Source: [mpdecimal.h.in:632](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L632) · [mpsignal.c:824](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L824) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_0d6b603ec2cf368e"></a>
## `mpd_next_plus`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving the smallest representable decimal larger than a. The stored numeric value is replaced by the result. |
| `a` | `@const_mpd_t` | [in] Decimal input used to compute the smallest representable decimal larger than a. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_next_plus ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_next_plus`](../number.lm2#L9704):**

```lm2
number\decimal\mpdecimal\next_plus(input_result input_a input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpsignal.c:832](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-832)

Source: [mpdecimal.h.in:633](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L633) · [mpsignal.c:832](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L832) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_d674b8be1dd7f132"></a>
## `mpd_next_toward`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving the next representable decimal from a in the direction of b. The stored numeric value is replaced by the result. |
| `a` | `@const_mpd_t` | [in] Starting decimal value. |
| `b` | `@const_mpd_t` | [in] Target value that determines the direction of the representable-number step. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_next_toward ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_next_toward`](../number.lm2#L9426):**

```lm2
number\decimal\mpdecimal\next_toward(input_result input_a input_b input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpsignal.c:840](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-840)

Source: [mpdecimal.h.in:634](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L634) · [mpsignal.c:840](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L840) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_1bc23dd33b6e319e"></a>
## `mpd_or`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving the digitwise logical OR of a and b. The stored numeric value is replaced by the result. |
| `a` | `@const_mpd_t` | [in] First logical decimal operand: nonnegative, exponent zero, and coefficient digits 0 or 1. |
| `b` | `@const_mpd_t` | [in] Second logical decimal operand: nonnegative, exponent zero, and coefficient digits 0 or 1. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_or ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_or`](../number.lm2#L9438):**

```lm2
number\decimal\mpdecimal\or(input_result input_a input_b input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpsignal.c:390](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-390)

Source: [mpdecimal.h.in:589](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L589) · [mpsignal.c:390](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L390) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_a808ad21e2c84351"></a>
## `mpd_parse_fmt_str`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `spec` | `@mpd_spec_t` | Decimal formatting settings: field width, precision, numeric notation, alignment, sign and digit separators. |
| `fmt` | `const_char_ptr` | Format specification parsed into the decimal formatting descriptor. † |
| `caps` | `int` | Default uppercase/lowercase preference for formatting. † |

**LMX result type:** `int`.

```c
int mpd_parse_fmt_str ( mpd_spec_t * spec , const char * fmt , int caps )
```

**Native result:** `int`.

**Call shape [`mpd_parse_fmt_str`](../number.lm2#L7405):**

```lm2
number\decimal\mpdecimal\parse_fmt_str(input_spec input_fmt input_caps)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [io.c:790](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=en#line-790)

Source: [mpdecimal.h.in:373](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L373) · [mpdecimal.h.in:354](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L354)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Scientific notation](https://en.wikipedia.org/wiki/Scientific_notation) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_3cf0f91b99ff1b71"></a>
## `mpd_plus`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a under the context rounding rules. The stored numeric value is replaced by the result. |
| `a` | `@const_mpd_t` | [in] Decimal input used to compute a under the context rounding rules. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_plus ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_plus`](../number.lm2#L9713):**

```lm2
number\decimal\mpdecimal\plus(input_result input_a input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpsignal.c:848](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-848)

Source: [mpdecimal.h.in:635](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L635) · [mpsignal.c:848](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L848) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_0ef0772c3b4bcb54"></a>
## `mpd_pow`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving base raised to exp. The stored numeric value is replaced by the result. |
| `base` | `@const_mpd_t` | [in] Decimal base of the power. |
| `exp` | `@const_mpd_t` | [in] Decimal exponent of the power. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_pow ( mpd_t * result , const mpd_t * base , const mpd_t * exp , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_pow`](../number.lm2#L9520):**

```lm2
number\decimal\mpdecimal\pow(input_result input_base input_exp input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpsignal.c:856](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-856)

Source: [mpdecimal.h.in:636](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L636) · [mpsignal.c:856](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L856) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: pow (related C operation)](https://devdocs.io/c/numeric/math/pow) · [Wikipedia: Exponentiation](https://en.wikipedia.org/wiki/Exponentiation) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_cec3100ecd97d96f"></a>
## `mpd_powmod`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving base raised to exp modulo mod. The stored numeric value is replaced by the result. |
| `base` | `@const_mpd_t` | [in] Decimal base of the power. |
| `exp` | `@const_mpd_t` | [in] Decimal exponent of the power. |
| `mod` | `@const_mpd_t` | [in] Modulus used to reduce the power result; the modular-power operands must be integral values. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_powmod ( mpd_t * result , const mpd_t * base , const mpd_t * exp , const mpd_t * mod , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_powmod`](../number.lm2#L9234):**

```lm2
number\decimal\mpdecimal\powmod(input_result input_base input_exp input_mod input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpsignal.c:864](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-864)

Source: [mpdecimal.h.in:637](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L637) · [mpsignal.c:864](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L864) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Exponentiation](https://en.wikipedia.org/wiki/Exponentiation) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_8aadd68b829eada2"></a>
## `mpd_print`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `@const_mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |

```c
void mpd_print ( const mpd_t * dec )
```

**Native result:** `void`.

**Call shape [`mpd_print`](../number.lm2#L10905):**

```lm2
number\decimal\mpdecimal\print(input_dec)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [io.c:1598](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=en#line-1598)

Source: [mpdecimal.h.in:387](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L387) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_b99290af41e6056e"></a>
## `mpd_qabs`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving the absolute value of a. The stored numeric value is replaced by the result. |
| `a` | `@const_mpd_t` | [in] Decimal input used to compute the absolute value of a. |
| `ctx` | `@const_mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qabs ( mpd_t * result , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )
```

The absolute value of a. If a is negative, the result is the same as the result of the minus operation. Otherwise, the result is the result of the plus operation.

**Native result:** `void`.

**Call shape [`mpd_qabs`](../number.lm2#L8567):**

```lm2
number\decimal\mpdecimal\qabs(input_result input_a input_ctx input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:3291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3291)

Source: [mpdecimal.c:3285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3285) · [mpdecimal.h.in:474](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L474) · [mpdecimal.c:3291](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3291) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_71229a12ce10b866"></a>
## `mpd_qabs_uint`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `@const_mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `status` | `@uint32_t` | Bit-mask accumulator receiving arithmetic, conversion or allocation conditions via bitwise OR. † |

**LMX result type:** `mpd_uint_t`.

```c
mpd_uint_t mpd_qabs_uint ( const mpd_t * dec , uint32_t * status )
```

Same as above, but gets the absolute value, i.e. the sign is ignored.

**Native result:** `mpd_uint_t`.

**Call shape [`mpd_qabs_uint`](../number.lm2#L7223):**

```lm2
number\decimal\mpdecimal\qabs_uint(input_dec input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:1405](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1405)

Source: [mpdecimal.c:1403](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1403) · [mpdecimal.h.in:422](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L422) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_b79dfc9443157755"></a>
## `mpd_qadd`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination whose value is replaced with a + b, rounded according to ctx. Supply decimal storage such as an object returned by mpd_qnew or mpd_new; its previous numeric value is not an operand. |
| `a` | `@const_mpd_t` | [in] First decimal addend. |
| `b` | `@const_mpd_t` | [in] Second decimal addend. |
| `ctx` | `@const_mpd_context_t` | [in] Arithmetic settings used for this result: decimal precision, exponent limits, rounding and clamp mode. This quiet operation reports new conditions through status. |
| `status` | `@uint32_t` | [in,out] Accumulator for decimal arithmetic condition flags raised by this operation, such as rounding, inexactness or division by zero. New bits are ORed into the existing value; start with 0 to collect only this call's conditions. |

```c
void mpd_qadd ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

Add a and b.

**Native result:** `void`.

**Call shape [`mpd_qadd`](../number.lm2#L8931):**

```lm2
number\decimal\mpdecimal\qadd(input_result input_a input_b input_ctx input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:3493](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3493)

Source: [mpdecimal.c:3491](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3491) · [mpdecimal.h.in:488](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L488) · [mpdecimal.c:3492](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3492) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203) · [mpalloc.c:180](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpalloc.c#L180) · [mpdecimal.h.in:216](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L216)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_606e3e1110cf4caa"></a>
## `mpd_qadd_i32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a + b. The stored numeric value is replaced by the result. |
| `a` | `@const_mpd_t` | [in] First addend. |
| `b` | `int32_t` | [in] Second addend. This entry point receives b as a native integer and converts it to decimal for the arithmetic. |
| `ctx` | `@const_mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qadd_i32 ( mpd_t * result , const mpd_t * a , int32_t b , const mpd_context_t * ctx , uint32_t * status )
```

Add decimal and int32_t.

**Native result:** `void`.

**Call shape [`mpd_qadd_i32`](../number.lm2#L7944):**

```lm2
number\decimal\mpdecimal\qadd_i32(input_result input_a input_b input_ctx input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:3611](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3611)

Source: [mpdecimal.c:3609](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3609) · [mpdecimal.h.in:490](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L490) · [mpdecimal.c:3611](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3611) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_883b11bcdea005c4"></a>
## `mpd_qadd_i64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a + b. The stored numeric value is replaced by the result. |
| `a` | `@const_mpd_t` | [in] First addend. |
| `b` | `int64_t` | [in] Second addend. This entry point receives b as a native integer and converts it to decimal for the arithmetic. |
| `ctx` | `@const_mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qadd_i64 ( mpd_t * result , const mpd_t * a , int64_t b , const mpd_context_t * ctx , uint32_t * status )
```

Add decimal and int64_t.

**Native result:** `void`.

**Call shape [`mpd_qadd_i64`](../number.lm2#L8058):**

```lm2
number\decimal\mpdecimal\qadd_i64(input_result input_a input_b input_ctx input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [mpdecimal.c:3628](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3628) · [mpdecimal.c:3644](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3644)

Source: [mpdecimal.c:3626](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3626) · [mpdecimal.h.in:522](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L522) · [mpdecimal.c:3628](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3628) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_e0f96347066959b0"></a>
## `mpd_qadd_ssize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a + b. The stored numeric value is replaced by the result. |
| `a` | `@const_mpd_t` | [in] First addend. |
| `b` | `mpd_ssize_t` | [in] Second addend. This entry point receives b as a native integer and converts it to decimal for the arithmetic. |
| `ctx` | `@const_mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qadd_ssize ( mpd_t * result , const mpd_t * a , mpd_ssize_t b , const mpd_context_t * ctx , uint32_t * status )
```

Add decimal and mpd_ssize_t.

**Native result:** `void`.

**Call shape [`mpd_qadd_ssize`](../number.lm2#L8173):**

```lm2
number\decimal\mpdecimal\qadd_ssize(input_result input_a input_b input_ctx input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:3555](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3555)

Source: [mpdecimal.c:3553](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3553) · [mpdecimal.h.in:489](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L489) · [mpdecimal.c:3555](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3555) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_ddd8e28f7c76f34b"></a>
## `mpd_qadd_u32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a + b. The stored numeric value is replaced by the result. |
| `a` | `@const_mpd_t` | [in] First addend. |
| `b` | `uint32_t` | [in] Second addend. This entry point receives b as a native integer and converts it to decimal for the arithmetic. |
| `ctx` | `@const_mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qadd_u32 ( mpd_t * result , const mpd_t * a , uint32_t b , const mpd_context_t * ctx , uint32_t * status )
```

Add decimal and uint32_t.

**Native result:** `void`.

**Call shape [`mpd_qadd_u32`](../number.lm2#L9819):**

```lm2
number\decimal\mpdecimal\qadd_u32(input_result input_a input_b input_ctx input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:3619](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3619)

Source: [mpdecimal.c:3617](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3617) · [mpdecimal.h.in:492](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L492) · [mpdecimal.c:3619](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3619) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_3ca6baf373ac8d93"></a>
## `mpd_qadd_u64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a + b. The stored numeric value is replaced by the result. |
| `a` | `@const_mpd_t` | [in] First addend. |
| `b` | `uint64_t` | [in] Second addend. This entry point receives b as a native integer and converts it to decimal for the arithmetic. |
| `ctx` | `@const_mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qadd_u64 ( mpd_t * result , const mpd_t * a , uint64_t b , const mpd_context_t * ctx , uint32_t * status )
```

Add decimal and uint64_t.

**Native result:** `void`.

**Call shape [`mpd_qadd_u64`](../number.lm2#L9933):**

```lm2
number\decimal\mpdecimal\qadd_u64(input_result input_a input_b input_ctx input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [mpdecimal.c:3636](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3636) · [mpdecimal.c:3658](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3658)

Source: [mpdecimal.c:3634](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3634) · [mpdecimal.h.in:523](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L523) · [mpdecimal.c:3636](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3636) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_b0dfb4fa5a0cb834"></a>
## `mpd_qadd_uint`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a + b. The stored numeric value is replaced by the result. |
| `a` | `@const_mpd_t` | [in] First addend. |
| `b` | `mpd_uint_t` | [in] Second addend. This entry point receives b as a native integer and converts it to decimal for the arithmetic. |
| `ctx` | `@const_mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qadd_uint ( mpd_t * result , const mpd_t * a , mpd_uint_t b , const mpd_context_t * ctx , uint32_t * status )
```

Add decimal and mpd_uint_t.

**Native result:** `void`.

**Call shape [`mpd_qadd_uint`](../number.lm2#L8437):**

```lm2
number\decimal\mpdecimal\qadd_uint(input_result input_a input_b input_ctx input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:3569](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3569)

Source: [mpdecimal.c:3567](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3567) · [mpdecimal.h.in:491](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L491) · [mpdecimal.c:3569](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3569) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_4f79ca6e450aac40"></a>
## `mpd_qand`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving the digitwise logical AND of a and b. The stored numeric value is replaced by the result. |
| `a` | `@const_mpd_t` | [in] First logical decimal operand: nonnegative, exponent zero, and coefficient digits 0 or 1. |
| `b` | `@const_mpd_t` | [in] Second logical decimal operand: nonnegative, exponent zero, and coefficient digits 0 or 1. |
| `ctx` | `@const_mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qand ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

Logical And

**Native result:** `void`.

**Call shape [`mpd_qand`](../number.lm2#L8946):**

```lm2
number\decimal\mpdecimal\qand(input_result input_a input_b input_ctx input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:2679](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2679)

Source: [mpdecimal.c:2677](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L2677) · [mpdecimal.h.in:445](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L445) · [mpdecimal.c:2679](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L2679) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_e5c59dd6791dd0ee"></a>
## `mpd_qceil`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving the least integral value not less than a. The stored numeric value is replaced by the result. |
| `a` | `@const_mpd_t` | [in] Decimal input used to compute the least integral value not less than a. |
| `ctx` | `@const_mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qceil ( mpd_t * result , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `void`.

**Call shape [`mpd_qceil`](../number.lm2#L8578):**

```lm2
number\decimal\mpdecimal\qceil(input_result input_a input_ctx input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:7519](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-7519)

Source: [mpdecimal.h.in:472](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L472) · [mpdecimal.c:7519](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L7519) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: ceil (related C operation)](https://devdocs.io/c/numeric/math/ceil) · [Wikipedia: Rounding](https://en.wikipedia.org/wiki/Rounding) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_670008978d38ee2a"></a>
## `mpd_qcheck_nan`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `nanresult` | `@mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `a` | `@const_mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `ctx` | `@const_mpd_context_t` | Decimal arithmetic context: precision, exponent limits, rounding mode, traps and status flags. |
| `status` | `@uint32_t` | Bit-mask accumulator receiving arithmetic, conversion or allocation conditions via bitwise OR. † |

**LMX result type:** `int`.

```c
int mpd_qcheck_nan ( mpd_t * nanresult , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )
```

quiet functions

Check if the operand is NaN, copy to result and return 1 if this is
the case. Copying can fail since NaNs are allowed to have a payload that
does not fit in MPD_MINALLOC.

**Native result:** `int`.

**Call shape [`mpd_qcheck_nan`](../number.lm2#L8548):**

```lm2
number\decimal\mpdecimal\qcheck_nan(input_nanresult input_a input_ctx input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:1622](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1622)

Source: [mpdecimal.c:1616](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1616) · [mpdecimal.h.in:431](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L431) · [mpdecimal.h.in:432](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L432) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_bcc60070c8ec89c0"></a>
## `mpd_qcheck_nans`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `nanresult` | `@mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `a` | `@const_mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `b` | `@const_mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `ctx` | `@const_mpd_context_t` | Decimal arithmetic context: precision, exponent limits, rounding mode, traps and status flags. |
| `status` | `@uint32_t` | Bit-mask accumulator receiving arithmetic, conversion or allocation conditions via bitwise OR. † |

**LMX result type:** `int`.

```c
int mpd_qcheck_nans ( mpd_t * nanresult , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

Check if either operand is NaN, copy to result and return 1 if this is the case. Copying can fail since NaNs are allowed to have a payload that does not fit in MPD_MINALLOC.

**Native result:** `int`.

**Call shape [`mpd_qcheck_nans`](../number.lm2#L8812):**

```lm2
number\decimal\mpdecimal\qcheck_nans(input_nanresult input_a input_b input_ctx input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:1641](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1641)

Source: [mpdecimal.c:1635](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1635) · [mpdecimal.h.in:433](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L433) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_020356dd5cf38d5f"></a>
## `mpd_qcmp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `b` | `@const_mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `status` | `@uint32_t` | Bit-mask accumulator receiving arithmetic, conversion or allocation conditions via bitwise OR. † |

**LMX result type:** `int`.

```c
int mpd_qcmp ( const mpd_t * a , const mpd_t * b , uint32_t * status )
```

Compare two values and return an integer result.

**Native result:** `int`.

**Call shape [`mpd_qcmp`](../number.lm2#L7085):**

```lm2
number\decimal\mpdecimal\qcmp(input_a input_b input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:2326](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2326)

Source: [mpdecimal.c:2324](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L2324) · [mpdecimal.h.in:460](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L460) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_7f9ce503b5d41254"></a>
## `mpd_qcompare`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `a` | `@const_mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `b` | `@const_mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `ctx` | `@const_mpd_context_t` | Decimal arithmetic context: precision, exponent limits, rounding mode, traps and status flags. |
| `status` | `@uint32_t` | Bit-mask accumulator receiving arithmetic, conversion or allocation conditions via bitwise OR. † |

**LMX result type:** `int`.

```c
int mpd_qcompare ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

Compare a and b, convert the usual integer result to a decimal and store it in 'result'. For convenience, the integer result of the comparison is returned. Comparisons involving NaNs return NaN/INT_MAX.

**Native result:** `int`.

**Call shape [`mpd_qcompare`](../number.lm2#L8898):**

```lm2
number\decimal\mpdecimal\qcompare(input_result input_a input_b input_ctx input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:2344](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2344)

Source: [mpdecimal.c:2338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L2338) · [mpdecimal.h.in:461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L461) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_efb7fa4825a621ec"></a>
## `mpd_qcompare_signal`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `a` | `@const_mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `b` | `@const_mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `ctx` | `@const_mpd_context_t` | Decimal arithmetic context: precision, exponent limits, rounding mode, traps and status flags. |
| `status` | `@uint32_t` | Bit-mask accumulator receiving arithmetic, conversion or allocation conditions via bitwise OR. † |

**LMX result type:** `int`.

```c
int mpd_qcompare_signal ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

Same as mpd_compare(), but signal for all NaNs, i.e. also for quiet NaNs.

**Native result:** `int`.

**Call shape [`mpd_qcompare_signal`](../number.lm2#L8909):**

```lm2
number\decimal\mpdecimal\qcompare_signal(input_result input_a input_b input_ctx input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:2362](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2362)

Source: [mpdecimal.c:2360](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L2360) · [mpdecimal.h.in:462](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L462) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_9b320d3db0ab648d"></a>
## `mpd_qcopy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a. The stored numeric value is replaced by the result. |
| `a` | `@const_mpd_t` | [in] Source decimal value to copy. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

**LMX result type:** `int`.

```c
int mpd_qcopy ( mpd_t * result , const mpd_t * a , uint32_t * status )
```

Copy a decimal. In case of an error, status is set to MPD_Malloc_error.

**Native result:** `int`.

**Call shape [`mpd_qcopy`](../number.lm2#L9777):**

```lm2
number\decimal\mpdecimal\qcopy(input_result input_a input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:2001](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2001)

Source: [mpdecimal.c:1997](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1997) · [mpdecimal.h.in:438](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L438) · [mpdecimal.c:2001](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L2001) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_c5a62eca2e305b12"></a>
## `mpd_qcopy_abs`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving the absolute value of a. The stored numeric value is replaced by the result. |
| `a` | `@const_mpd_t` | [in] Source decimal value to copy. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

**LMX result type:** `int`.

```c
int mpd_qcopy_abs ( mpd_t * result , const mpd_t * a , uint32_t * status )
```

Copy a decimal and set the sign to positive. In case of an error, the status is set to MPD_Malloc_error.

**Native result:** `int`.

**Call shape [`mpd_qcopy_abs`](../number.lm2#L9787):**

```lm2
number\decimal\mpdecimal\qcopy_abs(input_result input_a input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:2080](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2080)

Source: [mpdecimal.c:2075](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L2075) · [mpdecimal.h.in:441](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L441) · [mpdecimal.c:2080](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L2080) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_8659fee3d7ef72f3"></a>
## `mpd_qcopy_cxx`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `a` | `@const_mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |

**LMX result type:** `int`.

```c
int mpd_qcopy_cxx ( mpd_t * result , const mpd_t * a )
```

Same as mpd_qcopy, but do not set the result to NaN on failure.

**Native result:** `int`.

**Call shape [`mpd_qcopy_cxx`](../number.lm2#L7904):**

```lm2
number\decimal\mpdecimal\qcopy_cxx(input_result input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:2020](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2020)

Source: [mpdecimal.c:2018](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L2018) · [mpdecimal.h.in:439](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L439) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_75203af1e97af0bd"></a>
## `mpd_qcopy_negate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a with its sign reversed. The stored numeric value is replaced by the result. |
| `a` | `@const_mpd_t` | [in] Source decimal value to copy. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

**LMX result type:** `int`.

```c
int mpd_qcopy_negate ( mpd_t * result , const mpd_t * a , uint32_t * status )
```

Copy a decimal and negate the sign. In case of an error, the status is set to MPD_Malloc_error.

**Native result:** `int`.

**Call shape [`mpd_qcopy_negate`](../number.lm2#L9797):**

```lm2
number\decimal\mpdecimal\qcopy_negate(input_result input_a input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:2094](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2094)

Source: [mpdecimal.c:2089](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L2089) · [mpdecimal.h.in:442](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L442) · [mpdecimal.c:2094](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L2094) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_149f4d77a49a1627"></a>
## `mpd_qcopy_sign`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving the value of a with the sign of b. The stored numeric value is replaced by the result. |
| `a` | `@const_mpd_t` | [in] Source decimal value to copy. |
| `b` | `@const_mpd_t` | [in] Decimal value supplying only the sign of the copied result. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

**LMX result type:** `int`.

```c
int mpd_qcopy_sign ( mpd_t * result , const mpd_t * a , const mpd_t * b , uint32_t * status )
```

Copy a decimal, setting the sign of the first operand to the sign of the second operand. In case of an error, the status is set to MPD_Malloc_error.

**Native result:** `int`.

**Call shape [`mpd_qcopy_sign`](../number.lm2#L9540):**

```lm2
number\decimal\mpdecimal\qcopy_sign(input_result input_a input_b input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:2108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2108)

Source: [mpdecimal.c:2103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L2103) · [mpdecimal.h.in:443](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L443) · [mpdecimal.c:2108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L2108) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_675e1a28f6926ab4"></a>
## `mpd_qdiv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `q` | `@mpd_t` | [out] Initialized decimal destination whose value is replaced with a / b, rounded according to ctx. Supply decimal storage such as an object returned by mpd_qnew or mpd_new; its previous numeric value is not an operand. |
| `a` | `@const_mpd_t` | [in] Decimal dividend: the numerator of the quotient. |
| `b` | `@const_mpd_t` | [in] Decimal divisor: the denominator of the quotient; zero is handled by the decimal arithmetic status rules. |
| `ctx` | `@const_mpd_context_t` | [in] Arithmetic settings used for this result: decimal precision, exponent limits, rounding and clamp mode. This quiet operation reports new conditions through status. |
| `status` | `@uint32_t` | [in,out] Accumulator for decimal arithmetic condition flags raised by this operation, such as rounding, inexactness or division by zero. New bits are ORed into the existing value; start with 0 to collect only this call's conditions. |

```c
void mpd_qdiv ( mpd_t * q , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

Divide a by b.

**Native result:** `void`.

**Call shape [`mpd_qdiv`](../number.lm2#L8835):**

```lm2
number\decimal\mpdecimal\qdiv(input_q input_a input_b input_ctx input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:3877](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3877)

Source: [mpdecimal.c:3875](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3875) · [mpdecimal.h.in:504](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L504) · [mpdecimal.c:3876](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3876) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203) · [mpalloc.c:180](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpalloc.c#L180) · [mpdecimal.h.in:216](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L216)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_ff9f4e346eb8a039"></a>
## `mpd_qdiv_i32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a / b. The stored numeric value is replaced by the result. |
| `a` | `@const_mpd_t` | [in] Dividend (numerator). |
| `b` | `int32_t` | [in] Divisor (denominator). This entry point receives b as a native integer and converts it to decimal for the arithmetic. |
| `ctx` | `@const_mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qdiv_i32 ( mpd_t * result , const mpd_t * a , int32_t b , const mpd_context_t * ctx , uint32_t * status )
```

Divide decimal by int32_t.

**Native result:** `void`.

**Call shape [`mpd_qdiv_i32`](../number.lm2#L7958):**

```lm2
number\decimal\mpdecimal\qdiv_i32(input_result input_a input_b input_ctx input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:4219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-4219)

Source: [mpdecimal.c:4217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L4217) · [mpdecimal.h.in:506](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L506) · [mpdecimal.c:4219](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L4219) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_ca1392721b2366b2"></a>
## `mpd_qdiv_i64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a / b. The stored numeric value is replaced by the result. |
| `a` | `@const_mpd_t` | [in] Dividend (numerator). |
| `b` | `int64_t` | [in] Divisor (denominator). This entry point receives b as a native integer and converts it to decimal for the arithmetic. |
| `ctx` | `@const_mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qdiv_i64 ( mpd_t * result , const mpd_t * a , int64_t b , const mpd_context_t * ctx , uint32_t * status )
```

Divide decimal by int64_t.

**Native result:** `void`.

**Call shape [`mpd_qdiv_i64`](../number.lm2#L8072):**

```lm2
number\decimal\mpdecimal\qdiv_i64(input_result input_a input_b input_ctx input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [mpdecimal.c:4236](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-4236) · [mpdecimal.c:4252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-4252)

Source: [mpdecimal.c:4234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L4234) · [mpdecimal.h.in:528](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L528) · [mpdecimal.c:4236](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L4236) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_016297d8bbf3779c"></a>
## `mpd_qdiv_ssize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a / b. The stored numeric value is replaced by the result. |
| `a` | `@const_mpd_t` | [in] Dividend (numerator). |
| `b` | `mpd_ssize_t` | [in] Divisor (denominator). This entry point receives b as a native integer and converts it to decimal for the arithmetic. |
| `ctx` | `@const_mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qdiv_ssize ( mpd_t * result , const mpd_t * a , mpd_ssize_t b , const mpd_context_t * ctx , uint32_t * status )
```

Divide decimal by mpd_ssize_t.

**Native result:** `void`.

**Call shape [`mpd_qdiv_ssize`](../number.lm2#L8187):**

```lm2
number\decimal\mpdecimal\qdiv_ssize(input_result input_a input_b input_ctx input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:4191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-4191)

Source: [mpdecimal.c:4189](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L4189) · [mpdecimal.h.in:505](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L505) · [mpdecimal.c:4191](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L4191) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_db968b725c18c373"></a>
## `mpd_qdiv_u32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a / b. The stored numeric value is replaced by the result. |
| `a` | `@const_mpd_t` | [in] Dividend (numerator). |
| `b` | `uint32_t` | [in] Divisor (denominator). This entry point receives b as a native integer and converts it to decimal for the arithmetic. |
| `ctx` | `@const_mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qdiv_u32 ( mpd_t * result , const mpd_t * a , uint32_t b , const mpd_context_t * ctx , uint32_t * status )
```

Divide decimal by uint32_t.

**Native result:** `void`.

**Call shape [`mpd_qdiv_u32`](../number.lm2#L9833):**

```lm2
number\decimal\mpdecimal\qdiv_u32(input_result input_a input_b input_ctx input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:4227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-4227)

Source: [mpdecimal.c:4225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L4225) · [mpdecimal.h.in:508](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L508) · [mpdecimal.c:4227](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L4227) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_efb3d7b071d5a085"></a>
## `mpd_qdiv_u64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a / b. The stored numeric value is replaced by the result. |
| `a` | `@const_mpd_t` | [in] Dividend (numerator). |
| `b` | `uint64_t` | [in] Divisor (denominator). This entry point receives b as a native integer and converts it to decimal for the arithmetic. |
| `ctx` | `@const_mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qdiv_u64 ( mpd_t * result , const mpd_t * a , uint64_t b , const mpd_context_t * ctx , uint32_t * status )
```

Divide decimal by uint64_t.

**Native result:** `void`.

**Call shape [`mpd_qdiv_u64`](../number.lm2#L9947):**

```lm2
number\decimal\mpdecimal\qdiv_u64(input_result input_a input_b input_ctx input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [mpdecimal.c:4244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-4244) · [mpdecimal.c:4266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-4266)

Source: [mpdecimal.c:4242](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L4242) · [mpdecimal.h.in:529](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L529) · [mpdecimal.c:4244](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L4244) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_e3cb76cb8e47cd87"></a>
## `mpd_qdiv_uint`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a / b. The stored numeric value is replaced by the result. |
| `a` | `@const_mpd_t` | [in] Dividend (numerator). |
| `b` | `mpd_uint_t` | [in] Divisor (denominator). This entry point receives b as a native integer and converts it to decimal for the arithmetic. |
| `ctx` | `@const_mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qdiv_uint ( mpd_t * result , const mpd_t * a , mpd_uint_t b , const mpd_context_t * ctx , uint32_t * status )
```

Divide decimal by mpd_uint_t.

**Native result:** `void`.

**Call shape [`mpd_qdiv_uint`](../number.lm2#L8451):**

```lm2
number\decimal\mpdecimal\qdiv_uint(input_result input_a input_b input_ctx input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:4205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-4205)

Source: [mpdecimal.c:4203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L4203) · [mpdecimal.h.in:507](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L507) · [mpdecimal.c:4205](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L4205) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_6bf299916a8ad17c"></a>
## `mpd_qdivint`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `q` | `@mpd_t` | [out] Initialized decimal destination receiving the integer quotient of a / b. The stored numeric value is replaced by the result. |
| `a` | `@const_mpd_t` | [in] Dividend. |
| `b` | `@const_mpd_t` | [in] Divisor. |
| `ctx` | `@const_mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qdivint ( mpd_t * q , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `void`.

**Call shape [`mpd_qdivint`](../number.lm2#L8847):**

```lm2
number\decimal\mpdecimal\qdivint(input_q input_a input_b input_ctx input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:4147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-4147)

Source: [mpdecimal.h.in:509](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L509) · [mpdecimal.c:4147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L4147) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_340202c4d1e70c89"></a>
## `mpd_qdivmod`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `q` | `@mpd_t` | [out] Initialized decimal destination for the integer quotient. |
| `r` | `@mpd_t` | [out] Initialized decimal destination for the remainder. |
| `a` | `@const_mpd_t` | [in] Dividend used for both quotient and remainder. |
| `b` | `@const_mpd_t` | [in] Divisor used for both quotient and remainder. |
| `ctx` | `@const_mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qdivmod ( mpd_t * q , mpd_t * r , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

Integer division with remainder.

**Native result:** `void`.

**Call shape [`mpd_qdivmod`](../number.lm2#L10082):**

```lm2
number\decimal\mpdecimal\qdivmod(input_q input_r input_a input_b input_ctx input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:4094](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-4094)

Source: [mpdecimal.c:4092](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L4092) · [mpdecimal.h.in:512](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L512) · [mpdecimal.c:4094](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L4094) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_aef3fb57ade467d9"></a>
## `mpd_qexp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving the natural exponential of a. The stored numeric value is replaced by the result. |
| `a` | `@const_mpd_t` | [in] Decimal input used to compute the natural exponential of a. |
| `ctx` | `@const_mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qexp ( mpd_t * result , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )
```

exp(a)

**Native result:** `void`.

**Call shape [`mpd_qexp`](../number.lm2#L8590):**

```lm2
number\decimal\mpdecimal\qexp(input_result input_a input_ctx input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:4494](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-4494)

Source: [mpdecimal.c:4492](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L4492) · [mpdecimal.h.in:515](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L515) · [mpdecimal.c:4494](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L4494) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: exp (related C operation)](https://devdocs.io/c/numeric/math/exp) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_9647db99b3d1b28f"></a>
## `mpd_qexport_u16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rdata` | `@@uint16_t` | Address of the output digit-array pointer; export fills the array with digits in the selected radix. † |
| `rlen` | `size_t` | Available output array length measured in uint16_t or uint32_t digits. † |
| `base` | `uint32_t` | Radix used for the external unsigned-digit representation. † |
| `src` | `@const_mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `status` | `@uint32_t` | Bit-mask accumulator receiving arithmetic, conversion or allocation conditions via bitwise OR. † |

**LMX result type:** `size_t`.

```c
size_t mpd_qexport_u16 ( uint16_t * * rdata , size_t rlen , uint32_t base , const mpd_t * src , uint32_t * status )
```

Convert an integer mpd_t to a multiprecision integer with base <= 2**16. The least significant word of the result is (*rdata)[0].

If rdata is NULL, space is allocated by the function and rlen is irrelevant.
In case of an error any allocated storage is freed and rdata is set back to
NULL.

If rdata is non-NULL, it MUST be allocated by one of libmpdec's allocation
functions and rlen MUST be correct. If necessary, the function will resize
rdata. In case of an error the caller must free rdata.

**Result:** In case of success, the exact length of rdata, SIZE_MAX
otherwise.

**Call shape [`mpd_qexport_u16`](../number.lm2#L10352):**

```lm2
number\decimal\mpdecimal\qexport_u16(input_rdata input_rlen input_base input_src input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:8522](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-8522)

Source: [mpdecimal.c:8506](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L8506) · [mpdecimal.h.in:540](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L540) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_0805eaa8914e5267"></a>
## `mpd_qexport_u32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rdata` | `@@uint32_t` | Address of the output digit-array pointer; export fills the array with digits in the selected radix. † |
| `rlen` | `size_t` | Available output array length measured in uint16_t or uint32_t digits. † |
| `base` | `uint32_t` | Radix used for the external unsigned-digit representation. † |
| `src` | `@const_mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `status` | `@uint32_t` | Bit-mask accumulator receiving arithmetic, conversion or allocation conditions via bitwise OR. † |

**LMX result type:** `size_t`.

```c
size_t mpd_qexport_u32 ( uint32_t * * rdata , size_t rlen , uint32_t base , const mpd_t * src , uint32_t * status )
```

Convert an integer mpd_t to a multiprecision integer with base<=UINT32_MAX. The least significant word of the result is (*rdata)[0].

If rdata is NULL, space is allocated by the function and rlen is irrelevant.
In case of an error any allocated storage is freed and rdata is set back to
NULL.

If rdata is non-NULL, it MUST be allocated by one of libmpdec's allocation
functions and rlen MUST be correct. If necessary, the function will resize
rdata. In case of an error the caller must free rdata.

**Result:** In case of success, the exact length of rdata, SIZE_MAX
otherwise.

**Call shape [`mpd_qexport_u32`](../number.lm2#L10392):**

```lm2
number\decimal\mpdecimal\qexport_u32(input_rdata input_rlen input_base input_src input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:8601](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-8601)

Source: [mpdecimal.c:8585](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L8585) · [mpdecimal.h.in:542](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L542) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_b2f41b533db33542"></a>
## `mpd_qfinalize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [in,out] Existing decimal result to round and adjust to the context precision, exponent limits and clamping rules. |
| `ctx` | `@const_mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qfinalize ( mpd_t * result , const mpd_context_t * ctx , uint32_t * status )
```

Finalize all operations.

**Native result:** `void`.

**Call shape [`mpd_qfinalize`](../number.lm2#L7882):**

```lm2
number\decimal\mpdecimal\qfinalize(input_result input_ctx input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:1965](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1965)

Source: [mpdecimal.c:1963](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1963) · [mpdecimal.h.in:434](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L434) · [mpdecimal.c:1965](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1965) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_093dd491fc821701"></a>
## `mpd_qfloor`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving the greatest integral value not greater than a. The stored numeric value is replaced by the result. |
| `a` | `@const_mpd_t` | [in] Decimal input used to compute the greatest integral value not greater than a. |
| `ctx` | `@const_mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qfloor ( mpd_t * result , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `void`.

**Call shape [`mpd_qfloor`](../number.lm2#L8601):**

```lm2
number\decimal\mpdecimal\qfloor(input_result input_a input_ctx input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:7502](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-7502)

Source: [mpdecimal.h.in:471](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L471) · [mpdecimal.c:7502](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L7502) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: floor (related C operation)](https://devdocs.io/c/numeric/math/floor) · [Wikipedia: Rounding](https://en.wikipedia.org/wiki/Rounding) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_ec520e2df1f1eab2"></a>
## `mpd_qfma`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a * b + c with one final rounding. The stored numeric value is replaced by the result. |
| `a` | `@const_mpd_t` | [in] First multiplicative operand. |
| `b` | `@const_mpd_t` | [in] Second multiplicative operand. |
| `c` | `@const_mpd_t` | [in] Value added to the exact product before the final rounding. |
| `ctx` | `@const_mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qfma ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_t * c , const mpd_context_t * ctx , uint32_t * status )
```

Fused multiply-add: (a * b) + c, with a single final rounding.

**Native result:** `void`.

**Call shape [`mpd_qfma`](../number.lm2#L9173):**

```lm2
number\decimal\mpdecimal\qfma(input_result input_a input_b input_c input_ctx input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:4635](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-4635)

Source: [mpdecimal.c:4633](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L4633) · [mpdecimal.h.in:503](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L503) · [mpdecimal.c:4635](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L4635) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_9debdd19922f91b2"></a>
## `mpd_qformat`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `@const_mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `fmt` | `const_char_ptr` | Format string describing the conversion of values to or from text. † |
| `ctx` | `@const_mpd_context_t` | Decimal arithmetic context: precision, exponent limits, rounding mode, traps and status flags. |
| `status` | `@uint32_t` | Bit-mask accumulator receiving arithmetic, conversion or allocation conditions via bitwise OR. † |

**LMX result type:** `@char`.

```c
char * mpd_qformat ( const mpd_t * dec , const char * fmt , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `char *`.

**Call shape [`mpd_qformat`](../number.lm2#L6965):**

```lm2
number\decimal\mpdecimal\qformat(input_dec input_fmt input_ctx input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [io.c:1413](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=en#line-1413)

Source: [mpdecimal.h.in:375](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L375) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Scientific notation](https://en.wikipedia.org/wiki/Scientific_notation) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_decd3c79bbfa1a25"></a>
## `mpd_qformat_spec`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `@const_mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `spec` | `@const_mpd_spec_t` | Decimal formatting settings: field width, precision, numeric notation, alignment, sign and digit separators. |
| `ctx` | `@const_mpd_context_t` | Decimal arithmetic context: precision, exponent limits, rounding mode, traps and status flags. |
| `status` | `@uint32_t` | Bit-mask accumulator receiving arithmetic, conversion or allocation conditions via bitwise OR. † |

**LMX result type:** `@char`.

```c
char * mpd_qformat_spec ( const mpd_t * dec , const mpd_spec_t * spec , const mpd_context_t * ctx , uint32_t * status )
```

Return the string representation of an mpd_t, formatted according to 'spec'. The format specification is assumed to be valid. Memory errors are indicated as usual. This function is quiet.

**Native result:** `char *`.

**Call shape [`mpd_qformat_spec`](../number.lm2#L7055):**

```lm2
number\decimal\mpdecimal\qformat_spec(input_dec input_spec input_ctx input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [io.c:1256](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=en#line-1256)

Source: [io.c:1250](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/io.c#L1250) · [mpdecimal.h.in:374](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L374) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300) · [mpdecimal.h.in:354](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L354)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Scientific notation](https://en.wikipedia.org/wiki/Scientific_notation) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_9e35051f12bc7545"></a>
## `mpd_qget_i32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `@const_mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `status` | `@uint32_t` | Bit-mask accumulator receiving arithmetic, conversion or allocation conditions via bitwise OR. † |

**LMX result type:** `int32_t`.

```c
int32_t mpd_qget_i32 ( const mpd_t * dec , uint32_t * status )
```

quietly get an int32_t from a decimal

**Native result:** `int32_t`.

**Call shape [`mpd_qget_i32`](../number.lm2#L7187):**

```lm2
number\decimal\mpdecimal\qget_i32(input_dec input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [mpdecimal.c:1557](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1557) · [mpdecimal.c:1605](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1605)

Source: [mpdecimal.c:1555](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1555) · [mpdecimal.h.in:424](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L424) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_41254ebc3e87e90a"></a>
## `mpd_qget_i64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `@const_mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `status` | `@uint32_t` | Bit-mask accumulator receiving arithmetic, conversion or allocation conditions via bitwise OR. † |

**LMX result type:** `int64_t`.

```c
int64_t mpd_qget_i64 ( const mpd_t * dec , uint32_t * status )
```

quietly get an int64_t from a decimal

**Native result:** `int64_t`.

**Call shape [`mpd_qget_i64`](../number.lm2#L7199):**

```lm2
number\decimal\mpdecimal\qget_i64(input_dec input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [mpdecimal.c:1531](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1531) · [mpdecimal.c:1587](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1587)

Source: [mpdecimal.c:1529](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1529) · [mpdecimal.h.in:427](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L427) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_17241ea38e45538a"></a>
## `mpd_qget_ssize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `@const_mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `status` | `@uint32_t` | Bit-mask accumulator receiving arithmetic, conversion or allocation conditions via bitwise OR. † |

**LMX result type:** `mpd_ssize_t`.

```c
mpd_ssize_t mpd_qget_ssize ( const mpd_t * dec , uint32_t * status )
```

quietly get a C integer type from an mpd_t

quietly get an mpd_ssize_t from a decimal

**Native result:** `mpd_ssize_t`.

**Call shape [`mpd_qget_ssize`](../number.lm2#L7211):**

```lm2
number\decimal\mpdecimal\qget_ssize(input_dec input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:1412](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1412)

Source: [mpdecimal.c:1410](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1410) · [mpdecimal.h.in:419](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L419) · [mpdecimal.h.in:420](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L420) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_dc79ed094fd93a9a"></a>
## `mpd_qget_u32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `@const_mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `status` | `@uint32_t` | Bit-mask accumulator receiving arithmetic, conversion or allocation conditions via bitwise OR. † |

**LMX result type:** `uint32_t`.

```c
uint32_t mpd_qget_u32 ( const mpd_t * dec , uint32_t * status )
```

quietly get a uint32_t from a decimal

**Native result:** `uint32_t`.

**Call shape [`mpd_qget_u32`](../number.lm2#L7242):**

```lm2
number\decimal\mpdecimal\qget_u32(input_dec input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [mpdecimal.c:1538](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1538) · [mpdecimal.c:1598](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1598)

Source: [mpdecimal.c:1536](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1536) · [mpdecimal.h.in:425](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L425) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_e1fc065c9085093b"></a>
## `mpd_qget_u64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `@const_mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `status` | `@uint32_t` | Bit-mask accumulator receiving arithmetic, conversion or allocation conditions via bitwise OR. † |

**LMX result type:** `uint64_t`.

```c
uint64_t mpd_qget_u64 ( const mpd_t * dec , uint32_t * status )
```

quietly get a uint64_t from a decimal

**Native result:** `uint64_t`.

**Call shape [`mpd_qget_u64`](../number.lm2#L7254):**

```lm2
number\decimal\mpdecimal\qget_u64(input_dec input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [mpdecimal.c:1524](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1524) · [mpdecimal.c:1577](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1577)

Source: [mpdecimal.c:1522](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1522) · [mpdecimal.h.in:428](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L428) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_d90f35955c7ddbdf"></a>
## `mpd_qget_uint`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `@const_mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `status` | `@uint32_t` | Bit-mask accumulator receiving arithmetic, conversion or allocation conditions via bitwise OR. † |

**LMX result type:** `mpd_uint_t`.

```c
mpd_uint_t mpd_qget_uint ( const mpd_t * dec , uint32_t * status )
```

Sets Invalid_operation for: - specials - negative numbers (except negative zero) - non-integers - overflow

**Native result:** `mpd_uint_t`.

**Call shape [`mpd_qget_uint`](../number.lm2#L7230):**

```lm2
number\decimal\mpdecimal\qget_uint(input_dec input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:1398](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1398)

Source: [mpdecimal.c:1390](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1390) · [mpdecimal.h.in:421](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L421) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_28e1cc46235459ac"></a>
## `mpd_qimport_u16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `srcdata` | `const_uint16_t_ptr` | Source array of unsigned digits in the supplied radix, least significant first. † |
| `srclen` | `size_t` | Number of source radix digits in srcdata. † |
| `srcsign` | `uint8_t` | Sign to attach to the imported magnitude. † |
| `srcbase` | `uint32_t` | Radix used for the external unsigned-digit representation. † |
| `ctx` | `@const_mpd_context_t` | Decimal arithmetic context: precision, exponent limits, rounding mode, traps and status flags. |
| `status` | `@uint32_t` | Bit-mask accumulator receiving arithmetic, conversion or allocation conditions via bitwise OR. † |

```c
void mpd_qimport_u16 ( mpd_t * result , const uint16_t * srcdata , size_t srclen , uint8_t srcsign , uint32_t srcbase , const mpd_context_t * ctx , uint32_t * status )
```

Converts a multiprecision integer with base <= UINT16_MAX+1 to an mpd_t. The least significant word of the source is srcdata[0].

**Native result:** `void`.

**Call shape [`mpd_qimport_u16`](../number.lm2#L7482):**

```lm2
number\decimal\mpdecimal\qimport_u16(input_result input_srcdata input_srclen input_srcsign input_srcbase input_ctx input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:8684](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-8684)

Source: [mpdecimal.c:8679](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L8679) · [mpdecimal.h.in:534](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L534) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_2d674b5c4eb091cc"></a>
## `mpd_qimport_u32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `srcdata` | `const_uint32_t_ptr` | Source array of unsigned digits in the supplied radix, least significant first. † |
| `srclen` | `size_t` | Number of source radix digits in srcdata. † |
| `srcsign` | `uint8_t` | Sign to attach to the imported magnitude. † |
| `srcbase` | `uint32_t` | Radix used for the external unsigned-digit representation. † |
| `ctx` | `@const_mpd_context_t` | Decimal arithmetic context: precision, exponent limits, rounding mode, traps and status flags. |
| `status` | `@uint32_t` | Bit-mask accumulator receiving arithmetic, conversion or allocation conditions via bitwise OR. † |

```c
void mpd_qimport_u32 ( mpd_t * result , const uint32_t * srcdata , size_t srclen , uint8_t srcsign , uint32_t srcbase , const mpd_context_t * ctx , uint32_t * status )
```

Converts a multiprecision integer with base <= UINT32_MAX to an mpd_t. The least significant word of the source is srcdata[0].

**Native result:** `void`.

**Call shape [`mpd_qimport_u32`](../number.lm2#L7526):**

```lm2
number\decimal\mpdecimal\qimport_u32(input_result input_srcdata input_srclen input_srcsign input_srcbase input_ctx input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:8738](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-8738)

Source: [mpdecimal.c:8733](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L8733) · [mpdecimal.h.in:537](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L537) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_e3ebf7c4fd9cc377"></a>
## `mpd_qinvert`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving the digitwise logical complement of a. The stored numeric value is replaced by the result. |
| `a` | `@const_mpd_t` | [in] Logical decimal operand: a nonnegative integer with exponent zero and coefficient digits restricted to 0 or 1. |
| `ctx` | `@const_mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qinvert ( mpd_t * result , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )
```

Logical Xor

**Native result:** `void`.

**Call shape [`mpd_qinvert`](../number.lm2#L8614):**

```lm2
number\decimal\mpdecimal\qinvert(input_result input_a input_ctx input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:2802](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2802)

Source: [mpdecimal.c:2800](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L2800) · [mpdecimal.h.in:446](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L446) · [mpdecimal.c:2802](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L2802) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_9bd682fa5402afbe"></a>
## `mpd_qinvroot`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving the reciprocal square root of a. The stored numeric value is replaced by the result. |
| `a` | `@const_mpd_t` | [in] Decimal input used to compute the reciprocal square root of a. |
| `ctx` | `@const_mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qinvroot ( mpd_t * result , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `void`.

**Call shape [`mpd_qinvroot`](../number.lm2#L8625):**

```lm2
number\decimal\mpdecimal\qinvroot(input_result input_a input_ctx input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:7996](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-7996)

Source: [mpdecimal.h.in:520](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L520) · [mpdecimal.c:7996](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L7996) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_fabd6609c690af90"></a>
## `mpd_qln`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving the natural logarithm of a. The stored numeric value is replaced by the result. |
| `a` | `@const_mpd_t` | [in] Decimal input used to compute the natural logarithm of a. |
| `ctx` | `@const_mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qln ( mpd_t * result , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )
```

ln(a)

**Native result:** `void`.

**Call shape [`mpd_qln`](../number.lm2#L8637):**

```lm2
number\decimal\mpdecimal\qln(input_result input_a input_ctx input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:5059](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-5059)

Source: [mpdecimal.c:5057](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L5057) · [mpdecimal.h.in:517](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L517) · [mpdecimal.c:5059](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L5059) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_37a30720fef15926"></a>
## `mpd_qln10`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `prec` | `mpd_ssize_t` | Requested arithmetic precision for the operation. † |
| `status` | `@uint32_t` | Bit-mask accumulator receiving arithmetic, conversion or allocation conditions via bitwise OR. † |

```c
void mpd_qln10 ( mpd_t * result , mpd_ssize_t prec , uint32_t * status )
```

Set 'result' to log(10). Ulp error: abs(result - log(10)) < ulp(log(10)) Relative error: abs(result - log(10)) < 5 * 10**-prec * log(10)

NOTE: The relative error is not derived from the ulp error, but
calculated separately using the fact that 23/10 < log(10) < 24/10.

**Native result:** `void`.

**Call shape [`mpd_qln10`](../number.lm2#L7806):**

```lm2
number\decimal\mpdecimal\qln10(input_result input_prec input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:4753](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-4753)

Source: [mpdecimal.c:4744](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L4744) · [mpdecimal.h.in:516](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L516) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_8a17312f63bd317b"></a>
## `mpd_qlog10`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving the base-10 logarithm of a. The stored numeric value is replaced by the result. |
| `a` | `@const_mpd_t` | [in] Decimal input used to compute the base-10 logarithm of a. |
| `ctx` | `@const_mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qlog10 ( mpd_t * result , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )
```

log10(a)

**Native result:** `void`.

**Call shape [`mpd_qlog10`](../number.lm2#L8649):**

```lm2
number\decimal\mpdecimal\qlog10(input_result input_a input_ctx input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:5251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-5251)

Source: [mpdecimal.c:5249](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L5249) · [mpdecimal.h.in:518](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L518) · [mpdecimal.c:5251](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L5251) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: log10 (related C operation)](https://devdocs.io/c/numeric/math/log10) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_a5f5f85a75b8edd7"></a>
## `mpd_qlogb`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving the adjusted decimal exponent of a as a decimal value. The stored numeric value is replaced by the result. |
| `a` | `@const_mpd_t` | [in] Decimal input used to compute the adjusted decimal exponent of a as a decimal value. |
| `ctx` | `@const_mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qlogb ( mpd_t * result , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )
```

Exponent of the magnitude of the most significant digit of the operand.

**Native result:** `void`.

**Call shape [`mpd_qlogb`](../number.lm2#L8661):**

```lm2
number\decimal\mpdecimal\qlogb(input_result input_a input_ctx input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:2850](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2850)

Source: [mpdecimal.c:2848](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L2848) · [mpdecimal.h.in:447](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L447) · [mpdecimal.c:2850](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L2850) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_9e3d6c3a1bd9eabb"></a>
## `mpd_qmax`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving the greater of a and b. The stored numeric value is replaced by the result. |
| `a` | `@const_mpd_t` | [in] First candidate decimal value. |
| `b` | `@const_mpd_t` | [in] Second candidate decimal value. |
| `ctx` | `@const_mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qmax ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

Maximum of the two operands. Attention: If one operand is a quiet NaN and the other is numeric, the numeric operand is returned. This may not be what one expects.

**Native result:** `void`.

**Call shape [`mpd_qmax`](../number.lm2#L8960):**

```lm2
number\decimal\mpdecimal\qmax(input_result input_a input_b input_ctx input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:5416](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-5416)

Source: [mpdecimal.c:5410](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L5410) · [mpdecimal.h.in:475](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L475) · [mpdecimal.c:5416](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L5416) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_0cb14819fcddb332"></a>
## `mpd_qmax_mag`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving the selected value with greater magnitude. The stored numeric value is replaced by the result. |
| `a` | `@const_mpd_t` | [in] First candidate compared by magnitude. |
| `b` | `@const_mpd_t` | [in] Second candidate compared by magnitude. |
| `ctx` | `@const_mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qmax_mag ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

Maximum magnitude: Same as mpd_max(), but compares the operands with their sign ignored.

**Native result:** `void`.

**Call shape [`mpd_qmax_mag`](../number.lm2#L8973):**

```lm2
number\decimal\mpdecimal\qmax_mag(input_result input_a input_b input_ctx input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:5452](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-5452)

Source: [mpdecimal.c:5447](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L5447) · [mpdecimal.h.in:476](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L476) · [mpdecimal.c:5452](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L5452) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_93920f6cab7b1740"></a>
## `mpd_qmaxcoeff`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `ctx` | `@const_mpd_context_t` | Decimal arithmetic context: precision, exponent limits, rounding mode, traps and status flags. |
| `status` | `@uint32_t` | Bit-mask accumulator receiving arithmetic, conversion or allocation conditions via bitwise OR. † |

```c
void mpd_qmaxcoeff ( mpd_t * result , const mpd_context_t * ctx , uint32_t * status )
```

Set the coefficient to all nines.

**Native result:** `void`.

**Call shape [`mpd_qmaxcoeff`](../number.lm2#L7891):**

```lm2
number\decimal\mpdecimal\qmaxcoeff(input_result input_ctx input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:786](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-786)

Source: [mpdecimal.c:784](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L784) · [mpdecimal.h.in:399](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L399) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_8a9ca3aa9ce56c3e"></a>
## `mpd_qmin`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving the lesser of a and b. The stored numeric value is replaced by the result. |
| `a` | `@const_mpd_t` | [in] First candidate decimal value. |
| `b` | `@const_mpd_t` | [in] Second candidate decimal value. |
| `ctx` | `@const_mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qmin ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

Minimum of the two operands. Attention: If one operand is a quiet NaN and the other is numeric, the numeric operand is returned. This may not be what one expects.

**Native result:** `void`.

**Call shape [`mpd_qmin`](../number.lm2#L8987):**

```lm2
number\decimal\mpdecimal\qmin(input_result input_a input_b input_ctx input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:5489](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-5489)

Source: [mpdecimal.c:5483](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L5483) · [mpdecimal.h.in:477](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L477) · [mpdecimal.c:5489](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L5489) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_d2a60ea2ddc2db9a"></a>
## `mpd_qmin_mag`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving the selected value with lesser magnitude. The stored numeric value is replaced by the result. |
| `a` | `@const_mpd_t` | [in] First candidate compared by magnitude. |
| `b` | `@const_mpd_t` | [in] Second candidate compared by magnitude. |
| `ctx` | `@const_mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qmin_mag ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

Minimum magnitude: Same as mpd_min(), but compares the operands with their sign ignored.

**Native result:** `void`.

**Call shape [`mpd_qmin_mag`](../number.lm2#L9000):**

```lm2
number\decimal\mpdecimal\qmin_mag(input_result input_a input_b input_ctx input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:5525](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-5525)

Source: [mpdecimal.c:5520](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L5520) · [mpdecimal.h.in:478](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L478) · [mpdecimal.c:5525](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L5525) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_ef03962884862062"></a>
## `mpd_qminus`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving the negation of a. The stored numeric value is replaced by the result. |
| `a` | `@const_mpd_t` | [in] Decimal input used to compute the negation of a. |
| `ctx` | `@const_mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qminus ( mpd_t * result , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )
```

Like the minus operator.

**Native result:** `void`.

**Call shape [`mpd_qminus`](../number.lm2#L8673):**

```lm2
number\decimal\mpdecimal\qminus(input_result input_a input_ctx input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:6244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-6244)

Source: [mpdecimal.c:6242](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L6242) · [mpdecimal.h.in:479](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L479) · [mpdecimal.c:6244](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L6244) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_d863b5fe7cab85b2"></a>
## `mpd_qmul`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination whose value is replaced with a * b, rounded according to ctx. Supply decimal storage such as an object returned by mpd_qnew or mpd_new; its previous numeric value is not an operand. |
| `a` | `@const_mpd_t` | [in] First decimal factor. |
| `b` | `@const_mpd_t` | [in] Second decimal factor. |
| `ctx` | `@const_mpd_context_t` | [in] Arithmetic settings used for this result: decimal precision, exponent limits, rounding and clamp mode. This quiet operation reports new conditions through status. |
| `status` | `@uint32_t` | [in,out] Accumulator for decimal arithmetic condition flags raised by this operation, such as rounding, inexactness or division by zero. New bits are ORed into the existing value; start with 0 to collect only this call's conditions. |

```c
void mpd_qmul ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

Multiply a and b.

**Native result:** `void`.

**Call shape [`mpd_qmul`](../number.lm2#L9015):**

```lm2
number\decimal\mpdecimal\qmul(input_result input_a input_b input_ctx input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:6135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-6135)

Source: [mpdecimal.c:6133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L6133) · [mpdecimal.h.in:498](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L498) · [mpdecimal.c:6134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L6134) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203) · [mpalloc.c:180](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpalloc.c#L180) · [mpdecimal.h.in:216](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L216)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_19d79e50d213d26b"></a>
## `mpd_qmul_i32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a * b. The stored numeric value is replaced by the result. |
| `a` | `@const_mpd_t` | [in] First factor. |
| `b` | `int32_t` | [in] Second factor. This entry point receives b as a native integer and converts it to decimal for the arithmetic. |
| `ctx` | `@const_mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qmul_i32 ( mpd_t * result , const mpd_t * a , int32_t b , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `void`.

**Call shape [`mpd_qmul_i32`](../number.lm2#L7971):**

```lm2
number\decimal\mpdecimal\qmul_i32(input_result input_a input_b input_ctx input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:6185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-6185)

Source: [mpdecimal.h.in:500](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L500) · [mpdecimal.c:6185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L6185) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_ac9baed4b96110e0"></a>
## `mpd_qmul_i64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a * b. The stored numeric value is replaced by the result. |
| `a` | `@const_mpd_t` | [in] First factor. |
| `b` | `int64_t` | [in] Second factor. This entry point receives b as a native integer and converts it to decimal for the arithmetic. |
| `ctx` | `@const_mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qmul_i64 ( mpd_t * result , const mpd_t * a , int64_t b , const mpd_context_t * ctx , uint32_t * status )
```

Multiply decimal and int64_t.

**Native result:** `void`.

**Call shape [`mpd_qmul_i64`](../number.lm2#L8086):**

```lm2
number\decimal\mpdecimal\qmul_i64(input_result input_a input_b input_ctx input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [mpdecimal.c:6200](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-6200) · [mpdecimal.c:6215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-6215)

Source: [mpdecimal.c:6213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L6213) · [mpdecimal.h.in:526](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L526) · [mpdecimal.c:6200](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L6200) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_5e29d02cfcb3c6b0"></a>
## `mpd_qmul_ssize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a * b. The stored numeric value is replaced by the result. |
| `a` | `@const_mpd_t` | [in] First factor. |
| `b` | `mpd_ssize_t` | [in] Second factor. This entry point receives b as a native integer and converts it to decimal for the arithmetic. |
| `ctx` | `@const_mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qmul_ssize ( mpd_t * result , const mpd_t * a , mpd_ssize_t b , const mpd_context_t * ctx , uint32_t * status )
```

Multiply decimal and mpd_ssize_t.

**Native result:** `void`.

**Call shape [`mpd_qmul_ssize`](../number.lm2#L8201):**

```lm2
number\decimal\mpdecimal\qmul_ssize(input_result input_a input_b input_ctx input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:6158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-6158)

Source: [mpdecimal.c:6156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L6156) · [mpdecimal.h.in:499](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L499) · [mpdecimal.c:6158](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L6158) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_6f919e037927ea8c"></a>
## `mpd_qmul_u32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a * b. The stored numeric value is replaced by the result. |
| `a` | `@const_mpd_t` | [in] First factor. |
| `b` | `uint32_t` | [in] Second factor. This entry point receives b as a native integer and converts it to decimal for the arithmetic. |
| `ctx` | `@const_mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qmul_u32 ( mpd_t * result , const mpd_t * a , uint32_t b , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `void`.

**Call shape [`mpd_qmul_u32`](../number.lm2#L9846):**

```lm2
number\decimal\mpdecimal\qmul_u32(input_result input_a input_b input_ctx input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:6192](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-6192)

Source: [mpdecimal.h.in:502](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L502) · [mpdecimal.c:6192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L6192) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_49006c534c2dcd4a"></a>
## `mpd_qmul_u64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a * b. The stored numeric value is replaced by the result. |
| `a` | `@const_mpd_t` | [in] First factor. |
| `b` | `uint64_t` | [in] Second factor. This entry point receives b as a native integer and converts it to decimal for the arithmetic. |
| `ctx` | `@const_mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qmul_u64 ( mpd_t * result , const mpd_t * a , uint64_t b , const mpd_context_t * ctx , uint32_t * status )
```

Multiply decimal and uint64_t.

**Native result:** `void`.

**Call shape [`mpd_qmul_u64`](../number.lm2#L9961):**

```lm2
number\decimal\mpdecimal\qmul_u64(input_result input_a input_b input_ctx input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [mpdecimal.c:6207](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-6207) · [mpdecimal.c:6229](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-6229)

Source: [mpdecimal.c:6227](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L6227) · [mpdecimal.h.in:527](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L527) · [mpdecimal.c:6207](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L6207) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_75a1678993e9aeb6"></a>
## `mpd_qmul_uint`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a * b. The stored numeric value is replaced by the result. |
| `a` | `@const_mpd_t` | [in] First factor. |
| `b` | `mpd_uint_t` | [in] Second factor. This entry point receives b as a native integer and converts it to decimal for the arithmetic. |
| `ctx` | `@const_mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qmul_uint ( mpd_t * result , const mpd_t * a , mpd_uint_t b , const mpd_context_t * ctx , uint32_t * status )
```

Multiply decimal and mpd_uint_t.

**Native result:** `void`.

**Call shape [`mpd_qmul_uint`](../number.lm2#L8465):**

```lm2
number\decimal\mpdecimal\qmul_uint(input_result input_a input_b input_ctx input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:6172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-6172)

Source: [mpdecimal.c:6170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L6170) · [mpdecimal.h.in:501](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L501) · [mpdecimal.c:6172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L6172) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_19c3ecc32242fd28"></a>
## `mpd_qncopy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |

**LMX result type:** `@mpd_t`.

```c
mpd_t * mpd_qncopy ( const mpd_t * a )
```

Return a newly allocated copy of the operand. In case of an error, status is set to MPD_Malloc_error and the return value is NULL.

**Native result:** `mpd_t *`.

**Call shape [`mpd_qncopy`](../number.lm2#L10694):**

```lm2
number\decimal\mpdecimal\qncopy(input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:2059](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2059)

Source: [mpdecimal.c:2054](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L2054) · [mpdecimal.h.in:440](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L440) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_b31e30c78061e850"></a>
## `mpd_qnew`

### Arguments

No arguments.

**LMX result type:** `@mpd_t`.

```c
mpd_t * mpd_qnew ( void )
```

Allocate a new decimal with a coefficient of length MPD_MINALLOC. In case of an error the return value is NULL.

**Native result:** `mpd_t *`.

**Call shape [`mpd_qnew`](../number.lm2#L10598):**

```lm2
number\decimal\mpdecimal\qnew()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [mpalloc.c:181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpalloc.c&lang=en#line-181)

Source: [mpalloc.c:178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpalloc.c#L178) · [mpdecimal.h.in:785](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L785)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_745e861197f94930"></a>
## `mpd_qnew_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `nwords` | `mpd_ssize_t` | Requested coefficient-storage capacity in mpd_uint_t words. † |

**LMX result type:** `@mpd_t`.

```c
mpd_t * mpd_qnew_size ( mpd_ssize_t nwords )
```

Allocate a new decimal with a coefficient of length 'nwords'. In case of an error the return value is NULL.

**Native result:** `mpd_t *`.

**Call shape [`mpd_qnew_size`](../number.lm2#L10508):**

```lm2
number\decimal\mpdecimal\qnew_size(input_nwords)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpalloc.c:152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpalloc.c&lang=en#line-152)

Source: [mpalloc.c:149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpalloc.c#L149) · [mpdecimal.h.in:787](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L787)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_5b9fecbb7b8cfaf0"></a>
## `mpd_qnext_minus`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving the largest representable decimal smaller than a. The stored numeric value is replaced by the result. |
| `a` | `@const_mpd_t` | [in] Decimal input used to compute the largest representable decimal smaller than a. |
| `ctx` | `@const_mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qnext_minus ( mpd_t * result , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )
```

The largest representable number that is smaller than the operand.

**Native result:** `void`.

**Call shape [`mpd_qnext_minus`](../number.lm2#L8685):**

```lm2
number\decimal\mpdecimal\qnext_minus(input_result input_a input_ctx input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:6286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-6286)

Source: [mpdecimal.c:6284](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L6284) · [mpdecimal.h.in:481](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L481) · [mpdecimal.c:6286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L6286) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_96d85cd8365ae635"></a>
## `mpd_qnext_plus`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving the smallest representable decimal larger than a. The stored numeric value is replaced by the result. |
| `a` | `@const_mpd_t` | [in] Decimal input used to compute the smallest representable decimal larger than a. |
| `ctx` | `@const_mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qnext_plus ( mpd_t * result , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )
```

The smallest representable number that is larger than the operand.

**Native result:** `void`.

**Call shape [`mpd_qnext_plus`](../number.lm2#L8697):**

```lm2
number\decimal\mpdecimal\qnext_plus(input_result input_a input_ctx input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:6333](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-6333)

Source: [mpdecimal.c:6331](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L6331) · [mpdecimal.h.in:482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L482) · [mpdecimal.c:6333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L6333) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_e26da8851357f325"></a>
## `mpd_qnext_toward`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving the next representable decimal from a in the direction of b. The stored numeric value is replaced by the result. |
| `a` | `@const_mpd_t` | [in] Starting decimal value. |
| `b` | `@const_mpd_t` | [in] Target value that determines the direction of the representable-number step. |
| `ctx` | `@const_mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qnext_toward ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

The number closest to the first operand that is in the direction towards the second operand.

**Native result:** `void`.

**Call shape [`mpd_qnext_toward`](../number.lm2#L9028):**

```lm2
number\decimal\mpdecimal\qnext_toward(input_result input_a input_b input_ctx input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:6383](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-6383)

Source: [mpdecimal.c:6378](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L6378) · [mpdecimal.h.in:483](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L483) · [mpdecimal.c:6383](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L6383) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_488391b1388b7c4c"></a>
## `mpd_qor`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving the digitwise logical OR of a and b. The stored numeric value is replaced by the result. |
| `a` | `@const_mpd_t` | [in] First logical decimal operand: nonnegative, exponent zero, and coefficient digits 0 or 1. |
| `b` | `@const_mpd_t` | [in] Second logical decimal operand: nonnegative, exponent zero, and coefficient digits 0 or 1. |
| `ctx` | `@const_mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qor ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

Logical Or

**Native result:** `void`.

**Call shape [`mpd_qor`](../number.lm2#L9043):**

```lm2
number\decimal\mpdecimal\qor(input_result input_a input_b input_ctx input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:2870](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2870)

Source: [mpdecimal.c:2868](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L2868) · [mpdecimal.h.in:448](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L448) · [mpdecimal.c:2870](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L2870) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_6466e823e524dba1"></a>
## `mpd_qplus`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a under the context rounding rules. The stored numeric value is replaced by the result. |
| `a` | `@const_mpd_t` | [in] Decimal input used to compute a under the context rounding rules. |
| `ctx` | `@const_mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qplus ( mpd_t * result , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )
```

Like the plus operator.

**Native result:** `void`.

**Call shape [`mpd_qplus`](../number.lm2#L8709):**

```lm2
number\decimal\mpdecimal\qplus(input_result input_a input_ctx input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:6265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-6265)

Source: [mpdecimal.c:6263](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L6263) · [mpdecimal.h.in:480](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L480) · [mpdecimal.c:6265](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L6265) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_79193ceb05a901f3"></a>
## `mpd_qpow`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving base raised to exp. The stored numeric value is replaced by the result. |
| `base` | `@const_mpd_t` | [in] Decimal base of the power. |
| `exp` | `@const_mpd_t` | [in] Decimal exponent of the power. |
| `ctx` | `@const_mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qpow ( mpd_t * result , const mpd_t * base , const mpd_t * exp , const mpd_context_t * ctx , uint32_t * status )
```

The power function: base**exp

**Native result:** `void`.

**Call shape [`mpd_qpow`](../number.lm2#L9150):**

```lm2
number\decimal\mpdecimal\qpow(input_result input_base input_exp input_ctx input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:6851](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-6851)

Source: [mpdecimal.c:6849](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L6849) · [mpdecimal.h.in:513](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L513) · [mpdecimal.c:6851](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L6851) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: pow (related C operation)](https://devdocs.io/c/numeric/math/pow) · [Wikipedia: Exponentiation](https://en.wikipedia.org/wiki/Exponentiation) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_af078543fe38acf7"></a>
## `mpd_qpowmod`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving base raised to exp modulo mod. The stored numeric value is replaced by the result. |
| `base` | `@const_mpd_t` | [in] Decimal base of the power. |
| `exp` | `@const_mpd_t` | [in] Decimal exponent of the power. |
| `mod` | `@const_mpd_t` | [in] Modulus used to reduce the power result; the modular-power operands must be integral values. |
| `ctx` | `@const_mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qpowmod ( mpd_t * result , const mpd_t * base , const mpd_t * exp , const mpd_t * mod , const mpd_context_t * ctx , uint32_t * status )
```

The powmod function: (base**exp) % mod

**Native result:** `void`.

**Call shape [`mpd_qpowmod`](../number.lm2#L9196):**

```lm2
number\decimal\mpdecimal\qpowmod(input_result input_base input_exp input_mod input_ctx input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:6972](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-6972)

Source: [mpdecimal.c:6970](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L6970) · [mpdecimal.h.in:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L514) · [mpdecimal.c:6972](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L6972) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Exponentiation](https://en.wikipedia.org/wiki/Exponentiation) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_67cacf9280bf8050"></a>
## `mpd_qquantize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a rounded to the exponent specified by b. The stored numeric value is replaced by the result. |
| `a` | `@const_mpd_t` | [in] Decimal value to round to the requested quantum. |
| `b` | `@const_mpd_t` | [in] Decimal value whose exponent specifies the result quantum; its coefficient does not supply the result value. |
| `ctx` | `@const_mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qquantize ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `void`.

**Call shape [`mpd_qquantize`](../number.lm2#L9056):**

```lm2
number\decimal\mpdecimal\qquantize(input_result input_a input_b input_ctx input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:7104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-7104)

Source: [mpdecimal.h.in:484](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L484) · [mpdecimal.c:7104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L7104) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Rounding](https://en.wikipedia.org/wiki/Rounding) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_e485cf6bd2ae63ed"></a>
## `mpd_qreduce`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a with unnecessary trailing coefficient zeros removed. The stored numeric value is replaced by the result. |
| `a` | `@const_mpd_t` | [in] Decimal input used to compute a with unnecessary trailing coefficient zeros removed. |
| `ctx` | `@const_mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qreduce ( mpd_t * result , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `void`.

**Call shape [`mpd_qreduce`](../number.lm2#L8720):**

```lm2
number\decimal\mpdecimal\qreduce(input_result input_a input_ctx input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:7178](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-7178)

Source: [mpdecimal.h.in:487](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L487) · [mpdecimal.c:7178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L7178) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_1673691791886939"></a>
## `mpd_qrem`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@mpd_t` | [out] Initialized decimal destination receiving the remainder of a divided by b. The stored numeric value is replaced by the result. |
| `a` | `@const_mpd_t` | [in] Dividend whose remainder is computed. |
| `b` | `@const_mpd_t` | [in] Divisor used to compute the remainder. |
| `ctx` | `@const_mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qrem ( mpd_t * r , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `void`.

**Call shape [`mpd_qrem`](../number.lm2#L8866):**

```lm2
number\decimal\mpdecimal\qrem(input_r input_a input_b input_ctx input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:7215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-7215)

Source: [mpdecimal.h.in:510](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L510) · [mpdecimal.c:7215](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L7215) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_df72f2e9d547c6ed"></a>
## `mpd_qrem_near`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@mpd_t` | [out] Initialized decimal destination receiving the remainder using the nearest integer quotient, with ties to an even quotient. The stored numeric value is replaced by the result. |
| `a` | `@const_mpd_t` | [in] Dividend. |
| `b` | `@const_mpd_t` | [in] Divisor. |
| `ctx` | `@const_mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qrem_near ( mpd_t * r , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `void`.

**Call shape [`mpd_qrem_near`](../number.lm2#L8878):**

```lm2
number\decimal\mpdecimal\qrem_near(input_r input_a input_b input_ctx input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:7252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-7252)

Source: [mpdecimal.h.in:511](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L511) · [mpdecimal.c:7252](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L7252) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_c04bca4415f09a4d"></a>
## `mpd_qrescale`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a rescaled to decimal exponent exp. The stored numeric value is replaced by the result. |
| `a` | `@const_mpd_t` | [in] Decimal value whose quantum is changed. |
| `exp` | `mpd_ssize_t` | [in] Requested decimal exponent of the result, determining the position of its least significant coefficient digit. |
| `ctx` | `@const_mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qrescale ( mpd_t * result , const mpd_t * a , mpd_ssize_t exp , const mpd_context_t * ctx , uint32_t * status )
```

Rescale a number so that it has exponent 'exp'. Does not regard context precision, emax, emin, but uses the rounding mode. Special numbers are quietly copied. Restrictions:

MPD_MIN_ETINY <= exp <= MPD_MAX_EMAX+1
result->digits <= MPD_MAX_PREC+1

**Native result:** `void`.

**Call shape [`mpd_qrescale`](../number.lm2#L8237):**

```lm2
number\decimal\mpdecimal\qrescale(input_result input_a input_exp input_ctx input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:7403](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-7403)

Source: [mpdecimal.c:7394](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L7394) · [mpdecimal.h.in:485](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L485) · [mpdecimal.c:7403](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L7403) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Rounding](https://en.wikipedia.org/wiki/Rounding) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_c39d576f5003d26d"></a>
## `mpd_qrescale_fmt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a rescaled to decimal exponent exp. The stored numeric value is replaced by the result. |
| `a` | `@const_mpd_t` | [in] Decimal value whose quantum is changed. |
| `exp` | `mpd_ssize_t` | [in] Requested decimal exponent of the result, determining the position of its least significant coefficient digit. |
| `ctx` | `@const_mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qrescale_fmt ( mpd_t * result , const mpd_t * a , mpd_ssize_t exp , const mpd_context_t * ctx , uint32_t * status )
```

Same as mpd_qrescale, but with relaxed restrictions. The result of this function should only be used for formatting a number and never as input for other operations.

MPD_MIN_ETINY-MPD_MAX_PREC <= exp <= MPD_MAX_EMAX+1
result->digits <= MPD_MAX_PREC+1

**Native result:** `void`.

**Call shape [`mpd_qrescale_fmt`](../number.lm2#L8252):**

```lm2
number\decimal\mpdecimal\qrescale_fmt(input_result input_a input_exp input_ctx input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:7423](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-7423)

Source: [mpdecimal.c:7414](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L7414) · [mpdecimal.h.in:486](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L486) · [mpdecimal.c:7423](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L7423) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Rounding](https://en.wikipedia.org/wiki/Rounding) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_920e4c6e112d2fa5"></a>
## `mpd_qresize`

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

Resize the coefficient. Existing data up to 'nwords' is left untouched. Return 1 on success, 0 otherwise.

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

**Native result:** `int`.

**Call shape [`mpd_qresize`](../number.lm2#L7784):**

```lm2
number\decimal\mpdecimal\qresize(input_result input_nwords input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:498](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-498)

Source: [mpdecimal.c:473](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L473) · [mpdecimal.h.in:791](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L791) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_3a751992f1d4af59"></a>
## `mpd_qresize_zero`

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

Same as mpd_qresize, but the complete coefficient (including the old memory area!) is initialized to zero.

**Native result:** `int`.

**Call shape [`mpd_qresize_zero`](../number.lm2#L7792):**

```lm2
number\decimal\mpdecimal\qresize_zero(input_result input_nwords input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:543](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-543)

Source: [mpdecimal.c:540](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L540) · [mpdecimal.h.in:792](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L792) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_c9a9330bfe182707"></a>
## `mpd_qrotate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving the coefficient of a rotated by b decimal digits within the context precision. The stored numeric value is replaced by the result. |
| `a` | `@const_mpd_t` | [in] Decimal value whose coefficient digits are rotated. |
| `b` | `@const_mpd_t` | [in] Signed digit count, represented as an integer with exponent zero; positive rotates left and negative rotates right. |
| `ctx` | `@const_mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qrotate ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

Rotate the coefficient of 'a' by 'b' digits. 'b' must be an integer with exponent 0.

**Native result:** `void`.

**Call shape [`mpd_qrotate`](../number.lm2#L9070):**

```lm2
number\decimal\mpdecimal\qrotate(input_result input_a input_b input_ctx input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:2966](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2966)

Source: [mpdecimal.c:2961](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L2961) · [mpdecimal.h.in:453](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L453) · [mpdecimal.c:2966](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L2966) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_6ac06cb7ec3cc9c9"></a>
## `mpd_qround_to_int`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a rounded to an integral value with the context rounding mode. The stored numeric value is replaced by the result. |
| `a` | `@const_mpd_t` | [in] Decimal input used to compute a rounded to an integral value with the context rounding mode. |
| `ctx` | `@const_mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qround_to_int ( mpd_t * result , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `void`.

**Call shape [`mpd_qround_to_int`](../number.lm2#L8732):**

```lm2
number\decimal\mpdecimal\qround_to_int(input_result input_a input_ctx input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:7483](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-7483)

Source: [mpdecimal.h.in:469](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L469) · [mpdecimal.c:7483](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L7483) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Numeric conversions (related C reference)](https://devdocs.io/c/language/conversion) · [Wikipedia: Rounding](https://en.wikipedia.org/wiki/Rounding) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_8956a9c8b7048a50"></a>
## `mpd_qround_to_intx`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a rounded to an integral value, reporting inexact/rounded conditions. The stored numeric value is replaced by the result. |
| `a` | `@const_mpd_t` | [in] Decimal input used to compute a rounded to an integral value, reporting inexact/rounded conditions. |
| `ctx` | `@const_mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qround_to_intx ( mpd_t * result , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `void`.

**Call shape [`mpd_qround_to_intx`](../number.lm2#L8744):**

```lm2
number\decimal\mpdecimal\qround_to_intx(input_result input_a input_ctx input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:7476](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-7476)

Source: [mpdecimal.h.in:468](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L468) · [mpdecimal.c:7476](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L7476) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Rounding](https://en.wikipedia.org/wiki/Rounding) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_2db6aa67476e26f4"></a>
## `mpd_qscaleb`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a multiplied by 10 to the power b. The stored numeric value is replaced by the result. |
| `a` | `@const_mpd_t` | [in] Decimal value whose exponent is adjusted. |
| `b` | `@const_mpd_t` | [in] Integer exponent increment, represented with decimal exponent zero; the implementation checks the context-dependent allowed range. |
| `ctx` | `@const_mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qscaleb ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

b must be an integer with exponent 0 and in the range +-2*(emax + prec). XXX: In my opinion +-(2*emax + prec) would be more sensible. The result is a with the value of b added to its exponent.

**Native result:** `void`.

**Call shape [`mpd_qscaleb`](../number.lm2#L9085):**

```lm2
number\decimal\mpdecimal\qscaleb(input_result input_a input_b input_ctx input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:3042](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3042)

Source: [mpdecimal.c:3036](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3036) · [mpdecimal.h.in:449](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L449) · [mpdecimal.c:3042](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3042) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_30a11435d6e09686"></a>
## `mpd_qset_i32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving the supplied native integer as a decimal value. The stored numeric value is replaced by the result. |
| `a` | `int32_t` | [in] Native integer value to store in the decimal destination. |
| `ctx` | `@const_mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qset_i32 ( mpd_t * result , int32_t a , const mpd_context_t * ctx , uint32_t * status )
```

quietly set a decimal from an int32_t

**Native result:** `void`.

**Call shape [`mpd_qset_i32`](../number.lm2#L7565):**

```lm2
number\decimal\mpdecimal\qset_i32(input_result input_a input_ctx input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:1183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1183)

Source: [mpdecimal.c:1181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1181) · [mpdecimal.h.in:403](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L403) · [mpdecimal.c:1183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1183) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_e90730f1fcd7cc7e"></a>
## `mpd_qset_i64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving the supplied native integer as a decimal value. The stored numeric value is replaced by the result. |
| `a` | `int64_t` | [in] Native integer value to store in the decimal destination. |
| `ctx` | `@const_mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qset_i64 ( mpd_t * result , int64_t a , const mpd_context_t * ctx , uint32_t * status )
```

quietly set a decimal from an int64_t

**Native result:** `void`.

**Call shape [`mpd_qset_i64`](../number.lm2#L7622):**

```lm2
number\decimal\mpdecimal\qset_i64(input_result input_a input_ctx input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:1262](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1262)

Source: [mpdecimal.c:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1260) · [mpdecimal.h.in:407](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L407) · [mpdecimal.c:1262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1262) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_c79286b082b0cf21"></a>
## `mpd_qset_i64_exact`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `a` | `int64_t` | Native 64-bit integer assigned exactly to the decimal destination. † |
| `status` | `@uint32_t` | Bit-mask accumulator receiving arithmetic, conversion or allocation conditions via bitwise OR. † |

```c
void mpd_qset_i64_exact ( mpd_t * result , int64_t a , uint32_t * status )
```

quietly set a decimal from an int64_t, use a maxcontext for conversion

**Native result:** `void`.

**Call shape [`mpd_qset_i64_exact`](../number.lm2#L7674):**

```lm2
number\decimal\mpdecimal\qset_i64_exact(input_result input_a input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:1274](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1274)

Source: [mpdecimal.c:1272](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1272) · [mpdecimal.h.in:409](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L409) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_a477bc711ace37b5"></a>
## `mpd_qset_ssize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving the supplied native integer as a decimal value. The stored numeric value is replaced by the result. |
| `a` | `mpd_ssize_t` | [in] Native integer value to store in the decimal destination. |
| `ctx` | `@const_mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qset_ssize ( mpd_t * result , mpd_ssize_t a , const mpd_context_t * ctx , uint32_t * status )
```

quietly assign a C integer type to an mpd_t

quietly set a decimal from an mpd_ssize_t

**Native result:** `void`.

**Call shape [`mpd_qset_ssize`](../number.lm2#L7707):**

```lm2
number\decimal\mpdecimal\qset_ssize(input_result input_a input_ctx input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:1165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1165)

Source: [mpdecimal.c:1163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1163) · [mpdecimal.h.in:401](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L401) · [mpdecimal.h.in:402](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L402) · [mpdecimal.c:1165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1165) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_b790c46b3c00b5e5"></a>
## `mpd_qset_string`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `@mpd_t` | [out] Initialized decimal destination receiving the decimal value parsed from s. The stored numeric value is replaced by the result. |
| `s` | `const_char_ptr` | [in] Zero-terminated decimal text to parse, including its sign, coefficient and optional exponent or supported special-value spelling. |
| `ctx` | `@const_mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qset_string ( mpd_t * dec , const char * s , const mpd_context_t * ctx , uint32_t * status )
```

assignment from a string

convert a character string to a decimal

**Native result:** `void`.

**Call shape [`mpd_qset_string`](../number.lm2#L7425):**

```lm2
number\decimal\mpdecimal\qset_string(input_dec input_s input_ctx input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [io.c:198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=en#line-198)

Source: [io.c:196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/io.c#L196) · [mpdecimal.h.in:389](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L389) · [mpdecimal.h.in:390](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L390) · [io.c:198](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/io.c#L198) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Scientific notation](https://en.wikipedia.org/wiki/Scientific_notation) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_9c6a984297435eba"></a>
## `mpd_qset_string_exact`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `@mpd_t` | [out] Initialized decimal destination receiving the decimal value parsed from s. The stored numeric value is replaced by the result. |
| `s` | `const_char_ptr` | [in] Zero-terminated decimal text to parse, including its sign, coefficient and optional exponent or supported special-value spelling. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qset_string_exact ( mpd_t * dec , const char * s , uint32_t * status )
```

convert a character string to a decimal, use a maxcontext for conversion

**Native result:** `void`.

**Call shape [`mpd_qset_string_exact`](../number.lm2#L7458):**

```lm2
number\decimal\mpdecimal\qset_string_exact(input_dec input_s input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [io.c:330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=en#line-330)

Source: [io.c:328](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/io.c#L328) · [mpdecimal.h.in:391](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L391) · [io.c:330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/io.c#L330) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Scientific notation](https://en.wikipedia.org/wiki/Scientific_notation) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_ac12e26543937568"></a>
## `mpd_qset_u32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving the supplied native integer as a decimal value. The stored numeric value is replaced by the result. |
| `a` | `uint32_t` | [in] Native integer value to store in the decimal destination. |
| `ctx` | `@const_mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qset_u32 ( mpd_t * result , uint32_t a , const mpd_context_t * ctx , uint32_t * status )
```

quietly set a decimal from a uint32_t

**Native result:** `void`.

**Call shape [`mpd_qset_u32`](../number.lm2#L10119):**

```lm2
number\decimal\mpdecimal\qset_u32(input_result input_a input_ctx input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:1191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1191)

Source: [mpdecimal.c:1189](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1189) · [mpdecimal.h.in:405](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L405) · [mpdecimal.c:1191](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1191) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_beabe232dc00a5ce"></a>
## `mpd_qset_u64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving the supplied native integer as a decimal value. The stored numeric value is replaced by the result. |
| `a` | `uint64_t` | [in] Native integer value to store in the decimal destination. |
| `ctx` | `@const_mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qset_u64 ( mpd_t * result , uint64_t a , const mpd_context_t * ctx , uint32_t * status )
```

quietly set a decimal from a uint64_t

**Native result:** `void`.

**Call shape [`mpd_qset_u64`](../number.lm2#L10190):**

```lm2
number\decimal\mpdecimal\qset_u64(input_result input_a input_ctx input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:1295](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1295)

Source: [mpdecimal.c:1293](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1293) · [mpdecimal.h.in:408](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L408) · [mpdecimal.c:1295](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1295) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_b38e775e5300a3e0"></a>
## `mpd_qset_u64_exact`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `a` | `uint64_t` | Native 64-bit integer assigned exactly to the decimal destination. † |
| `status` | `@uint32_t` | Bit-mask accumulator receiving arithmetic, conversion or allocation conditions via bitwise OR. † |

```c
void mpd_qset_u64_exact ( mpd_t * result , uint64_t a , uint32_t * status )
```

quietly set a decimal from a uint64_t, use a maxcontext for conversion

**Native result:** `void`.

**Call shape [`mpd_qset_u64_exact`](../number.lm2#L10242):**

```lm2
number\decimal\mpdecimal\qset_u64_exact(input_result input_a input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:1307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1307)

Source: [mpdecimal.c:1305](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1305) · [mpdecimal.h.in:410](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L410) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_9e47ba39072b00e2"></a>
## `mpd_qset_uint`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving the supplied native integer as a decimal value. The stored numeric value is replaced by the result. |
| `a` | `mpd_uint_t` | [in] Native integer value to store in the decimal destination. |
| `ctx` | `@const_mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qset_uint ( mpd_t * result , mpd_uint_t a , const mpd_context_t * ctx , uint32_t * status )
```

quietly set a decimal from an mpd_uint_t

**Native result:** `void`.

**Call shape [`mpd_qset_uint`](../number.lm2#L7825):**

```lm2
number\decimal\mpdecimal\qset_uint(input_result input_a input_ctx input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:1174](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1174)

Source: [mpdecimal.c:1172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1172) · [mpdecimal.h.in:404](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L404) · [mpdecimal.c:1174](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1174) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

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

**Call shape [`mpd_qsetclamp`](../number.lm2#L7292):**

```lm2
number\decimal\mpdecimal\qsetclamp(input_ctx input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [context.c:257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=en#line-257)

Source: [mpdecimal.h.in:291](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L291) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203)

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

**Call shape [`mpd_qsetcr`](../number.lm2#L7299):**

```lm2
number\decimal\mpdecimal\qsetcr(input_ctx input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [context.c:267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=en#line-267)

Source: [mpdecimal.h.in:292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L292) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203)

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

**Call shape [`mpd_qsetemax`](../number.lm2#L7324):**

```lm2
number\decimal\mpdecimal\qsetemax(input_ctx input_emax)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [context.c:207](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=en#line-207)

Source: [mpdecimal.h.in:286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L286) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203)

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

**Call shape [`mpd_qsetemin`](../number.lm2#L7336):**

```lm2
number\decimal\mpdecimal\qsetemin(input_ctx input_emin)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [context.c:217](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=en#line-217)

Source: [mpdecimal.h.in:287](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L287) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203)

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

**Call shape [`mpd_qsetprec`](../number.lm2#L7348):**

```lm2
number\decimal\mpdecimal\qsetprec(input_ctx input_prec)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [context.c:197](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=en#line-197)

Source: [mpdecimal.h.in:285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L285) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203)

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

**Call shape [`mpd_qsetround`](../number.lm2#L7311):**

```lm2
number\decimal\mpdecimal\qsetround(input_ctx input_newround)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [context.c:227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=en#line-227)

Source: [mpdecimal.h.in:288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L288) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203)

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

**Call shape [`mpd_qsetstatus`](../number.lm2#L7372):**

```lm2
number\decimal\mpdecimal\qsetstatus(input_ctx input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [context.c:247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=en#line-247)

Source: [mpdecimal.h.in:290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L290) · [context.c:246](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/context.c#L246) · [mpdecimal.h.in:216](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L216)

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

**Call shape [`mpd_qsettraps`](../number.lm2#L7379):**

```lm2
number\decimal\mpdecimal\qsettraps(input_ctx input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [context.c:237](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=en#line-237)

Source: [mpdecimal.h.in:289](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L289) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_c8c308eeae705e29"></a>
## `mpd_qshift`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving the coefficient of a shifted by b decimal digits. The stored numeric value is replaced by the result. |
| `a` | `@const_mpd_t` | [in] Decimal value whose coefficient is shifted. |
| `b` | `@const_mpd_t` | [in] Signed decimal-digit shift count, represented as an integer with exponent zero; positive shifts left and negative shifts right. |
| `ctx` | `@const_mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qshift ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

Same as mpd_shiftn(), but the shift is specified by the decimal b, which must be an integer with a zero exponent. Infinities remain infinities.

**Native result:** `void`.

**Call shape [`mpd_qshift`](../number.lm2#L9100):**

```lm2
number\decimal\mpdecimal\qshift(input_result input_a input_b input_ctx input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:3144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3144)

Source: [mpdecimal.c:3139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3139) · [mpdecimal.h.in:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L457) · [mpdecimal.c:3144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3144) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_658f87de6557b09a"></a>
## `mpd_qshiftl`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `a` | `@const_mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `n` | `mpd_ssize_t` | Number of decimal coefficient digits to shift left or right. † |
| `status` | `@uint32_t` | Bit-mask accumulator receiving arithmetic, conversion or allocation conditions via bitwise OR. † |

**LMX result type:** `int`.

```c
int mpd_qshiftl ( mpd_t * result , const mpd_t * a , mpd_ssize_t n , uint32_t * status )
```

Shift the coefficient of the operand to the left, no check for specials. Both operands may be the same pointer. If the result length has to be increased, mpd_qresize() might fail with MPD_Malloc_error.

**Native result:** `int`.

**Call shape [`mpd_qshiftl`](../number.lm2#L8397):**

```lm2
number\decimal\mpdecimal\qshiftl(input_result input_a input_n input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:2503](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2503)

Source: [mpdecimal.c:2497](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L2497) · [mpdecimal.h.in:454](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L454) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_8eeb727359cdd77d"></a>
## `mpd_qshiftn`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `a` | `@const_mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `n` | `mpd_ssize_t` | Signed decimal digit shift; the sign selects left versus right. † |
| `ctx` | `@const_mpd_context_t` | Decimal arithmetic context: precision, exponent limits, rounding mode, traps and status flags. |
| `status` | `@uint32_t` | Bit-mask accumulator receiving arithmetic, conversion or allocation conditions via bitwise OR. † |

```c
void mpd_qshiftn ( mpd_t * result , const mpd_t * a , mpd_ssize_t n , const mpd_context_t * ctx , uint32_t * status )
```

Shift the coefficient by n digits, positive n is a left shift. In the case of a left shift, the result is decapitated to fit the context precision. If you don't want that, use mpd_shiftl().

**Native result:** `void`.

**Call shape [`mpd_qshiftn`](../number.lm2#L8271):**

```lm2
number\decimal\mpdecimal\qshiftn(input_result input_a input_n input_ctx input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:3112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3112)

Source: [mpdecimal.c:3106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3106) · [mpdecimal.h.in:458](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L458) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_4f304f75db6656d5"></a>
## `mpd_qshiftr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `a` | `@const_mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `n` | `mpd_ssize_t` | Number of decimal coefficient digits to shift left or right. † |
| `status` | `@uint32_t` | Bit-mask accumulator receiving arithmetic, conversion or allocation conditions via bitwise OR. † |

**LMX result type:** `mpd_uint_t`.

```c
mpd_uint_t mpd_qshiftr ( mpd_t * result , const mpd_t * a , mpd_ssize_t n , uint32_t * status )
```

Shift the coefficient of the operand to the right, no check for specials. Both operands may be the same pointer. Returns the rounding indicator to be used by mpd_rnd_incr(). If the result length has to be increased, mpd_qcopy() or mpd_qresize() might fail with MPD_Malloc_error. In those cases, MPD_UINT_MAX is returned.

**Native result:** `mpd_uint_t`.

**Call shape [`mpd_qshiftr`](../number.lm2#L8415):**

```lm2
number\decimal\mpdecimal\qshiftr(input_result input_a input_n input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:2630](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2630)

Source: [mpdecimal.c:2622](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L2622) · [mpdecimal.h.in:455](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L455) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_749f22bbac3b28ab"></a>
## `mpd_qshiftr_inplace`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `n` | `mpd_ssize_t` | Number of decimal coefficient digits to shift left or right. † |

**LMX result type:** `mpd_uint_t`.

```c
mpd_uint_t mpd_qshiftr_inplace ( mpd_t * result , mpd_ssize_t n )
```

Inplace shift of the coefficient to the right, no check for specials. Returns the rounding indicator for mpd_rnd_incr(). The function cannot fail.

**Native result:** `mpd_uint_t`.

**Call shape [`mpd_qshiftr_inplace`](../number.lm2#L7688):**

```lm2
number\decimal\mpdecimal\qshiftr_inplace(input_result input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:2593](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-2593)

Source: [mpdecimal.c:2587](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L2587) · [mpdecimal.h.in:456](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L456) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_f86e399e7488426c"></a>
## `mpd_qsqrt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving the square root of a. The stored numeric value is replaced by the result. |
| `a` | `@const_mpd_t` | [in] Decimal input used to compute the square root of a. |
| `ctx` | `@const_mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qsqrt ( mpd_t * result , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `void`.

**Call shape [`mpd_qsqrt`](../number.lm2#L8755):**

```lm2
number\decimal\mpdecimal\qsqrt(input_result input_a input_ctx input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:8168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-8168)

Source: [mpdecimal.h.in:519](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L519) · [mpdecimal.c:8168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L8168) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: sqrt (related C operation)](https://devdocs.io/c/numeric/math/sqrt) · [Wikipedia: Nth root](https://en.wikipedia.org/wiki/Nth_root) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_e163903178c6d215"></a>
## `mpd_qsset_i32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Static decimal destination with existing coefficient storage for at least two mpd_uint_t words, receiving the supplied native integer as a decimal value. This setter uses the supplied storage directly. |
| `a` | `int32_t` | [in] Native integer value to store in the decimal destination. |
| `ctx` | `@const_mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qsset_i32 ( mpd_t * result , int32_t a , const mpd_context_t * ctx , uint32_t * status )
```

quietly set a static decimal from an int32_t

**Native result:** `void`.

**Call shape [`mpd_qsset_i32`](../number.lm2#L7578):**

```lm2
number\decimal\mpdecimal\qsset_i32(input_result input_a input_ctx input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:1131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1131)

Source: [mpdecimal.c:1129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1129) · [mpdecimal.h.in:415](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L415) · [mpdecimal.c:1131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1131) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_13254895d9bdcdab"></a>
## `mpd_qsset_i64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Static decimal destination with existing coefficient storage for at least two mpd_uint_t words, receiving the supplied native integer as a decimal value. This setter uses the supplied storage directly. |
| `a` | `int64_t` | [in] Native integer value to store in the decimal destination. |
| `ctx` | `@const_mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qsset_i64 ( mpd_t * result , int64_t a , const mpd_context_t * ctx , uint32_t * status )
```

quietly set a static decimal from an int64_t

**Native result:** `void`.

**Call shape [`mpd_qsset_i64`](../number.lm2#L7635):**

```lm2
number\decimal\mpdecimal\qsset_i64(input_result input_a input_ctx input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:1148](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1148)

Source: [mpdecimal.c:1146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1146) · [mpdecimal.h.in:667](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L667) · [mpdecimal.c:1148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1148) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_0cebec6b55f2d282"></a>
## `mpd_qsset_ssize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Static decimal destination with existing coefficient storage for at least two mpd_uint_t words, receiving the supplied native integer as a decimal value. This setter uses the supplied storage directly. |
| `a` | `mpd_ssize_t` | [in] Native integer value to store in the decimal destination. |
| `ctx` | `@const_mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qsset_ssize ( mpd_t * result , mpd_ssize_t a , const mpd_context_t * ctx , uint32_t * status )
```

quietly assign a C integer type to an mpd_t with a static coefficient

quietly set a static decimal from an mpd_ssize_t

**Native result:** `void`.

**Call shape [`mpd_qsset_ssize`](../number.lm2#L7720):**

```lm2
number\decimal\mpdecimal\qsset_ssize(input_result input_a input_ctx input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:1097](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1097)

Source: [mpdecimal.c:1095](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1095) · [mpdecimal.h.in:413](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L413) · [mpdecimal.h.in:414](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L414) · [mpdecimal.c:1097](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1097) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_811b08b4f675a6e2"></a>
## `mpd_qsset_u32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Static decimal destination with existing coefficient storage for at least two mpd_uint_t words, receiving the supplied native integer as a decimal value. This setter uses the supplied storage directly. |
| `a` | `uint32_t` | [in] Native integer value to store in the decimal destination. |
| `ctx` | `@const_mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qsset_u32 ( mpd_t * result , uint32_t a , const mpd_context_t * ctx , uint32_t * status )
```

quietly set a static decimal from a uint32_t

**Native result:** `void`.

**Call shape [`mpd_qsset_u32`](../number.lm2#L10132):**

```lm2
number\decimal\mpdecimal\qsset_u32(input_result input_a input_ctx input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:1139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1139)

Source: [mpdecimal.c:1137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1137) · [mpdecimal.h.in:417](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L417) · [mpdecimal.c:1139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1139) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_e942bb9198ed978d"></a>
## `mpd_qsset_u64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Static decimal destination with existing coefficient storage for at least two mpd_uint_t words, receiving the supplied native integer as a decimal value. This setter uses the supplied storage directly. |
| `a` | `uint64_t` | [in] Native integer value to store in the decimal destination. |
| `ctx` | `@const_mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qsset_u64 ( mpd_t * result , uint64_t a , const mpd_context_t * ctx , uint32_t * status )
```

quietly set a static decimal from a uint64_t

**Native result:** `void`.

**Call shape [`mpd_qsset_u64`](../number.lm2#L10203):**

```lm2
number\decimal\mpdecimal\qsset_u64(input_result input_a input_ctx input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:1156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1156)

Source: [mpdecimal.c:1154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1154) · [mpdecimal.h.in:668](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L668) · [mpdecimal.c:1156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1156) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_f37720e9e6a0f6bf"></a>
## `mpd_qsset_uint`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Static decimal destination with existing coefficient storage for at least two mpd_uint_t words, receiving the supplied native integer as a decimal value. This setter uses the supplied storage directly. |
| `a` | `mpd_uint_t` | [in] Native integer value to store in the decimal destination. |
| `ctx` | `@const_mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qsset_uint ( mpd_t * result , mpd_uint_t a , const mpd_context_t * ctx , uint32_t * status )
```

quietly set a static decimal from an mpd_uint_t

**Native result:** `void`.

**Call shape [`mpd_qsset_uint`](../number.lm2#L7838):**

```lm2
number\decimal\mpdecimal\qsset_uint(input_result input_a input_ctx input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:1122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1122)

Source: [mpdecimal.c:1120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1120) · [mpdecimal.h.in:416](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L416) · [mpdecimal.c:1122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1122) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_5fc2e21609a0d300"></a>
## `mpd_qsub`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination whose value is replaced with a - b, rounded according to ctx. Supply decimal storage such as an object returned by mpd_qnew or mpd_new; its previous numeric value is not an operand. |
| `a` | `@const_mpd_t` | [in] Decimal minuend: the value from which b is subtracted. |
| `b` | `@const_mpd_t` | [in] Decimal subtrahend: the value subtracted from a. |
| `ctx` | `@const_mpd_context_t` | [in] Arithmetic settings used for this result: decimal precision, exponent limits, rounding and clamp mode. This quiet operation reports new conditions through status. |
| `status` | `@uint32_t` | [in,out] Accumulator for decimal arithmetic condition flags raised by this operation, such as rounding, inexactness or division by zero. New bits are ORed into the existing value; start with 0 to collect only this call's conditions. |

```c
void mpd_qsub ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

Subtract b from a.

**Native result:** `void`.

**Call shape [`mpd_qsub`](../number.lm2#L9115):**

```lm2
number\decimal\mpdecimal\qsub(input_result input_a input_b input_ctx input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:3524](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3524)

Source: [mpdecimal.c:3522](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3522) · [mpdecimal.h.in:493](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L493) · [mpdecimal.c:3523](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3523) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203) · [mpalloc.c:180](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpalloc.c#L180) · [mpdecimal.h.in:216](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L216)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_424ad2423d51f09d"></a>
## `mpd_qsub_i32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a - b. The stored numeric value is replaced by the result. |
| `a` | `@const_mpd_t` | [in] Minuend: value from which b is subtracted. |
| `b` | `int32_t` | [in] Subtrahend: value subtracted from a. This entry point receives b as a native integer and converts it to decimal for the arithmetic. |
| `ctx` | `@const_mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qsub_i32 ( mpd_t * result , const mpd_t * a , int32_t b , const mpd_context_t * ctx , uint32_t * status )
```

Subtract int32_t from decimal.

**Native result:** `void`.

**Call shape [`mpd_qsub_i32`](../number.lm2#L7985):**

```lm2
number\decimal\mpdecimal\qsub_i32(input_result input_a input_b input_ctx input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:3673](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3673)

Source: [mpdecimal.c:3671](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3671) · [mpdecimal.h.in:495](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L495) · [mpdecimal.c:3673](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3673) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_bf4435d33ecb474c"></a>
## `mpd_qsub_i64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a - b. The stored numeric value is replaced by the result. |
| `a` | `@const_mpd_t` | [in] Minuend: value from which b is subtracted. |
| `b` | `int64_t` | [in] Subtrahend: value subtracted from a. This entry point receives b as a native integer and converts it to decimal for the arithmetic. |
| `ctx` | `@const_mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qsub_i64 ( mpd_t * result , const mpd_t * a , int64_t b , const mpd_context_t * ctx , uint32_t * status )
```

Subtract int64_t from decimal.

**Native result:** `void`.

**Call shape [`mpd_qsub_i64`](../number.lm2#L8100):**

```lm2
number\decimal\mpdecimal\qsub_i64(input_result input_a input_b input_ctx input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [mpdecimal.c:3690](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3690) · [mpdecimal.c:3706](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3706)

Source: [mpdecimal.c:3688](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3688) · [mpdecimal.h.in:524](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L524) · [mpdecimal.c:3690](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3690) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_0c89616659ab257a"></a>
## `mpd_qsub_ssize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a - b. The stored numeric value is replaced by the result. |
| `a` | `@const_mpd_t` | [in] Minuend: value from which b is subtracted. |
| `b` | `mpd_ssize_t` | [in] Subtrahend: value subtracted from a. This entry point receives b as a native integer and converts it to decimal for the arithmetic. |
| `ctx` | `@const_mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qsub_ssize ( mpd_t * result , const mpd_t * a , mpd_ssize_t b , const mpd_context_t * ctx , uint32_t * status )
```

Subtract mpd_ssize_t from decimal.

**Native result:** `void`.

**Call shape [`mpd_qsub_ssize`](../number.lm2#L8215):**

```lm2
number\decimal\mpdecimal\qsub_ssize(input_result input_a input_b input_ctx input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:3583](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3583)

Source: [mpdecimal.c:3581](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3581) · [mpdecimal.h.in:494](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L494) · [mpdecimal.c:3583](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3583) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_373a884711400340"></a>
## `mpd_qsub_u32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a - b. The stored numeric value is replaced by the result. |
| `a` | `@const_mpd_t` | [in] Minuend: value from which b is subtracted. |
| `b` | `uint32_t` | [in] Subtrahend: value subtracted from a. This entry point receives b as a native integer and converts it to decimal for the arithmetic. |
| `ctx` | `@const_mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qsub_u32 ( mpd_t * result , const mpd_t * a , uint32_t b , const mpd_context_t * ctx , uint32_t * status )
```

Subtract uint32_t from decimal.

**Native result:** `void`.

**Call shape [`mpd_qsub_u32`](../number.lm2#L9860):**

```lm2
number\decimal\mpdecimal\qsub_u32(input_result input_a input_b input_ctx input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:3681](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3681)

Source: [mpdecimal.c:3679](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3679) · [mpdecimal.h.in:497](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L497) · [mpdecimal.c:3681](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3681) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_4dc04436fb9438c7"></a>
## `mpd_qsub_u64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a - b. The stored numeric value is replaced by the result. |
| `a` | `@const_mpd_t` | [in] Minuend: value from which b is subtracted. |
| `b` | `uint64_t` | [in] Subtrahend: value subtracted from a. This entry point receives b as a native integer and converts it to decimal for the arithmetic. |
| `ctx` | `@const_mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qsub_u64 ( mpd_t * result , const mpd_t * a , uint64_t b , const mpd_context_t * ctx , uint32_t * status )
```

Subtract uint64_t from decimal.

**Native result:** `void`.

**Call shape [`mpd_qsub_u64`](../number.lm2#L9975):**

```lm2
number\decimal\mpdecimal\qsub_u64(input_result input_a input_b input_ctx input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [mpdecimal.c:3698](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3698) · [mpdecimal.c:3720](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3720)

Source: [mpdecimal.c:3696](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3696) · [mpdecimal.h.in:525](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L525) · [mpdecimal.c:3698](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3698) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_1b5f3e8fdb2876bb"></a>
## `mpd_qsub_uint`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a - b. The stored numeric value is replaced by the result. |
| `a` | `@const_mpd_t` | [in] Minuend: value from which b is subtracted. |
| `b` | `mpd_uint_t` | [in] Subtrahend: value subtracted from a. This entry point receives b as a native integer and converts it to decimal for the arithmetic. |
| `ctx` | `@const_mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qsub_uint ( mpd_t * result , const mpd_t * a , mpd_uint_t b , const mpd_context_t * ctx , uint32_t * status )
```

Subtract mpd_uint_t from decimal.

**Native result:** `void`.

**Call shape [`mpd_qsub_uint`](../number.lm2#L8479):**

```lm2
number\decimal\mpdecimal\qsub_uint(input_result input_a input_b input_ctx input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:3597](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3597)

Source: [mpdecimal.c:3595](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3595) · [mpdecimal.h.in:496](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L496) · [mpdecimal.c:3597](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3597) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_e49e59c223fd51e0"></a>
## `mpd_qtrunc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving the integral part of a truncated toward zero. The stored numeric value is replaced by the result. |
| `a` | `@const_mpd_t` | [in] Decimal input used to compute the integral part of a truncated toward zero. |
| `ctx` | `@const_mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qtrunc ( mpd_t * result , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `void`.

**Call shape [`mpd_qtrunc`](../number.lm2#L8766):**

```lm2
number\decimal\mpdecimal\qtrunc(input_result input_a input_ctx input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:7490](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-7490)

Source: [mpdecimal.h.in:470](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L470) · [mpdecimal.c:7490](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L7490) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: trunc (related C operation)](https://devdocs.io/c/numeric/math/trunc) · [Wikipedia: Rounding](https://en.wikipedia.org/wiki/Rounding) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_416c8d6d5b87b32e"></a>
## `mpd_quantize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `a` | `@const_mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `b` | `@const_mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `ctx` | `@mpd_context_t` | Decimal arithmetic context: precision, exponent limits, rounding mode, traps and status flags. |

```c
void mpd_quantize ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_quantize`](../number.lm2#L9447):**

```lm2
number\decimal\mpdecimal\quantize(input_result input_a input_b input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpsignal.c:873](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-873)

Source: [mpdecimal.h.in:638](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L638) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203)

**Further reading:** [DevDocs: Numeric conversions (related C reference)](https://devdocs.io/c/language/conversion) · [Wikipedia: Rounding](https://en.wikipedia.org/wiki/Rounding) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_cf938dd69d1ba55e"></a>
## `mpd_qxor`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving the digitwise logical XOR of a and b. The stored numeric value is replaced by the result. |
| `a` | `@const_mpd_t` | [in] First logical decimal operand: nonnegative, exponent zero, and coefficient digits 0 or 1. |
| `b` | `@const_mpd_t` | [in] Second logical decimal operand: nonnegative, exponent zero, and coefficient digits 0 or 1. |
| `ctx` | `@const_mpd_context_t` | [in] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. New conditions are reported separately through status. |
| `status` | `@uint32_t` | [in,out] Bit-mask accumulator for arithmetic/conversion conditions raised by this call. New condition bits are ORed into its existing value; initialize to zero to observe only this call. |

```c
void mpd_qxor ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

Logical Xor

**Native result:** `void`.

**Call shape [`mpd_qxor`](../number.lm2#L9130):**

```lm2
number\decimal\mpdecimal\qxor(input_result input_a input_b input_ctx input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:3189](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-3189)

Source: [mpdecimal.c:3187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3187) · [mpdecimal.h.in:450](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L450) · [mpdecimal.c:3189](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3189) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_f065b1982630f0cd"></a>
## `mpd_radix`

### Arguments

No arguments.

**LMX result type:** `long`.

```c
long mpd_radix ( void )
```

Radix

**Native result:** `long`.

**Call shape [`mpd_radix`](../number.lm2#L10589):**

```lm2
number\decimal\mpdecimal\radix()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [mpdecimal.c:398](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-398)

Source: [mpdecimal.c:396](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L396) · [mpdecimal.h.in:719](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L719)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_7432ef6918014c08"></a>
## `mpd_realloc`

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

realloc with overflow checking

**Native result:** `void *`.

**Call shape [`mpd_realloc`](../number.lm2#L6900):**

```lm2
number\decimal\mpdecimal\realloc(input_ptr input_nmemb input_size input_err)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpalloc.c:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpalloc.c&lang=en#line-109)

Source: [mpalloc.c:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpalloc.c#L107) · [mpdecimal.h.in:782](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L782)

**Further reading:** [DevDocs: realloc (related C operation)](https://devdocs.io/c/memory/realloc) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_9c6e3b286c77684b"></a>
## `mpd_reduce`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a with unnecessary trailing coefficient zeros removed. The stored numeric value is replaced by the result. |
| `a` | `@const_mpd_t` | [in] Decimal input used to compute a with unnecessary trailing coefficient zeros removed. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_reduce ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_reduce`](../number.lm2#L9722):**

```lm2
number\decimal\mpdecimal\reduce(input_result input_a input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpsignal.c:889](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-889)

Source: [mpdecimal.h.in:640](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L640) · [mpsignal.c:889](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L889) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_930566aece8b5697"></a>
## `mpd_rem`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@mpd_t` | [out] Initialized decimal destination receiving the remainder of a divided by b. The stored numeric value is replaced by the result. |
| `a` | `@const_mpd_t` | [in] Dividend whose remainder is computed. |
| `b` | `@const_mpd_t` | [in] Divisor used to compute the remainder. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_rem ( mpd_t * r , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_rem`](../number.lm2#L9280):**

```lm2
number\decimal\mpdecimal\rem(input_r input_a input_b input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpsignal.c:897](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-897)

Source: [mpdecimal.h.in:641](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L641) · [mpsignal.c:897](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L897) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_e3dfa222a01b0454"></a>
## `mpd_rem_near`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@mpd_t` | [out] Initialized decimal destination receiving the remainder using the nearest integer quotient, with ties to an even quotient. The stored numeric value is replaced by the result. |
| `a` | `@const_mpd_t` | [in] Dividend. |
| `b` | `@const_mpd_t` | [in] Divisor. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_rem_near ( mpd_t * r , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_rem_near`](../number.lm2#L9290):**

```lm2
number\decimal\mpdecimal\rem_near(input_r input_a input_b input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpsignal.c:905](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-905)

Source: [mpdecimal.h.in:642](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L642) · [mpsignal.c:905](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L905) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_e46e832305fff667"></a>
## `mpd_rescale`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a rescaled to decimal exponent exp. The stored numeric value is replaced by the result. |
| `a` | `@const_mpd_t` | [in] Decimal value whose quantum is changed. |
| `exp` | `mpd_ssize_t` | [in] Requested decimal exponent of the result, determining the position of its least significant coefficient digit. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_rescale ( mpd_t * result , const mpd_t * a , mpd_ssize_t exp , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_rescale`](../number.lm2#L8339):**

```lm2
number\decimal\mpdecimal\rescale(input_result input_a input_exp input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpsignal.c:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-881)

Source: [mpdecimal.h.in:639](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L639) · [mpsignal.c:881](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L881) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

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

**Call shape [`mpd_resize`](../number.lm2#L7761):**

```lm2
number\decimal\mpdecimal\resize(input_result input_nwords input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:588](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-588)

Source: [mpdecimal.h.in:795](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L795) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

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

**Call shape [`mpd_resize_zero`](../number.lm2#L7769):**

```lm2
number\decimal\mpdecimal\resize_zero(input_result input_nwords input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:599](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-599)

Source: [mpdecimal.h.in:796](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L796) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_c5c5029b23f8741e"></a>
## `mpd_rotate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving the coefficient of a rotated by b decimal digits within the context precision. The stored numeric value is replaced by the result. |
| `a` | `@const_mpd_t` | [in] Decimal value whose coefficient digits are rotated. |
| `b` | `@const_mpd_t` | [in] Signed digit count, represented as an integer with exponent zero; positive rotates left and negative rotates right. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_rotate ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_rotate`](../number.lm2#L9458):**

```lm2
number\decimal\mpdecimal\rotate(input_result input_a input_b input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpsignal.c:398](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-398)

Source: [mpdecimal.h.in:590](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L590) · [mpsignal.c:398](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L398) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_86352a1681e974ab"></a>
## `mpd_round_to_int`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a rounded to an integral value with the context rounding mode. The stored numeric value is replaced by the result. |
| `a` | `@const_mpd_t` | [in] Decimal input used to compute a rounded to an integral value with the context rounding mode. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_round_to_int ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_round_to_int`](../number.lm2#L9732):**

```lm2
number\decimal\mpdecimal\round_to_int(input_result input_a input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpsignal.c:921](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-921)

Source: [mpdecimal.h.in:644](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L644) · [mpsignal.c:921](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L921) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Numeric conversions (related C reference)](https://devdocs.io/c/language/conversion) · [Wikipedia: Rounding](https://en.wikipedia.org/wiki/Rounding) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_b9c598e307f2610e"></a>
## `mpd_round_to_intx`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a rounded to an integral value, reporting inexact/rounded conditions. The stored numeric value is replaced by the result. |
| `a` | `@const_mpd_t` | [in] Decimal input used to compute a rounded to an integral value, reporting inexact/rounded conditions. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_round_to_intx ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_round_to_intx`](../number.lm2#L9742):**

```lm2
number\decimal\mpdecimal\round_to_intx(input_result input_a input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpsignal.c:913](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-913)

Source: [mpdecimal.h.in:643](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L643) · [mpsignal.c:913](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L913) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Rounding](https://en.wikipedia.org/wiki/Rounding) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_efadacc0e1ed6a0d"></a>
## `mpd_same_quantum`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `b` | `@const_mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |

**LMX result type:** `int`.

```c
int mpd_same_quantum ( const mpd_t * a , const mpd_t * b )
```

**Native result:** `int`.

**Call shape [`mpd_same_quantum`](../number.lm2#L10719):**

```lm2
number\decimal\mpdecimal\same_quantum(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:7536](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-7536)

Source: [mpdecimal.h.in:451](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L451) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_5d7cba2ff2aa429f"></a>
## `mpd_scaleb`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a multiplied by 10 to the power b. The stored numeric value is replaced by the result. |
| `a` | `@const_mpd_t` | [in] Decimal value whose exponent is adjusted. |
| `b` | `@const_mpd_t` | [in] Integer exponent increment, represented with decimal exponent zero; the implementation checks the context-dependent allowed range. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_scaleb ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_scaleb`](../number.lm2#L9469):**

```lm2
number\decimal\mpdecimal\scaleb(input_result input_a input_b input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpsignal.c:406](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-406)

Source: [mpdecimal.h.in:591](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L591) · [mpsignal.c:406](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L406) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_7cdd6d59b4a78de9"></a>
## `mpd_set_const_data`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |

```c
void mpd_set_const_data ( mpd_t * result )
```

Set data to const

**Native result:** `void`.

**Call shape [`mpd_set_const_data`](../number.lm2#L10991):**

```lm2
number\decimal\mpdecimal\set_const_data(input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:717](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-717)

Source: [mpdecimal.c:715](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L715) · [mpdecimal.h.in:748](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L748) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_696c1de3b48d09ac"></a>
## `mpd_set_dynamic`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |

```c
void mpd_set_dynamic ( mpd_t * result )
```

Set to dynamic

**Native result:** `void`.

**Call shape [`mpd_set_dynamic`](../number.lm2#L10997):**

```lm2
number\decimal\mpdecimal\set_dynamic(input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:680](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-680)

Source: [mpdecimal.c:678](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L678) · [mpdecimal.h.in:743](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L743) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_7fa2e124afca33ec"></a>
## `mpd_set_dynamic_data`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |

```c
void mpd_set_dynamic_data ( mpd_t * result )
```

Set data to dynamic

**Native result:** `void`.

**Call shape [`mpd_set_dynamic_data`](../number.lm2#L11003):**

```lm2
number\decimal\mpdecimal\set_dynamic_data(input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:694](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-694)

Source: [mpdecimal.c:692](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L692) · [mpdecimal.h.in:745](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L745) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_4a879a9d551a11b3"></a>
## `mpd_set_flags`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `flags` | `uint8_t` | Representation flags stored on the decimal object, distinct from arithmetic status flags. † |

```c
void mpd_set_flags ( mpd_t * result , uint8_t flags )
```

Set flags, preserving memory attributes.

**Native result:** `void`.

**Call shape [`mpd_set_flags`](../number.lm2#L10254):**

```lm2
number\decimal\mpdecimal\set_flags(input_result input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:732](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-732)

Source: [mpdecimal.c:730](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L730) · [mpdecimal.h.in:750](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L750) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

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

**Call shape [`mpd_set_i32`](../number.lm2#L7593):**

```lm2
number\decimal\mpdecimal\set_i32(input_result input_a input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpsignal.c:197](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-197)

Source: [mpdecimal.h.in:565](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L565) · [mpsignal.c:197](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L197) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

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

**Call shape [`mpd_set_i64`](../number.lm2#L7650):**

```lm2
number\decimal\mpdecimal\set_i64(input_result input_a input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpsignal.c:206](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-206)

Source: [mpdecimal.h.in:569](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L569) · [mpsignal.c:206](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L206) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_9c9572159f27bf97"></a>
## `mpd_set_infinity`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |

```c
void mpd_set_infinity ( mpd_t * result )
```

Set infinity

**Native result:** `void`.

**Call shape [`mpd_set_infinity`](../number.lm2#L11009):**

```lm2
number\decimal\mpdecimal\set_infinity(input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:642](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-642)

Source: [mpdecimal.c:640](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L640) · [mpdecimal.h.in:738](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L738) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_fb680819e2214c44"></a>
## `mpd_set_negative`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |

```c
void mpd_set_negative ( mpd_t * result )
```

Set to negative

**Native result:** `void`.

**Call shape [`mpd_set_negative`](../number.lm2#L11015):**

```lm2
number\decimal\mpdecimal\set_negative(input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:666](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-666)

Source: [mpdecimal.c:664](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L664) · [mpdecimal.h.in:741](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L741) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_62db07bba1f38cc0"></a>
## `mpd_set_positive`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |

```c
void mpd_set_positive ( mpd_t * result )
```

Set to positive

**Native result:** `void`.

**Call shape [`mpd_set_positive`](../number.lm2#L11021):**

```lm2
number\decimal\mpdecimal\set_positive(input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:673](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-673)

Source: [mpdecimal.c:671](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L671) · [mpdecimal.h.in:742](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L742) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_c2f97f04a02f75a1"></a>
## `mpd_set_qnan`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |

```c
void mpd_set_qnan ( mpd_t * result )
```

Set qNaN

**Native result:** `void`.

**Call shape [`mpd_set_qnan`](../number.lm2#L11027):**

```lm2
number\decimal\mpdecimal\set_qnan(input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:650](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-650)

Source: [mpdecimal.c:648](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L648) · [mpdecimal.h.in:739](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L739) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_845fb43957813535"></a>
## `mpd_set_shared_data`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |

```c
void mpd_set_shared_data ( mpd_t * result )
```

Set data to shared

**Native result:** `void`.

**Call shape [`mpd_set_shared_data`](../number.lm2#L11033):**

```lm2
number\decimal\mpdecimal\set_shared_data(input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:709](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-709)

Source: [mpdecimal.c:707](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L707) · [mpdecimal.h.in:747](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L747) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_bcabcce5036cb73e"></a>
## `mpd_set_sign`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `sign` | `uint8_t` | Sign bit to apply to the decimal value. † |

```c
void mpd_set_sign ( mpd_t * result , uint8_t sign )
```

Set sign

**Native result:** `void`.

**Call shape [`mpd_set_sign`](../number.lm2#L10265):**

```lm2
number\decimal\mpdecimal\set_sign(input_result input_sign)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:624](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-624)

Source: [mpdecimal.c:622](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L622) · [mpdecimal.h.in:735](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L735) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_6f0371a9040fc06d"></a>
## `mpd_set_snan`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |

```c
void mpd_set_snan ( mpd_t * result )
```

Set sNaN

**Native result:** `void`.

**Call shape [`mpd_set_snan`](../number.lm2#L11039):**

```lm2
number\decimal\mpdecimal\set_snan(input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:658](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-658)

Source: [mpdecimal.c:656](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L656) · [mpdecimal.h.in:740](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L740) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_a209d3fa84fe84a6"></a>
## `mpd_set_ssize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving the supplied native integer as a decimal value. The stored numeric value is replaced by the result. |
| `a` | `mpd_ssize_t` | [in] Native integer value to store in the decimal destination. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_set_ssize ( mpd_t * result , mpd_ssize_t a , mpd_context_t * ctx )
```

set mpd from signed integer

**Native result:** `void`.

**Call shape [`mpd_set_ssize`](../number.lm2#L7736):**

```lm2
number\decimal\mpdecimal\set_ssize(input_result input_a input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpsignal.c:189](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-189)

Source: [mpsignal.c:187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L187) · [mpdecimal.h.in:564](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L564) · [mpsignal.c:189](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L189) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_fe43a77da9c31e6d"></a>
## `mpd_set_static`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |

```c
void mpd_set_static ( mpd_t * result )
```

Set to static

**Native result:** `void`.

**Call shape [`mpd_set_static`](../number.lm2#L11045):**

```lm2
number\decimal\mpdecimal\set_static(input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:687](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-687)

Source: [mpdecimal.c:685](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L685) · [mpdecimal.h.in:744](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L744) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_99cd67865d0c4ad2"></a>
## `mpd_set_static_data`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |

```c
void mpd_set_static_data ( mpd_t * result )
```

Set data to static

**Native result:** `void`.

**Call shape [`mpd_set_static_data`](../number.lm2#L11051):**

```lm2
number\decimal\mpdecimal\set_static_data(input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:701](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-701)

Source: [mpdecimal.c:699](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L699) · [mpdecimal.h.in:746](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L746) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_eb39b3f1d3245c8c"></a>
## `mpd_set_string`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving the decimal value parsed from s. The stored numeric value is replaced by the result. |
| `s` | `const_char_ptr` | [in] Zero-terminated decimal text to parse, including its sign, coefficient and optional exponent or supported special-value spelling. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_set_string ( mpd_t * result , const char * s , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_set_string`](../number.lm2#L7441):**

```lm2
number\decimal\mpdecimal\set_string(input_result input_s input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpsignal.c:118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-118)

Source: [mpdecimal.h.in:558](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L558) · [mpsignal.c:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L118) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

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

**Call shape [`mpd_set_u32`](../number.lm2#L10147):**

```lm2
number\decimal\mpdecimal\set_u32(input_result input_a input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpsignal.c:224](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-224)

Source: [mpdecimal.h.in:567](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L567) · [mpsignal.c:224](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L224) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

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

**Call shape [`mpd_set_u64`](../number.lm2#L10218):**

```lm2
number\decimal\mpdecimal\set_u64(input_result input_a input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpsignal.c:233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-233)

Source: [mpdecimal.h.in:570](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L570) · [mpsignal.c:233](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L233) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_c061783771108727"></a>
## `mpd_set_uint`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving the supplied native integer as a decimal value. The stored numeric value is replaced by the result. |
| `a` | `mpd_uint_t` | [in] Native integer value to store in the decimal destination. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_set_uint ( mpd_t * result , mpd_uint_t a , mpd_context_t * ctx )
```

set mpd from unsigned integer

**Native result:** `void`.

**Call shape [`mpd_set_uint`](../number.lm2#L7854):**

```lm2
number\decimal\mpdecimal\set_uint(input_result input_a input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpsignal.c:216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-216)

Source: [mpsignal.c:214](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L214) · [mpdecimal.h.in:566](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L566) · [mpsignal.c:216](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L216) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_20c51e6173227caf"></a>
## `mpd_setdigits`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |

```c
void mpd_setdigits ( mpd_t * result )
```

set number of decimal digits in the coefficient

Set digits. Assumption: result->len is initialized and > 0.

**Native result:** `void`.

**Call shape [`mpd_setdigits`](../number.lm2#L11057):**

```lm2
number\decimal\mpdecimal\setdigits(input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:616](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-616)

Source: [mpdecimal.c:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L614) · [mpdecimal.h.in:733](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L733) · [mpdecimal.h.in:734](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L734) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_d984798d3580c9d6"></a>
## `mpd_seterror`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `flags` | `uint32_t` | Decimal condition bits to record and, for the signaling entry point, test against enabled traps. † |
| `status` | `@uint32_t` | Bit-mask accumulator receiving arithmetic, conversion or allocation conditions via bitwise OR. † |

```c
void mpd_seterror ( mpd_t * result , uint32_t flags , uint32_t * status )
```

set to NaN with error flags

Set result of NaN with an error status

**Native result:** `void`.

**Call shape [`mpd_seterror`](../number.lm2#L10171):**

```lm2
number\decimal\mpdecimal\seterror(input_result input_flags input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:1086](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1086)

Source: [mpdecimal.c:1084](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1084) · [mpdecimal.h.in:393](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L393) · [mpdecimal.h.in:394](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L394) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_449b5b3db138e472"></a>
## `mpd_setminalloc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `mpd_ssize_t` | Minimum coefficient allocation measured in mpd_uint_t words. † |

```c
void mpd_setminalloc ( mpd_ssize_t n )
```

Set guaranteed minimum number of coefficient words. The function may be used once at program start. Setting MPD_MINALLOC to out-of-bounds values is a catastrophic error, so in that case the function exits rather than relying on the user to check a return value.

**Native result:** `void`.

**Call shape [`mpd_setminalloc`](../number.lm2#L10498):**

```lm2
number\decimal\mpdecimal\setminalloc(input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [context.c:50](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=en#line-50)

Source: [context.c:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/context.c#L45) · [mpdecimal.h.in:268](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L268)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_73e9658e26b13252"></a>
## `mpd_setspecial`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `sign` | `uint8_t` | Sign bit to apply to the decimal value. † |
| `type` | `uint8_t` | Special-value category such as infinity or NaN. † |

```c
void mpd_setspecial ( mpd_t * result , uint8_t sign , uint8_t type )
```

set a special with sign and type

Set a special number from a triple

**Native result:** `void`.

**Call shape [`mpd_setspecial`](../number.lm2#L10279):**

```lm2
number\decimal\mpdecimal\setspecial(input_result input_sign input_type)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:1076](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-1076)

Source: [mpdecimal.c:1074](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1074) · [mpdecimal.h.in:395](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L395) · [mpdecimal.h.in:396](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L396) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_ff500135bebfbb6d"></a>
## `mpd_sh_alloc`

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

struct hack malloc with overflow checking

**Native result:** `void *`.

**Call shape [`mpd_sh_alloc`](../number.lm2#L10446):**

```lm2
number\decimal\mpdecimal\sh_alloc(input_struct_size input_nmemb input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpalloc.c:131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpalloc.c&lang=en#line-131)

Source: [mpalloc.c:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpalloc.c#L129) · [mpdecimal.h.in:783](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L783)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_ebbd3b7c86b18cb7"></a>
## `mpd_shift`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving the coefficient of a shifted by b decimal digits. The stored numeric value is replaced by the result. |
| `a` | `@const_mpd_t` | [in] Decimal value whose coefficient is shifted. |
| `b` | `@const_mpd_t` | [in] Signed decimal-digit shift count, represented as an integer with exponent zero; positive shifts left and negative shifts right. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_shift ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_shift`](../number.lm2#L9480):**

```lm2
number\decimal\mpdecimal\shift(input_result input_a input_b input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpsignal.c:441](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-441)

Source: [mpdecimal.h.in:595](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L595) · [mpsignal.c:441](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L441) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_73d0eed52429178c"></a>
## `mpd_shiftl`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `a` | `@const_mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `n` | `mpd_ssize_t` | Number of decimal coefficient digits to shift left or right. † |
| `ctx` | `@mpd_context_t` | Decimal arithmetic context: precision, exponent limits, rounding mode, traps and status flags. |

```c
void mpd_shiftl ( mpd_t * result , const mpd_t * a , mpd_ssize_t n , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_shiftl`](../number.lm2#L8370):**

```lm2
number\decimal\mpdecimal\shiftl(input_result input_a input_n input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpsignal.c:414](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-414)

Source: [mpdecimal.h.in:592](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L592) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_955eea628b7a2a13"></a>
## `mpd_shiftn`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `a` | `@const_mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `n` | `mpd_ssize_t` | Signed decimal digit shift; the sign selects left versus right. † |
| `ctx` | `@mpd_context_t` | Decimal arithmetic context: precision, exponent limits, rounding mode, traps and status flags. |

```c
void mpd_shiftn ( mpd_t * result , const mpd_t * a , mpd_ssize_t n , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_shiftn`](../number.lm2#L8379):**

```lm2
number\decimal\mpdecimal\shiftn(input_result input_a input_n input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpsignal.c:433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-433)

Source: [mpdecimal.h.in:594](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L594) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_8af0624450a22123"></a>
## `mpd_shiftr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `a` | `@const_mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `n` | `mpd_ssize_t` | Number of decimal coefficient digits to shift left or right. † |
| `ctx` | `@mpd_context_t` | Decimal arithmetic context: precision, exponent limits, rounding mode, traps and status flags. |

**LMX result type:** `mpd_uint_t`.

```c
mpd_uint_t mpd_shiftr ( mpd_t * result , const mpd_t * a , mpd_ssize_t n , mpd_context_t * ctx )
```

**Native result:** `mpd_uint_t`.

**Call shape [`mpd_shiftr`](../number.lm2#L8355):**

```lm2
number\decimal\mpdecimal\shiftr(input_result input_a input_n input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpsignal.c:422](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-422)

Source: [mpdecimal.h.in:593](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L593) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_d34a5e3ddeed4266"></a>
## `mpd_sign`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `@const_mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |

**LMX result type:** `uint8_t`.

```c
uint8_t mpd_sign ( const mpd_t * dec )
```

0 if dec is positive, 1 if dec is negative

**Native result:** `uint8_t`.

**Call shape [`mpd_sign`](../number.lm2#L10897):**

```lm2
number\decimal\mpdecimal\sign(input_dec)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:384](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-384)

Source: [mpdecimal.c:382](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L382) · [mpdecimal.h.in:715](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L715) · [mpdecimal.h.in:716](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L716) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_6b30829bfd70e2c6"></a>
## `mpd_signcpy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `a` | `@const_mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |

```c
void mpd_signcpy ( mpd_t * result , const mpd_t * a )
```

copy sign from another decimal

Copy sign from another decimal

**Native result:** `void`.

**Call shape [`mpd_signcpy`](../number.lm2#L7922):**

```lm2
number\decimal\mpdecimal\signcpy(input_result input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:632](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-632)

Source: [mpdecimal.c:630](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L630) · [mpdecimal.h.in:736](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L736) · [mpdecimal.h.in:737](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L737) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_ec944a3a3d0217e0"></a>
## `mpd_sizeinbase`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `base` | `uint32_t` | Radix used for the external unsigned-digit representation. † |

**LMX result type:** `size_t`.

```c
size_t mpd_sizeinbase ( const mpd_t * a , uint32_t base )
```

Space needed to represent an integer mpd_t in base 'base'.

**Native result:** `size_t`.

**Call shape [`mpd_sizeinbase`](../number.lm2#L7267):**

```lm2
number\decimal\mpdecimal\sizeinbase(input_a input_base)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:8225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-8225)

Source: [mpdecimal.c:8223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L8223) · [mpdecimal.h.in:533](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L533) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_2f8fb6fa09f49f91"></a>
## `mpd_snprint_flags`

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

print conditions to buffer, separated by spaces

**Native result:** `int`.

**Call shape [`mpd_snprint_flags`](../number.lm2#L6915):**

```lm2
number\decimal\mpdecimal\snprint_flags(input_dest input_nmemb input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [io.c:1478](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=en#line-1478)

Source: [io.c:1476](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/io.c#L1476) · [mpdecimal.h.in:381](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L381)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_d37617e3865b5ae4"></a>
## `mpd_sqrt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving the square root of a. The stored numeric value is replaced by the result. |
| `a` | `@const_mpd_t` | [in] Decimal input used to compute the square root of a. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_sqrt ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_sqrt`](../number.lm2#L9751):**

```lm2
number\decimal\mpdecimal\sqrt(input_result input_a input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpsignal.c:953](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-953)

Source: [mpdecimal.h.in:648](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L648) · [mpsignal.c:953](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L953) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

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

**Call shape [`mpd_sset_i32`](../number.lm2#L7603):**

```lm2
number\decimal\mpdecimal\sset_i32(input_result input_a input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpsignal.c:143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-143)

Source: [mpdecimal.h.in:561](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L561) · [mpsignal.c:143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L143) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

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

**Call shape [`mpd_sset_i64`](../number.lm2#L7660):**

```lm2
number\decimal\mpdecimal\sset_i64(input_result input_a input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpsignal.c:152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-152)

Source: [mpdecimal.h.in:669](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L669) · [mpsignal.c:152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L152) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_3d124cfe6ed39ab2"></a>
## `mpd_sset_ssize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Static decimal destination with existing coefficient storage for at least two mpd_uint_t words, receiving the supplied native integer as a decimal value. This setter uses the supplied storage directly. |
| `a` | `mpd_ssize_t` | [in] Native integer value to store in the decimal destination. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_sset_ssize ( mpd_t * result , mpd_ssize_t a , mpd_context_t * ctx )
```

set static mpd from signed integer

**Native result:** `void`.

**Call shape [`mpd_sset_ssize`](../number.lm2#L7747):**

```lm2
number\decimal\mpdecimal\sset_ssize(input_result input_a input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpsignal.c:135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-135)

Source: [mpsignal.c:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L133) · [mpdecimal.h.in:560](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L560) · [mpsignal.c:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L135) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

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

**Call shape [`mpd_sset_u32`](../number.lm2#L10157):**

```lm2
number\decimal\mpdecimal\sset_u32(input_result input_a input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpsignal.c:170](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-170)

Source: [mpdecimal.h.in:563](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L563) · [mpsignal.c:170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L170) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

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

**Call shape [`mpd_sset_u64`](../number.lm2#L10228):**

```lm2
number\decimal\mpdecimal\sset_u64(input_result input_a input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpsignal.c:179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-179)

Source: [mpdecimal.h.in:670](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L670) · [mpsignal.c:179](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L179) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_c380eb506f2570ac"></a>
## `mpd_sset_uint`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Static decimal destination with existing coefficient storage for at least two mpd_uint_t words, receiving the supplied native integer as a decimal value. This setter uses the supplied storage directly. |
| `a` | `mpd_uint_t` | [in] Native integer value to store in the decimal destination. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_sset_uint ( mpd_t * result , mpd_uint_t a , mpd_context_t * ctx )
```

set static mpd from unsigned integer

**Native result:** `void`.

**Call shape [`mpd_sset_uint`](../number.lm2#L7865):**

```lm2
number\decimal\mpdecimal\sset_uint(input_result input_a input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpsignal.c:162](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-162)

Source: [mpsignal.c:160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L160) · [mpdecimal.h.in:562](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L562) · [mpsignal.c:162](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L162) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_17e994e2adea7842"></a>
## `mpd_sub`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination whose value is replaced with a - b, rounded according to ctx. Supply decimal storage such as an object returned by mpd_qnew or mpd_new; its previous numeric value is not an operand. |
| `a` | `@const_mpd_t` | [in] Decimal minuend: the value from which b is subtracted. |
| `b` | `@const_mpd_t` | [in] Decimal subtrahend: the value subtracted from a. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic settings for precision, exponent limits, rounding and clamp. The operation also ORs its condition flags into ctx.status and invokes the trap handler for conditions selected by ctx.traps. |

```c
void mpd_sub ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_sub`](../number.lm2#L9492):**

```lm2
number\decimal\mpdecimal\sub(input_result input_a input_b input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpsignal.c:503](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-503)

Source: [mpdecimal.h.in:606](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L606) · [mpsignal.c:502](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L502) · [mpdecimal.h.in:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L203) · [context.c:277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/context.c#L277) · [mpalloc.c:180](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpalloc.c#L180)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_6c7b4439dea41840"></a>
## `mpd_sub_i32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a - b. The stored numeric value is replaced by the result. |
| `a` | `@const_mpd_t` | [in] Minuend: value from which b is subtracted. |
| `b` | `int32_t` | [in] Subtrahend: value subtracted from a. This entry point receives b as a native integer and converts it to decimal for the arithmetic. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_sub_i32 ( mpd_t * result , const mpd_t * a , int32_t b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_sub_i32`](../number.lm2#L8036):**

```lm2
number\decimal\mpdecimal\sub_i32(input_result input_a input_b input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpsignal.c:571](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-571)

Source: [mpdecimal.h.in:608](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L608) · [mpsignal.c:571](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L571) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_cf648ea1e37d78bf"></a>
## `mpd_sub_i64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a - b. The stored numeric value is replaced by the result. |
| `a` | `@const_mpd_t` | [in] Minuend: value from which b is subtracted. |
| `b` | `int64_t` | [in] Subtrahend: value subtracted from a. This entry point receives b as a native integer and converts it to decimal for the arithmetic. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_sub_i64 ( mpd_t * result , const mpd_t * a , int64_t b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_sub_i64`](../number.lm2#L8151):**

```lm2
number\decimal\mpdecimal\sub_i64(input_result input_a input_b input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpsignal.c:580](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-580)

Source: [mpdecimal.h.in:653](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L653) · [mpsignal.c:580](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L580) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_48eeae7501a0b7f7"></a>
## `mpd_sub_ssize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a - b. The stored numeric value is replaced by the result. |
| `a` | `@const_mpd_t` | [in] Minuend: value from which b is subtracted. |
| `b` | `mpd_ssize_t` | [in] Subtrahend: value subtracted from a. This entry point receives b as a native integer and converts it to decimal for the arithmetic. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_sub_ssize ( mpd_t * result , const mpd_t * a , mpd_ssize_t b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_sub_ssize`](../number.lm2#L8322):**

```lm2
number\decimal\mpdecimal\sub_ssize(input_result input_a input_b input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpsignal.c:563](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-563)

Source: [mpdecimal.h.in:607](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L607) · [mpsignal.c:563](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L563) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_f208c54809865e57"></a>
## `mpd_sub_u32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a - b. The stored numeric value is replaced by the result. |
| `a` | `@const_mpd_t` | [in] Minuend: value from which b is subtracted. |
| `b` | `uint32_t` | [in] Subtrahend: value subtracted from a. This entry point receives b as a native integer and converts it to decimal for the arithmetic. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_sub_u32 ( mpd_t * result , const mpd_t * a , uint32_t b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_sub_u32`](../number.lm2#L9911):**

```lm2
number\decimal\mpdecimal\sub_u32(input_result input_a input_b input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpsignal.c:597](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-597)

Source: [mpdecimal.h.in:610](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L610) · [mpsignal.c:597](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L597) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_11a7b35a18b2263b"></a>
## `mpd_sub_u64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a - b. The stored numeric value is replaced by the result. |
| `a` | `@const_mpd_t` | [in] Minuend: value from which b is subtracted. |
| `b` | `uint64_t` | [in] Subtrahend: value subtracted from a. This entry point receives b as a native integer and converts it to decimal for the arithmetic. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_sub_u64 ( mpd_t * result , const mpd_t * a , uint64_t b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_sub_u64`](../number.lm2#L10026):**

```lm2
number\decimal\mpdecimal\sub_u64(input_result input_a input_b input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpsignal.c:606](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-606)

Source: [mpdecimal.h.in:654](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L654) · [mpsignal.c:606](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L606) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_7aedc756f877e822"></a>
## `mpd_sub_uint`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving a - b. The stored numeric value is replaced by the result. |
| `a` | `@const_mpd_t` | [in] Minuend: value from which b is subtracted. |
| `b` | `mpd_uint_t` | [in] Subtrahend: value subtracted from a. This entry point receives b as a native integer and converts it to decimal for the arithmetic. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_sub_uint ( mpd_t * result , const mpd_t * a , mpd_uint_t b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_sub_uint`](../number.lm2#L8530):**

```lm2
number\decimal\mpdecimal\sub_uint(input_result input_a input_b input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpsignal.c:589](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-589)

Source: [mpdecimal.h.in:609](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L609) · [mpsignal.c:589](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L589) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_be3b64fd80f351ac"></a>
## `mpd_to_eng`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `@const_mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `fmt` | `int` | Nonzero selects uppercase letters in the formatted number; zero selects lowercase. † |

**LMX result type:** `@char`.

```c
char * mpd_to_eng ( const mpd_t * dec , int fmt )
```

**Native result:** `char *`.

**Call shape [`mpd_to_eng`](../number.lm2#L6993):**

```lm2
number\decimal\mpdecimal\to_eng(input_dec input_fmt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [io.c:660](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=en#line-660)

Source: [mpdecimal.h.in:369](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L369) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Scientific notation](https://en.wikipedia.org/wiki/Scientific_notation) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_27bc65fbb08e2ac4"></a>
## `mpd_to_eng_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `res` | `@@char` | Destination for the pointer to the generated numeric string. † |
| `dec` | `@const_mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `fmt` | `int` | Nonzero selects uppercase letters in the formatted number; zero selects lowercase. † |

**LMX result type:** `mpd_ssize_t`.

```c
mpd_ssize_t mpd_to_eng_size ( char * * res , const mpd_t * dec , int fmt )
```

**Native result:** `mpd_ssize_t`.

**Call shape [`mpd_to_eng_size`](../number.lm2#L10305):**

```lm2
number\decimal\mpdecimal\to_eng_size(input_res input_dec input_fmt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [io.c:680](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=en#line-680)

Source: [mpdecimal.h.in:371](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L371) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Scientific notation](https://en.wikipedia.org/wiki/Scientific_notation) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_c66a0b2cee26d33b"></a>
## `mpd_to_sci`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `@const_mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `fmt` | `int` | Nonzero selects uppercase letters in the formatted number; zero selects lowercase. † |

**LMX result type:** `@char`.

```c
char * mpd_to_sci ( const mpd_t * dec , int fmt )
```

output to a string

**Native result:** `char *`.

**Call shape [`mpd_to_sci`](../number.lm2#L7000):**

```lm2
number\decimal\mpdecimal\to_sci(input_dec input_fmt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [io.c:649](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=en#line-649)

Source: [mpdecimal.h.in:367](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L367) · [mpdecimal.h.in:368](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L368) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_bb338f5ca9b58195"></a>
## `mpd_to_sci_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `res` | `@@char` | Destination for the pointer to the generated numeric string. † |
| `dec` | `@const_mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |
| `fmt` | `int` | Nonzero selects uppercase letters in the formatted number; zero selects lowercase. † |

**LMX result type:** `mpd_ssize_t`.

```c
mpd_ssize_t mpd_to_sci_size ( char * * res , const mpd_t * dec , int fmt )
```

**Native result:** `mpd_ssize_t`.

**Call shape [`mpd_to_sci_size`](../number.lm2#L10312):**

```lm2
number\decimal\mpdecimal\to_sci_size(input_res input_dec input_fmt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [io.c:671](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=en#line-671)

Source: [mpdecimal.h.in:370](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L370) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_d473c0bb2cc674ce"></a>
## `mpd_trail_zeros`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec` | `@const_mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |

**LMX result type:** `mpd_ssize_t`.

```c
mpd_ssize_t mpd_trail_zeros ( const mpd_t * dec )
```

Return number of trailing zeros. No errors are possible.

**Native result:** `mpd_ssize_t`.

**Call shape [`mpd_trail_zeros`](../number.lm2#L10877):**

```lm2
number\decimal\mpdecimal\trail_zeros(input_dec)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:927](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-927)

Source: [mpdecimal.c:925](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L925) · [mpdecimal.h.in:726](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L726) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_3dd4a717653dfa48"></a>
## `mpd_trunc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving the integral part of a truncated toward zero. The stored numeric value is replaced by the result. |
| `a` | `@const_mpd_t` | [in] Decimal input used to compute the integral part of a truncated toward zero. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_trunc ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_trunc`](../number.lm2#L9760):**

```lm2
number\decimal\mpdecimal\trunc(input_result input_a input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpsignal.c:929](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-929)

Source: [mpdecimal.h.in:645](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L645) · [mpsignal.c:929](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L929) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: trunc (related C operation)](https://devdocs.io/c/numeric/math/trunc) · [Wikipedia: Rounding](https://en.wikipedia.org/wiki/Rounding) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_d88161a96035c632"></a>
## `mpd_uint_zero`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@mpd_uint_t` | Coefficient-word array to fill with zeros. † |
| `len` | `mpd_size_t` | Number of coefficient words to clear. † |

```c
void mpd_uint_zero ( mpd_uint_t * dest , mpd_size_t len )
```

Fill destination with zeros

**Native result:** `void`.

**Call shape [`mpd_uint_zero`](../number.lm2#L10291):**

```lm2
number\decimal\mpdecimal\uint_zero(input_dest input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:452](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-452)

Source: [mpdecimal.c:450](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L450) · [mpdecimal.h.in:790](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L790)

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

**Call shape [`mpd_validate_lconv`](../number.lm2#L10958):**

```lm2
number\decimal\mpdecimal\validate_lconv(input_spec)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [io.c:767](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=en#line-767)

Source: [mpdecimal.h.in:372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L372) · [mpdecimal.h.in:354](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L354)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_e8ef50354fd09630"></a>
## `mpd_version`

### Arguments

No arguments.

**LMX result type:** `const_char_ptr`.

```c
const char * mpd_version ( void )
```

**Native result:** `const char *`.

**Call shape [`mpd_version`](../number.lm2#L10580):**

```lm2
number\decimal\mpdecimal\version()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [mpdecimal.c:129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-129)

Source: [mpdecimal.h.in:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L76)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_d105d3542d797f06"></a>
## `mpd_word_digits`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `word` | `mpd_uint_t` | Internal coefficient word inspected for parity, extreme decimal digit or decimal digit count. † |

**LMX result type:** `int`.

```c
int mpd_word_digits ( mpd_uint_t word )
```

Digits in a word, primarily useful for the most significant word.

**Native result:** `int`.

**Call shape [`mpd_word_digits`](../number.lm2#L10571):**

```lm2
number\decimal\mpdecimal\word_digits(input_word)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [mpdecimal.c:142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-142) · [mpdecimal.c:179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-179)

Source: [mpdecimal.c:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L140) · [mpdecimal.h.in:682](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L682)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_89c6527768ba62f2"></a>
## `mpd_xor`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | [out] Initialized decimal destination receiving the digitwise logical XOR of a and b. The stored numeric value is replaced by the result. |
| `a` | `@const_mpd_t` | [in] First logical decimal operand: nonnegative, exponent zero, and coefficient digits 0 or 1. |
| `b` | `@const_mpd_t` | [in] Second logical decimal operand: nonnegative, exponent zero, and coefficient digits 0 or 1. |
| `ctx` | `@mpd_context_t` | [in,out] Arithmetic context supplying decimal precision, exponent limits, rounding and clamp mode. This nonquiet entry point also accumulates conditions in ctx.status and dispatches enabled traps. |

```c
void mpd_xor ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape [`mpd_xor`](../number.lm2#L9504):**

```lm2
number\decimal\mpdecimal\xor(input_result input_a input_b input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpsignal.c:449](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=en#line-449)

Source: [mpdecimal.h.in:596](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L596) · [mpsignal.c:449](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L449) · [mpdecimal.h.in:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L1)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)


<a id="method-capi_535f4954735a01ca"></a>
## `mpd_zerocoeff`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@mpd_t` | Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient. † |

```c
void mpd_zerocoeff ( mpd_t * result )
```

set coefficient to zero or all nines

Set coefficient to zero

**Native result:** `void`.

**Call shape [`mpd_zerocoeff`](../number.lm2#L11063):**

```lm2
number\decimal\mpdecimal\zerocoeff(input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpdecimal.c:776](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=en#line-776)

Source: [mpdecimal.c:774](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L774) · [mpdecimal.h.in:397](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L397) · [mpdecimal.h.in:398](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L398) · [mpdecimal.h.in:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L300)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)
