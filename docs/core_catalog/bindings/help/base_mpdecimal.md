# base:mpdecimal — method reference

Pinned source version: `4.0.1`. License: BSD-2-Clause.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

<a id="method-capi_54c0703bc5f4dc8d"></a>
## `mpd_abs`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `ctx` | `mpd_context_t *` | Parameter of the source C declaration. |

```c
void mpd_abs ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\abs(result := input_result; a := input_a; ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:597](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L597)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d83777c31763d2b4"></a>
## `mpd_abs_uint`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `ctx` | `mpd_context_t *` | Parameter of the source C declaration. |

```c
mpd_uint_t mpd_abs_uint ( const mpd_t * a , mpd_context_t * ctx )
```

**Native result:** `mpd_uint_t`.

**Call shape:**

```lm2
number\decimal\mpdecimal\abs_uint(a := input_a; ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:574](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L574)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d87a24f4dd762bd7"></a>
## `mpd_add`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `b` | `const mpd_t *` | Parameter of the source C declaration. |
| `ctx` | `mpd_context_t *` | Parameter of the source C declaration. |

```c
void mpd_add ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\add(result := input_result; a := input_a; b := input_b; ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:601](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L601)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_68ad8e1a4e9c673c"></a>
## `mpd_add_i32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `b` | `int32_t` | Parameter of the source C declaration. |
| `ctx` | `mpd_context_t *` | Parameter of the source C declaration. |

```c
void mpd_add_i32 ( mpd_t * result , const mpd_t * a , int32_t b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\add_i32(result := input_result; a := input_a; b := input_b; ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:603](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L603)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ff35a1f3c059c417"></a>
## `mpd_add_i64`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `b` | `int64_t` | Parameter of the source C declaration. |
| `ctx` | `mpd_context_t *` | Parameter of the source C declaration. |

```c
void mpd_add_i64 ( mpd_t * result , const mpd_t * a , int64_t b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\add_i64(result := input_result; a := input_a; b := input_b; ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:651](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L651)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5ab9787ad4aaa6f6"></a>
## `mpd_add_ssize`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `b` | `mpd_ssize_t` | Parameter of the source C declaration. |
| `ctx` | `mpd_context_t *` | Parameter of the source C declaration. |

```c
void mpd_add_ssize ( mpd_t * result , const mpd_t * a , mpd_ssize_t b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\add_ssize(result := input_result; a := input_a; b := input_b; ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:602](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L602)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_934ac655faad512b"></a>
## `mpd_add_u32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `b` | `uint32_t` | Parameter of the source C declaration. |
| `ctx` | `mpd_context_t *` | Parameter of the source C declaration. |

```c
void mpd_add_u32 ( mpd_t * result , const mpd_t * a , uint32_t b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\add_u32(result := input_result; a := input_a; b := input_b; ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:605](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L605)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d6030886b3dd0a2d"></a>
## `mpd_add_u64`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `b` | `uint64_t` | Parameter of the source C declaration. |
| `ctx` | `mpd_context_t *` | Parameter of the source C declaration. |

```c
void mpd_add_u64 ( mpd_t * result , const mpd_t * a , uint64_t b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\add_u64(result := input_result; a := input_a; b := input_b; ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:652](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L652)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_47dc88f2ac17b13d"></a>
## `mpd_add_uint`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `b` | `mpd_uint_t` | Parameter of the source C declaration. |
| `ctx` | `mpd_context_t *` | Parameter of the source C declaration. |

```c
void mpd_add_uint ( mpd_t * result , const mpd_t * a , mpd_uint_t b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\add_uint(result := input_result; a := input_a; b := input_b; ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:604](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L604)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_05f50e34b898f9de"></a>
## `mpd_addstatus_raise`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `mpd_context_t *` | Parameter of the source C declaration. |
| `flags` | `uint32_t` | Parameter of the source C declaration. |

```c
void mpd_addstatus_raise ( mpd_context_t * ctx , uint32_t flags )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\addstatus_raise(ctx := input_ctx; flags := input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:293](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L293)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5115331037ec5e03"></a>
## `mpd_adjexp`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dec` | `const mpd_t *` | Parameter of the source C declaration. |

```c
mpd_ssize_t mpd_adjexp ( const mpd_t * dec )
```

Adjusted exponent

**Native result:** `mpd_ssize_t`.

**Call shape:**

```lm2
number\decimal\mpdecimal\adjexp(dec := input_dec)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L199) · [mpdecimal.h.in:678](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L678)


<a id="method-capi_5b44749eaae8e04f"></a>
## `mpd_alloc`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `nmemb` | `mpd_size_t` | Parameter of the source C declaration. |
| `size` | `mpd_size_t` | Parameter of the source C declaration. |

```c
void * mpd_alloc ( mpd_size_t nmemb , mpd_size_t size )
```

malloc with overflow checking

**Native result:** `void *`.

**Call shape:**

```lm2
number\decimal\mpdecimal\alloc(nmemb := input_nmemb; size := input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpalloc.c:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpalloc.c#L79) · [mpdecimal.h.in:780](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L780)


<a id="method-capi_76fc50d7bdb2d43c"></a>
## `mpd_and`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `b` | `const mpd_t *` | Parameter of the source C declaration. |
| `ctx` | `mpd_context_t *` | Parameter of the source C declaration. |

```c
void mpd_and ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\and(result := input_result; a := input_a; b := input_b; ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:581](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L581)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2be2cd5f09d47060"></a>
## `mpd_arith_sign`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dec` | `const mpd_t *` | Parameter of the source C declaration. |

```c
int mpd_arith_sign ( const mpd_t * dec )
```

1 if dec is positive, -1 if dec is negative

**Native result:** `int`.

**Call shape:**

```lm2
number\decimal\mpdecimal\arith_sign(dec := input_dec)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:389](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L389) · [mpdecimal.h.in:717](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L717) · [mpdecimal.h.in:718](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L718)


<a id="method-capi_a40066e5124980e8"></a>
## `mpd_as_uint128_triple`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const mpd_t *` | Parameter of the source C declaration. |

```c
mpd_uint128_triple_t mpd_as_uint128_triple ( const mpd_t * a )
```

**Native result:** `mpd_uint128_triple_t`.

**Call shape:**

```lm2
number\decimal\mpdecimal\as_uint128_triple(a := input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:346](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L346)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1fa56f95eb64471d"></a>
## `mpd_basiccontext`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `mpd_context_t *` | Parameter of the source C declaration. |

```c
void mpd_basiccontext ( mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\basiccontext(ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:273](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L273)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c6b7d5595383d43f"></a>
## `mpd_calloc`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `nmemb` | `mpd_size_t` | Parameter of the source C declaration. |
| `size` | `mpd_size_t` | Parameter of the source C declaration. |

```c
void * mpd_calloc ( mpd_size_t nmemb , mpd_size_t size )
```

calloc with overflow checking

**Native result:** `void *`.

**Call shape:**

```lm2
number\decimal\mpdecimal\calloc(nmemb := input_nmemb; size := input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpalloc.c:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpalloc.c#L93) · [mpdecimal.h.in:781](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L781)


<a id="method-capi_bedc06eac1fdc8ca"></a>
## `mpd_callocfunc_em`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `nmemb` | `size_t` | Parameter of the source C declaration. |
| `size` | `size_t` | Parameter of the source C declaration. |

```c
void * mpd_callocfunc_em ( size_t nmemb , size_t size )
```

emulate calloc if it is not available

**Native result:** `void *`.

**Call shape:**

```lm2
number\decimal\mpdecimal\callocfunc_em(nmemb := input_nmemb; size := input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpalloc.c:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpalloc.c#L54) · [mpdecimal.h.in:778](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L778)


<a id="method-capi_0f5a5ffbe62022d2"></a>
## `mpd_canonical`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `ctx` | `mpd_context_t *` | Parameter of the source C declaration. |

```c
void mpd_canonical ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\canonical(result := input_result; a := input_a; ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:583](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L583)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1f59d9a8652c9d20"></a>
## `mpd_ceil`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `ctx` | `mpd_context_t *` | Parameter of the source C declaration. |

```c
void mpd_ceil ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\ceil(result := input_result; a := input_a; ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:647](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L647)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_fc7cb7e461644a1c"></a>
## `mpd_check_nan`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `ctx` | `mpd_context_t *` | Parameter of the source C declaration. |

```c
int mpd_check_nan ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Native result:** `int`.

**Call shape:**

```lm2
number\decimal\mpdecimal\check_nan(result := input_result; a := input_a; ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:556](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L556)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_238596d59f321874"></a>
## `mpd_check_nans`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `b` | `const mpd_t *` | Parameter of the source C declaration. |
| `ctx` | `mpd_context_t *` | Parameter of the source C declaration. |

```c
int mpd_check_nans ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Native result:** `int`.

**Call shape:**

```lm2
number\decimal\mpdecimal\check_nans(result := input_result; a := input_a; b := input_b; ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:557](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L557)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_210e99190114787b"></a>
## `mpd_class`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `ctx` | `const mpd_context_t *` | Parameter of the source C declaration. |

```c
const char * mpd_class ( const mpd_t * a , const mpd_context_t * ctx )
```

Class of an operand. Returns a pointer to the constant name.

**Native result:** `const char *`.

**Call shape:**

```lm2
number\decimal\mpdecimal\class(a := input_a; ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:2768](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L2768) · [mpdecimal.h.in:436](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L436)


<a id="method-capi_3ab4989bee4c367e"></a>
## `mpd_clear_flags`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |

```c
void mpd_clear_flags ( mpd_t * result )
```

Clear flags, preserving memory attributes.

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\clear_flags(result := input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:723](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L723) · [mpdecimal.h.in:749](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L749)


<a id="method-capi_f8f815a30849e2a4"></a>
## `mpd_cmp`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `b` | `const mpd_t *` | Parameter of the source C declaration. |
| `ctx` | `mpd_context_t *` | Parameter of the source C declaration. |

```c
int mpd_cmp ( const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Native result:** `int`.

**Call shape:**

```lm2
number\decimal\mpdecimal\cmp(a := input_a; b := input_b; ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:598](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L598)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8889ab3be814e46d"></a>
## `mpd_cmp_total`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `b` | `const mpd_t *` | Parameter of the source C declaration. |

```c
int mpd_cmp_total ( const mpd_t * a , const mpd_t * b )
```

Compare the operands using a total order.

**Native result:** `int`.

**Call shape:**

```lm2
number\decimal\mpdecimal\cmp_total(a := input_a; b := input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:2379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L2379) · [mpdecimal.h.in:463](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L463)


<a id="method-capi_cf962dd08bc51b90"></a>
## `mpd_cmp_total_mag`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `b` | `const mpd_t *` | Parameter of the source C declaration. |

```c
int mpd_cmp_total_mag ( const mpd_t * a , const mpd_t * b )
```

Compare the magnitude of the operands using a total order.

**Native result:** `int`.

**Call shape:**

```lm2
number\decimal\mpdecimal\cmp_total_mag(a := input_a; b := input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:2442](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L2442) · [mpdecimal.h.in:464](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L464)


<a id="method-capi_513390e4d0eabf7c"></a>
## `mpd_compare`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `b` | `const mpd_t *` | Parameter of the source C declaration. |
| `ctx` | `mpd_context_t *` | Parameter of the source C declaration. |

```c
int mpd_compare ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Native result:** `int`.

**Call shape:**

```lm2
number\decimal\mpdecimal\compare(result := input_result; a := input_a; b := input_b; ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:599](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L599)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_940d8725ef7370e8"></a>
## `mpd_compare_signal`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `b` | `const mpd_t *` | Parameter of the source C declaration. |
| `ctx` | `mpd_context_t *` | Parameter of the source C declaration. |

```c
int mpd_compare_signal ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Native result:** `int`.

**Call shape:**

```lm2
number\decimal\mpdecimal\compare_signal(result := input_result; a := input_a; b := input_b; ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:600](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L600)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_14e96d582e165003"></a>
## `mpd_compare_total`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `b` | `const mpd_t *` | Parameter of the source C declaration. |

```c
int mpd_compare_total ( mpd_t * result , const mpd_t * a , const mpd_t * b )
```

Compare a and b according to a total order, convert the usual integer result to a decimal and store it in 'result'. For convenience, the integer result of the comparison is returned.

**Native result:** `int`.

**Call shape:**

```lm2
number\decimal\mpdecimal\compare_total(result := input_result; a := input_a; b := input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:2427](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L2427) · [mpdecimal.h.in:465](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L465)


<a id="method-capi_e6a9e9adeb873489"></a>
## `mpd_compare_total_mag`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `b` | `const mpd_t *` | Parameter of the source C declaration. |

```c
int mpd_compare_total_mag ( mpd_t * result , const mpd_t * a , const mpd_t * b )
```

Compare the magnitude of a and b according to a total order, convert the the usual integer result to a decimal and store it in 'result'. For convenience, the integer result of the comparison is returned.

**Native result:** `int`.

**Call shape:**

```lm2
number\decimal\mpdecimal\compare_total_mag(result := input_result; a := input_a; b := input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:2457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L2457) · [mpdecimal.h.in:466](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L466)


<a id="method-capi_b98bc7f7cfa2925c"></a>
## `mpd_copy`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `ctx` | `mpd_context_t *` | Parameter of the source C declaration. |

```c
void mpd_copy ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\copy(result := input_result; a := input_a; ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:582](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L582)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c9321b91f625da4d"></a>
## `mpd_copy_abs`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `ctx` | `mpd_context_t *` | Parameter of the source C declaration. |

```c
void mpd_copy_abs ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\copy_abs(result := input_result; a := input_a; ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:584](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L584)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3e9e565af4d31c34"></a>
## `mpd_copy_flags`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |

```c
void mpd_copy_flags ( mpd_t * result , const mpd_t * a )
```

Copy flags, preserving memory attributes of result.

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\copy_flags(result := input_result; a := input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:738](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L738) · [mpdecimal.h.in:751](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L751)


<a id="method-capi_547d9548bddad85a"></a>
## `mpd_copy_negate`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `ctx` | `mpd_context_t *` | Parameter of the source C declaration. |

```c
void mpd_copy_negate ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\copy_negate(result := input_result; a := input_a; ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:585](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L585)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_143cf3cda58797c6"></a>
## `mpd_copy_sign`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `b` | `const mpd_t *` | Parameter of the source C declaration. |
| `ctx` | `mpd_context_t *` | Parameter of the source C declaration. |

```c
void mpd_copy_sign ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\copy_sign(result := input_result; a := input_a; b := input_b; ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:586](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L586)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_65243e90af971d6b"></a>
## `mpd_defaultcontext`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `mpd_context_t *` | Parameter of the source C declaration. |

```c
void mpd_defaultcontext ( mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\defaultcontext(ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:272](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L272)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_61aef8140fda7f80"></a>
## `mpd_del`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dec` | `mpd_t *` | Parameter of the source C declaration. |

```c
void mpd_del ( mpd_t * dec )
```

Free a decimal

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\del(dec := input_dec)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L461) · [mpdecimal.h.in:788](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L788)


<a id="method-capi_89dbb5502f148d02"></a>
## `mpd_dflt_traphandler`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `mpd_context_t *` | Parameter of the source C declaration. |

```c
void mpd_dflt_traphandler ( mpd_context_t * )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\dflt_traphandler(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:266](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L266)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d2ebf9001f6855f8"></a>
## `mpd_digits_to_size`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `digits` | `mpd_ssize_t` | Parameter of the source C declaration. |

```c
mpd_ssize_t mpd_digits_to_size ( mpd_ssize_t digits )
```

coefficient size needed to store 'digits'

Coefficient size needed to store 'digits'

**Native result:** `mpd_ssize_t`.

**Call shape:**

```lm2
number\decimal\mpdecimal\digits_to_size(digits := input_digits)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:245](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L245) · [mpdecimal.h.in:687](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L687) · [mpdecimal.h.in:688](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L688)


<a id="method-capi_60e1bbab199aaa2e"></a>
## `mpd_div`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `q` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `b` | `const mpd_t *` | Parameter of the source C declaration. |
| `ctx` | `mpd_context_t *` | Parameter of the source C declaration. |

```c
void mpd_div ( mpd_t * q , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\div(q := input_q; a := input_a; b := input_b; ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:611](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L611)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4087326395df3b88"></a>
## `mpd_div_i32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `b` | `int32_t` | Parameter of the source C declaration. |
| `ctx` | `mpd_context_t *` | Parameter of the source C declaration. |

```c
void mpd_div_i32 ( mpd_t * result , const mpd_t * a , int32_t b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\div_i32(result := input_result; a := input_a; b := input_b; ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:613](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L613)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_450753ba58feee93"></a>
## `mpd_div_i64`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `b` | `int64_t` | Parameter of the source C declaration. |
| `ctx` | `mpd_context_t *` | Parameter of the source C declaration. |

```c
void mpd_div_i64 ( mpd_t * result , const mpd_t * a , int64_t b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\div_i64(result := input_result; a := input_a; b := input_b; ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:655](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L655)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_34bd045475ff1594"></a>
## `mpd_div_ssize`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `b` | `mpd_ssize_t` | Parameter of the source C declaration. |
| `ctx` | `mpd_context_t *` | Parameter of the source C declaration. |

```c
void mpd_div_ssize ( mpd_t * result , const mpd_t * a , mpd_ssize_t b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\div_ssize(result := input_result; a := input_a; b := input_b; ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:612](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L612)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b7f6baae61fd6c0d"></a>
## `mpd_div_u32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `b` | `uint32_t` | Parameter of the source C declaration. |
| `ctx` | `mpd_context_t *` | Parameter of the source C declaration. |

```c
void mpd_div_u32 ( mpd_t * result , const mpd_t * a , uint32_t b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\div_u32(result := input_result; a := input_a; b := input_b; ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:615](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L615)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b42ee3d1a7292eef"></a>
## `mpd_div_u64`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `b` | `uint64_t` | Parameter of the source C declaration. |
| `ctx` | `mpd_context_t *` | Parameter of the source C declaration. |

```c
void mpd_div_u64 ( mpd_t * result , const mpd_t * a , uint64_t b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\div_u64(result := input_result; a := input_a; b := input_b; ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:656](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L656)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1ef91d7a09b0ec73"></a>
## `mpd_div_uint`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `b` | `mpd_uint_t` | Parameter of the source C declaration. |
| `ctx` | `mpd_context_t *` | Parameter of the source C declaration. |

```c
void mpd_div_uint ( mpd_t * result , const mpd_t * a , mpd_uint_t b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\div_uint(result := input_result; a := input_a; b := input_b; ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L614)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_bb54c979b38dde56"></a>
## `mpd_divint`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `q` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `b` | `const mpd_t *` | Parameter of the source C declaration. |
| `ctx` | `mpd_context_t *` | Parameter of the source C declaration. |

```c
void mpd_divint ( mpd_t * q , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\divint(q := input_q; a := input_a; b := input_b; ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:617](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L617)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d7be5b6faaabec8e"></a>
## `mpd_divmod`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `q` | `mpd_t *` | Parameter of the source C declaration. |
| `r` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `b` | `const mpd_t *` | Parameter of the source C declaration. |
| `ctx` | `mpd_context_t *` | Parameter of the source C declaration. |

```c
void mpd_divmod ( mpd_t * q , mpd_t * r , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\divmod(q := input_q; r := input_r; a := input_a; b := input_b; ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:616](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L616)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4d622cdac52ff6a9"></a>
## `mpd_etiny`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `const mpd_context_t *` | Parameter of the source C declaration. |

```c
mpd_ssize_t mpd_etiny ( const mpd_context_t * ctx )
```

Etiny

**Native result:** `mpd_ssize_t`.

**Call shape:**

```lm2
number\decimal\mpdecimal\etiny(ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:206](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L206) · [mpdecimal.h.in:679](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L679)


<a id="method-capi_9af891476ec58b63"></a>
## `mpd_etop`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `const mpd_context_t *` | Parameter of the source C declaration. |

```c
mpd_ssize_t mpd_etop ( const mpd_context_t * ctx )
```

Etop: used for folding down in IEEE clamping

**Native result:** `mpd_ssize_t`.

**Call shape:**

```lm2
number\decimal\mpdecimal\etop(ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L213) · [mpdecimal.h.in:680](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L680)


<a id="method-capi_911d210cfafc27e6"></a>
## `mpd_exp`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `ctx` | `mpd_context_t *` | Parameter of the source C declaration. |

```c
void mpd_exp ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\exp(result := input_result; a := input_a; ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:618](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L618)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_fae44d789ee3a2fa"></a>
## `mpd_exp_digits`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `exp` | `mpd_ssize_t` | Parameter of the source C declaration. |

```c
int mpd_exp_digits ( mpd_ssize_t exp )
```

number of digits in the exponent, undefined for MPD_SSIZE_MIN

Number of digits in the exponent. Not defined for MPD_SSIZE_MIN.

**Native result:** `int`.

**Call shape:**

```lm2
number\decimal\mpdecimal\exp_digits(exp := input_exp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:255](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L255) · [mpdecimal.h.in:689](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L689) · [mpdecimal.h.in:690](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L690)


<a id="method-capi_13ce664c69c3655c"></a>
## `mpd_export_u16`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `rdata` | `uint16_t * *` | Parameter of the source C declaration. |
| `rlen` | `size_t` | Parameter of the source C declaration. |
| `base` | `uint32_t` | Parameter of the source C declaration. |
| `src` | `const mpd_t *` | Parameter of the source C declaration. |
| `ctx` | `mpd_context_t *` | Parameter of the source C declaration. |

```c
size_t mpd_export_u16 ( uint16_t * * rdata , size_t rlen , uint32_t base , const mpd_t * src , mpd_context_t * ctx )
```

**Native result:** `size_t`.

**Call shape:**

```lm2
number\decimal\mpdecimal\export_u16(rdata := input_rdata; rlen := input_rlen; base := input_base; src := input_src; ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:553](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L553)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6a144a1d01f65d62"></a>
## `mpd_export_u32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `rdata` | `uint32_t * *` | Parameter of the source C declaration. |
| `rlen` | `size_t` | Parameter of the source C declaration. |
| `base` | `uint32_t` | Parameter of the source C declaration. |
| `src` | `const mpd_t *` | Parameter of the source C declaration. |
| `ctx` | `mpd_context_t *` | Parameter of the source C declaration. |

```c
size_t mpd_export_u32 ( uint32_t * * rdata , size_t rlen , uint32_t base , const mpd_t * src , mpd_context_t * ctx )
```

**Native result:** `size_t`.

**Call shape:**

```lm2
number\decimal\mpdecimal\export_u32(rdata := input_rdata; rlen := input_rlen; base := input_base; src := input_src; ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:554](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L554)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_661fc13c131a8684"></a>
## `mpd_finalize`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `ctx` | `mpd_context_t *` | Parameter of the source C declaration. |

```c
void mpd_finalize ( mpd_t * result , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\finalize(result := input_result; ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:555](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L555)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ed38237e0b8e590b"></a>
## `mpd_floor`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `ctx` | `mpd_context_t *` | Parameter of the source C declaration. |

```c
void mpd_floor ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\floor(result := input_result; a := input_a; ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:646](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L646)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_01bc734b808fcb23"></a>
## `mpd_fma`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `b` | `const mpd_t *` | Parameter of the source C declaration. |
| `c` | `const mpd_t *` | Parameter of the source C declaration. |
| `ctx` | `mpd_context_t *` | Parameter of the source C declaration. |

```c
void mpd_fma ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_t * c , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\fma(result := input_result; a := input_a; b := input_b; c := input_c; ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:619](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L619)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7b783662234827b7"></a>
## `mpd_format`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dec` | `const mpd_t *` | Parameter of the source C declaration. |
| `fmt` | `const char *` | Parameter of the source C declaration. |
| `ctx` | `mpd_context_t *` | Parameter of the source C declaration. |

```c
char * mpd_format ( const mpd_t * dec , const char * fmt , mpd_context_t * ctx )
```

Signaling wrappers for the quiet functions in mpdecimal.c.

**Native result:** `char *`.

**Call shape:**

```lm2
number\decimal\mpdecimal\format(dec := input_dec; fmt := input_fmt; ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpsignal.c:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L34) · [mpdecimal.h.in:550](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L550)


<a id="method-capi_d38f4f547251826e"></a>
## `mpd_fprint`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `file` | `FILE *` | Parameter of the source C declaration. |
| `dec` | `const mpd_t *` | Parameter of the source C declaration. |

```c
void mpd_fprint ( FILE * file , const mpd_t * dec )
```

output to a file

The following two functions are mainly intended for debugging.

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\fprint(file := input_file; dec := input_dec)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [io.c:1581](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/io.c#L1581) · [mpdecimal.h.in:385](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L385) · [mpdecimal.h.in:386](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L386)


<a id="method-capi_1bbb20a34c40ade4"></a>
## `mpd_from_uint128_triple`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `triple` | `const mpd_uint128_triple_t *` | Parameter of the source C declaration. |
| `status` | `uint32_t *` | Parameter of the source C declaration. |

```c
int mpd_from_uint128_triple ( mpd_t * result , const mpd_uint128_triple_t * triple , uint32_t * status )
```

**Native result:** `int`.

**Call shape:**

```lm2
number\decimal\mpdecimal\from_uint128_triple(result := input_result; triple := input_triple; status := input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:345](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L345)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_435e1aecebe478d0"></a>
## `mpd_get_i32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `ctx` | `mpd_context_t *` | Parameter of the source C declaration. |

```c
int32_t mpd_get_i32 ( const mpd_t * a , mpd_context_t * ctx )
```

**Native result:** `int32_t`.

**Call shape:**

```lm2
number\decimal\mpdecimal\get_i32(a := input_a; ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:575](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L575)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0afad6e2901594f6"></a>
## `mpd_get_i64`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `ctx` | `mpd_context_t *` | Parameter of the source C declaration. |

```c
int64_t mpd_get_i64 ( const mpd_t * a , mpd_context_t * ctx )
```

**Native result:** `int64_t`.

**Call shape:**

```lm2
number\decimal\mpdecimal\get_i64(a := input_a; ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:578](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L578)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5242fb07e1bc2329"></a>
## `mpd_get_ssize`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `ctx` | `mpd_context_t *` | Parameter of the source C declaration. |

```c
mpd_ssize_t mpd_get_ssize ( const mpd_t * a , mpd_context_t * ctx )
```

convert mpd to signed integer

**Native result:** `mpd_ssize_t`.

**Call shape:**

```lm2
number\decimal\mpdecimal\get_ssize(a := input_a; ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpsignal.c:241](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L241) · [mpdecimal.h.in:572](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L572)


<a id="method-capi_5b6b75c11601fb0b"></a>
## `mpd_get_u32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `ctx` | `mpd_context_t *` | Parameter of the source C declaration. |

```c
uint32_t mpd_get_u32 ( const mpd_t * a , mpd_context_t * ctx )
```

**Native result:** `uint32_t`.

**Call shape:**

```lm2
number\decimal\mpdecimal\get_u32(a := input_a; ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:576](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L576)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_712d27a88a56aeaa"></a>
## `mpd_get_u64`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `ctx` | `mpd_context_t *` | Parameter of the source C declaration. |

```c
uint64_t mpd_get_u64 ( const mpd_t * a , mpd_context_t * ctx )
```

**Native result:** `uint64_t`.

**Call shape:**

```lm2
number\decimal\mpdecimal\get_u64(a := input_a; ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:579](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L579)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_70c1fc322c4abf05"></a>
## `mpd_get_uint`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `ctx` | `mpd_context_t *` | Parameter of the source C declaration. |

```c
mpd_uint_t mpd_get_uint ( const mpd_t * a , mpd_context_t * ctx )
```

**Native result:** `mpd_uint_t`.

**Call shape:**

```lm2
number\decimal\mpdecimal\get_uint(a := input_a; ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:573](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L573)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_13172771ffe6e2ab"></a>
## `mpd_getclamp`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `const mpd_context_t *` | Parameter of the source C declaration. |

```c
int mpd_getclamp ( const mpd_context_t * ctx )
```

**Native result:** `int`.

**Call shape:**

```lm2
number\decimal\mpdecimal\getclamp(ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:282](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L282)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_145070c7718f46fe"></a>
## `mpd_getcr`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `const mpd_context_t *` | Parameter of the source C declaration. |

```c
int mpd_getcr ( const mpd_context_t * ctx )
```

**Native result:** `int`.

**Call shape:**

```lm2
number\decimal\mpdecimal\getcr(ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L283)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6fedd5139b965241"></a>
## `mpd_getemax`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `const mpd_context_t *` | Parameter of the source C declaration. |

```c
mpd_ssize_t mpd_getemax ( const mpd_context_t * ctx )
```

**Native result:** `mpd_ssize_t`.

**Call shape:**

```lm2
number\decimal\mpdecimal\getemax(ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L277)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4a1f18758f1a2cb7"></a>
## `mpd_getemin`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `const mpd_context_t *` | Parameter of the source C declaration. |

```c
mpd_ssize_t mpd_getemin ( const mpd_context_t * ctx )
```

**Native result:** `mpd_ssize_t`.

**Call shape:**

```lm2
number\decimal\mpdecimal\getemin(ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:278](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L278)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_08b7c7e3c17d284b"></a>
## `mpd_getprec`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `const mpd_context_t *` | Parameter of the source C declaration. |

```c
mpd_ssize_t mpd_getprec ( const mpd_context_t * ctx )
```

**Native result:** `mpd_ssize_t`.

**Call shape:**

```lm2
number\decimal\mpdecimal\getprec(ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L276)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7c729c39c08813ba"></a>
## `mpd_getround`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `const mpd_context_t *` | Parameter of the source C declaration. |

```c
int mpd_getround ( const mpd_context_t * ctx )
```

**Native result:** `int`.

**Call shape:**

```lm2
number\decimal\mpdecimal\getround(ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L279)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ff82cbb5d5755068"></a>
## `mpd_getstatus`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `const mpd_context_t *` | Parameter of the source C declaration. |

```c
uint32_t mpd_getstatus ( const mpd_context_t * ctx )
```

**Native result:** `uint32_t`.

**Call shape:**

```lm2
number\decimal\mpdecimal\getstatus(ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:281](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L281)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_529227235a96e38d"></a>
## `mpd_gettraps`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `const mpd_context_t *` | Parameter of the source C declaration. |

```c
uint32_t mpd_gettraps ( const mpd_context_t * ctx )
```

**Native result:** `uint32_t`.

**Call shape:**

```lm2
number\decimal\mpdecimal\gettraps(ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:280](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L280)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c4ca99e5dfe1c8ed"></a>
## `mpd_ieee_context`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `mpd_context_t *` | Parameter of the source C declaration. |
| `bits` | `int` | Parameter of the source C declaration. |

```c
int mpd_ieee_context ( mpd_context_t * ctx , int bits )
```

**Native result:** `int`.

**Call shape:**

```lm2
number\decimal\mpdecimal\ieee_context(ctx := input_ctx; bits := input_bits)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:274](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L274)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_08e799d296751bd7"></a>
## `mpd_import_u16`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `srcdata` | `const uint16_t *` | Parameter of the source C declaration. |
| `srclen` | `size_t` | Parameter of the source C declaration. |
| `srcsign` | `uint8_t` | Parameter of the source C declaration. |
| `base` | `uint32_t` | Parameter of the source C declaration. |
| `ctx` | `mpd_context_t *` | Parameter of the source C declaration. |

```c
void mpd_import_u16 ( mpd_t * result , const uint16_t * srcdata , size_t srclen , uint8_t srcsign , uint32_t base , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\import_u16(result := input_result; srcdata := input_srcdata; srclen := input_srclen; srcsign := input_srcsign; base := input_base; ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:551](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L551)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_eccd2c01e9a87a8f"></a>
## `mpd_import_u32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `srcdata` | `const uint32_t *` | Parameter of the source C declaration. |
| `srclen` | `size_t` | Parameter of the source C declaration. |
| `srcsign` | `uint8_t` | Parameter of the source C declaration. |
| `base` | `uint32_t` | Parameter of the source C declaration. |
| `ctx` | `mpd_context_t *` | Parameter of the source C declaration. |

```c
void mpd_import_u32 ( mpd_t * result , const uint32_t * srcdata , size_t srclen , uint8_t srcsign , uint32_t base , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\import_u32(result := input_result; srcdata := input_srcdata; srclen := input_srclen; srcsign := input_srcsign; base := input_base; ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:552](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L552)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a6f52e7342ecca20"></a>
## `mpd_init`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `mpd_context_t *` | Parameter of the source C declaration. |
| `prec` | `mpd_ssize_t` | Parameter of the source C declaration. |

```c
void mpd_init ( mpd_context_t * ctx , mpd_ssize_t prec )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\init(ctx := input_ctx; prec := input_prec)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:269](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L269)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ac06d3393d94ae30"></a>
## `mpd_invert`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `ctx` | `mpd_context_t *` | Parameter of the source C declaration. |

```c
void mpd_invert ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\invert(result := input_result; a := input_a; ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:587](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L587)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e22525231df81cfb"></a>
## `mpd_invroot`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `ctx` | `mpd_context_t *` | Parameter of the source C declaration. |

```c
void mpd_invroot ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\invroot(result := input_result; a := input_a; ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:649](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L649)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a2f12331cb3937ba"></a>
## `mpd_iscanonical`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dec` | `const mpd_t *` | Parameter of the source C declaration. |

```c
int mpd_iscanonical ( const mpd_t * dec )
```

Canonical

**Native result:** `int`.

**Call shape:**

```lm2
number\decimal\mpdecimal\iscanonical(dec := input_dec)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:263](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L263) · [mpdecimal.h.in:691](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L691)


<a id="method-capi_71ec1312554d65d6"></a>
## `mpd_isconst_data`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dec` | `const mpd_t *` | Parameter of the source C declaration. |

```c
int mpd_isconst_data ( const mpd_t * dec )
```

Data of decimal is const

**Native result:** `int`.

**Call shape:**

```lm2
number\decimal\mpdecimal\isconst_data(dec := input_dec)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:438](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L438) · [mpdecimal.h.in:725](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L725)


<a id="method-capi_5e5c6e384e7409b8"></a>
## `mpd_isdynamic`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dec` | `const mpd_t *` | Parameter of the source C declaration. |

```c
int mpd_isdynamic ( const mpd_t * dec )
```

Dynamic decimal

**Native result:** `int`.

**Call shape:**

```lm2
number\decimal\mpdecimal\isdynamic(dec := input_dec)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:403](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L403) · [mpdecimal.h.in:720](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L720)


<a id="method-capi_d73a84583b8f4765"></a>
## `mpd_isdynamic_data`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dec` | `const mpd_t *` | Parameter of the source C declaration. |

```c
int mpd_isdynamic_data ( const mpd_t * dec )
```

Data of decimal is dynamic

**Native result:** `int`.

**Call shape:**

```lm2
number\decimal\mpdecimal\isdynamic_data(dec := input_dec)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:417](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L417) · [mpdecimal.h.in:722](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L722)


<a id="method-capi_f5dd710f31057ab6"></a>
## `mpd_iseven`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dec` | `const mpd_t *` | Parameter of the source C declaration. |

```c
int mpd_iseven ( const mpd_t * dec )
```

even decimal, only defined for integers

Even: Undefined for non-integers!

**Native result:** `int`.

**Call shape:**

```lm2
number\decimal\mpdecimal\iseven(dec := input_dec)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:1040](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1040) · [mpdecimal.h.in:713](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L713) · [mpdecimal.h.in:714](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L714)


<a id="method-capi_6a6b415d6a11242a"></a>
## `mpd_isfinite`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dec` | `const mpd_t *` | Parameter of the source C declaration. |

```c
int mpd_isfinite ( const mpd_t * dec )
```

Finite

**Native result:** `int`.

**Call shape:**

```lm2
number\decimal\mpdecimal\isfinite(dec := input_dec)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:271](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L271) · [mpdecimal.h.in:692](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L692)


<a id="method-capi_c7b483e2e0620cda"></a>
## `mpd_isinfinite`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dec` | `const mpd_t *` | Parameter of the source C declaration. |

```c
int mpd_isinfinite ( const mpd_t * dec )
```

Infinite

**Native result:** `int`.

**Call shape:**

```lm2
number\decimal\mpdecimal\isinfinite(dec := input_dec)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:278](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L278) · [mpdecimal.h.in:693](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L693)


<a id="method-capi_fd44a07c1065ed64"></a>
## `mpd_isinteger`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dec` | `const mpd_t *` | Parameter of the source C declaration. |

```c
int mpd_isinteger ( const mpd_t * dec )
```

Integer

**Native result:** `int`.

**Call shape:**

```lm2
number\decimal\mpdecimal\isinteger(dec := input_dec)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:961](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L961) · [mpdecimal.h.in:694](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L694)


<a id="method-capi_f9b9bcda6a9ed3b3"></a>
## `mpd_isnan`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dec` | `const mpd_t *` | Parameter of the source C declaration. |

```c
int mpd_isnan ( const mpd_t * dec )
```

NaN

**Native result:** `int`.

**Call shape:**

```lm2
number\decimal\mpdecimal\isnan(dec := input_dec)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L285) · [mpdecimal.h.in:695](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L695)


<a id="method-capi_592e38f9dfe2d49d"></a>
## `mpd_isnegative`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dec` | `const mpd_t *` | Parameter of the source C declaration. |

```c
int mpd_isnegative ( const mpd_t * dec )
```

Negative

**Native result:** `int`.

**Call shape:**

```lm2
number\decimal\mpdecimal\isnegative(dec := input_dec)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L292) · [mpdecimal.h.in:696](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L696)


<a id="method-capi_0475f1eeda7df703"></a>
## `mpd_isnormal`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dec` | `const mpd_t *` | Parameter of the source C declaration. |
| `ctx` | `const mpd_context_t *` | Parameter of the source C declaration. |

```c
int mpd_isnormal ( const mpd_t * dec , const mpd_context_t * ctx )
```

Normal

**Native result:** `int`.

**Call shape:**

```lm2
number\decimal\mpdecimal\isnormal(dec := input_dec; ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:348](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L348) · [mpdecimal.h.in:705](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L705)


<a id="method-capi_e615780f3b646b67"></a>
## `mpd_isodd`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dec` | `const mpd_t *` | Parameter of the source C declaration. |

```c
int mpd_isodd ( const mpd_t * dec )
```

odd decimal, only defined for integers

Odd decimal: Undefined for non-integers!

**Native result:** `int`.

**Call shape:**

```lm2
number\decimal\mpdecimal\isodd(dec := input_dec)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:1025](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1025) · [mpdecimal.h.in:711](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L711) · [mpdecimal.h.in:712](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L712)


<a id="method-capi_68c290204d363445"></a>
## `mpd_isoddcoeff`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dec` | `const mpd_t *` | Parameter of the source C declaration. |

```c
int mpd_isoddcoeff ( const mpd_t * dec )
```

odd coefficient

Odd coefficient

**Native result:** `int`.

**Call shape:**

```lm2
number\decimal\mpdecimal\isoddcoeff(dec := input_dec)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:375](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L375) · [mpdecimal.h.in:709](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L709) · [mpdecimal.h.in:710](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L710)


<a id="method-capi_c03cff54fa9a8e02"></a>
## `mpd_isoddword`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `word` | `mpd_uint_t` | Parameter of the source C declaration. |

```c
int mpd_isoddword ( mpd_uint_t word )
```

odd word

Odd word

**Native result:** `int`.

**Call shape:**

```lm2
number\decimal\mpdecimal\isoddword(word := input_word)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:368](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L368) · [mpdecimal.h.in:707](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L707) · [mpdecimal.h.in:708](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L708)


<a id="method-capi_e041158fb91b2036"></a>
## `mpd_ispositive`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dec` | `const mpd_t *` | Parameter of the source C declaration. |

```c
int mpd_ispositive ( const mpd_t * dec )
```

Positive

**Native result:** `int`.

**Call shape:**

```lm2
number\decimal\mpdecimal\ispositive(dec := input_dec)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:299](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L299) · [mpdecimal.h.in:697](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L697)


<a id="method-capi_8f6cb5d4c8418cfc"></a>
## `mpd_isqnan`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dec` | `const mpd_t *` | Parameter of the source C declaration. |

```c
int mpd_isqnan ( const mpd_t * dec )
```

qNaN

**Native result:** `int`.

**Call shape:**

```lm2
number\decimal\mpdecimal\isqnan(dec := input_dec)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:306](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L306) · [mpdecimal.h.in:698](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L698)


<a id="method-capi_1a75c510f43ce698"></a>
## `mpd_isshared_data`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dec` | `const mpd_t *` | Parameter of the source C declaration. |

```c
int mpd_isshared_data ( const mpd_t * dec )
```

Data of decimal is shared

**Native result:** `int`.

**Call shape:**

```lm2
number\decimal\mpdecimal\isshared_data(dec := input_dec)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:431](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L431) · [mpdecimal.h.in:724](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L724)


<a id="method-capi_358fd1cd648c302d"></a>
## `mpd_issigned`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dec` | `const mpd_t *` | Parameter of the source C declaration. |

```c
int mpd_issigned ( const mpd_t * dec )
```

Signed

**Native result:** `int`.

**Call shape:**

```lm2
number\decimal\mpdecimal\issigned(dec := input_dec)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:313](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L313) · [mpdecimal.h.in:699](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L699)


<a id="method-capi_20e50fd967f98896"></a>
## `mpd_issnan`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dec` | `const mpd_t *` | Parameter of the source C declaration. |

```c
int mpd_issnan ( const mpd_t * dec )
```

sNaN

**Native result:** `int`.

**Call shape:**

```lm2
number\decimal\mpdecimal\issnan(dec := input_dec)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:320](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L320) · [mpdecimal.h.in:700](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L700)


<a id="method-capi_5061a32c3bfa2262"></a>
## `mpd_isspecial`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dec` | `const mpd_t *` | Parameter of the source C declaration. |

```c
int mpd_isspecial ( const mpd_t * dec )
```

Special

**Native result:** `int`.

**Call shape:**

```lm2
number\decimal\mpdecimal\isspecial(dec := input_dec)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:327](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L327) · [mpdecimal.h.in:701](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L701)


<a id="method-capi_bcc6e5530a67a0fb"></a>
## `mpd_isstatic`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dec` | `const mpd_t *` | Parameter of the source C declaration. |

```c
int mpd_isstatic ( const mpd_t * dec )
```

Static decimal

**Native result:** `int`.

**Call shape:**

```lm2
number\decimal\mpdecimal\isstatic(dec := input_dec)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:410](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L410) · [mpdecimal.h.in:721](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L721)


<a id="method-capi_262d570a2a8963ff"></a>
## `mpd_isstatic_data`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dec` | `const mpd_t *` | Parameter of the source C declaration. |

```c
int mpd_isstatic_data ( const mpd_t * dec )
```

Data of decimal is static

**Native result:** `int`.

**Call shape:**

```lm2
number\decimal\mpdecimal\isstatic_data(dec := input_dec)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:424](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L424) · [mpdecimal.h.in:723](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L723)


<a id="method-capi_e046a8b57bffed16"></a>
## `mpd_issubnormal`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dec` | `const mpd_t *` | Parameter of the source C declaration. |
| `ctx` | `const mpd_context_t *` | Parameter of the source C declaration. |

```c
int mpd_issubnormal ( const mpd_t * dec , const mpd_context_t * ctx )
```

Subnormal

**Native result:** `int`.

**Call shape:**

```lm2
number\decimal\mpdecimal\issubnormal(dec := input_dec; ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:358](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L358) · [mpdecimal.h.in:706](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L706)


<a id="method-capi_e851652c9faba5b2"></a>
## `mpd_iszero`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dec` | `const mpd_t *` | Parameter of the source C declaration. |

```c
int mpd_iszero ( const mpd_t * dec )
```

Zero

**Native result:** `int`.

**Call shape:**

```lm2
number\decimal\mpdecimal\iszero(dec := input_dec)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:334](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L334) · [mpdecimal.h.in:702](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L702)


<a id="method-capi_a8f774903c308497"></a>
## `mpd_iszerocoeff`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dec` | `const mpd_t *` | Parameter of the source C declaration. |

```c
int mpd_iszerocoeff ( const mpd_t * dec )
```

undefined for special numbers

Test for zero when specials have been ruled out already

**Native result:** `int`.

**Call shape:**

```lm2
number\decimal\mpdecimal\iszerocoeff(dec := input_dec)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:341](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L341) · [mpdecimal.h.in:703](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L703) · [mpdecimal.h.in:704](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L704)


<a id="method-capi_9852f93ef4ffacc6"></a>
## `mpd_ln`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `ctx` | `mpd_context_t *` | Parameter of the source C declaration. |

```c
void mpd_ln ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\ln(result := input_result; a := input_a; ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:620](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L620)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0592de724d7cafab"></a>
## `mpd_log10`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `ctx` | `mpd_context_t *` | Parameter of the source C declaration. |

```c
void mpd_log10 ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\log10(result := input_result; a := input_a; ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:621](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L621)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6056ebc35b53b4b3"></a>
## `mpd_logb`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `ctx` | `mpd_context_t *` | Parameter of the source C declaration. |

```c
void mpd_logb ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\logb(result := input_result; a := input_a; ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:588](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L588)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_acb9bf6efca24a86"></a>
## `mpd_lsd`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `word` | `mpd_uint_t` | Parameter of the source C declaration. |

```c
mpd_uint_t mpd_lsd ( mpd_uint_t word )
```

least significant digit of a word

Least significant digit of a word

**Native result:** `mpd_uint_t`.

**Call shape:**

```lm2
number\decimal\mpdecimal\lsd(word := input_word)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:238](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L238) · [mpdecimal.h.in:685](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L685) · [mpdecimal.h.in:686](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L686)


<a id="method-capi_e760e0d7a553359f"></a>
## `mpd_lsnprint_flags`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dest` | `char *` | Parameter of the source C declaration. |
| `nmemb` | `int` | Parameter of the source C declaration. |
| `flags` | `uint32_t` | Parameter of the source C declaration. |
| `flag_string` | `const char * [ ]` | Parameter of the source C declaration. |

```c
int mpd_lsnprint_flags ( char * dest , int nmemb , uint32_t flags , const char * flag_string [ ] )
```

print conditions to buffer, in list form

**Native result:** `int`.

**Call shape:**

```lm2
number\decimal\mpdecimal\lsnprint_flags(dest := input_dest; nmemb := input_nmemb; flags := input_flags; flag_string := input_flag_string)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [io.c:1501](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/io.c#L1501) · [mpdecimal.h.in:382](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L382)


<a id="method-capi_36313788b7d65c73"></a>
## `mpd_lsnprint_signals`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dest` | `char *` | Parameter of the source C declaration. |
| `nmemb` | `int` | Parameter of the source C declaration. |
| `flags` | `uint32_t` | Parameter of the source C declaration. |
| `signal_string` | `const char * [ ]` | Parameter of the source C declaration. |

```c
int mpd_lsnprint_signals ( char * dest , int nmemb , uint32_t flags , const char * signal_string [ ] )
```

print signals to buffer, in list form

**Native result:** `int`.

**Call shape:**

```lm2
number\decimal\mpdecimal\lsnprint_signals(dest := input_dest; nmemb := input_nmemb; flags := input_flags; signal_string := input_signal_string)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [io.c:1537](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/io.c#L1537) · [mpdecimal.h.in:383](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L383)


<a id="method-capi_93d79bb5ae1d6dfb"></a>
## `mpd_max`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `b` | `const mpd_t *` | Parameter of the source C declaration. |
| `ctx` | `mpd_context_t *` | Parameter of the source C declaration. |

```c
void mpd_max ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\max(result := input_result; a := input_a; b := input_b; ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:622](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L622)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a91ab4677f5752cc"></a>
## `mpd_max_mag`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `b` | `const mpd_t *` | Parameter of the source C declaration. |
| `ctx` | `mpd_context_t *` | Parameter of the source C declaration. |

```c
void mpd_max_mag ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\max_mag(result := input_result; a := input_a; b := input_b; ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:623](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L623)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1befae0ab82d0953"></a>
## `mpd_maxcoeff`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `ctx` | `mpd_context_t *` | Parameter of the source C declaration. |

```c
void mpd_maxcoeff ( mpd_t * result , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\maxcoeff(result := input_result; ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:559](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L559)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2e1278f284eda99b"></a>
## `mpd_maxcontext`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `mpd_context_t *` | Parameter of the source C declaration. |

```c
void mpd_maxcontext ( mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\maxcontext(ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:271](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L271)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_02d329312e25acd8"></a>
## `mpd_min`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `b` | `const mpd_t *` | Parameter of the source C declaration. |
| `ctx` | `mpd_context_t *` | Parameter of the source C declaration. |

```c
void mpd_min ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\min(result := input_result; a := input_a; b := input_b; ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:624](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L624)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f4a3d6c350632d60"></a>
## `mpd_min_mag`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `b` | `const mpd_t *` | Parameter of the source C declaration. |
| `ctx` | `mpd_context_t *` | Parameter of the source C declaration. |

```c
void mpd_min_mag ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\min_mag(result := input_result; a := input_a; b := input_b; ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:625](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L625)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_992d33353bcc8903"></a>
## `mpd_minalloc`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |

```c
void mpd_minalloc ( mpd_t * result )
```

Reduce memory size for the coefficient to MPD_MINALLOC. In theory, realloc may fail even when reducing the memory size. But in that case the old memory area is always big enough, so checking for MPD_Malloc_error is not imperative.

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\minalloc(result := input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:565](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L565) · [mpdecimal.h.in:793](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L793)


<a id="method-capi_ee73ef4823f9361a"></a>
## `mpd_minus`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `ctx` | `mpd_context_t *` | Parameter of the source C declaration. |

```c
void mpd_minus ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\minus(result := input_result; a := input_a; ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:626](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L626)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_751febe7d1019078"></a>
## `mpd_msd`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `word` | `mpd_uint_t` | Parameter of the source C declaration. |

```c
mpd_uint_t mpd_msd ( mpd_uint_t word )
```

most significant digit of a word

Most significant digit of a word

**Native result:** `mpd_uint_t`.

**Call shape:**

```lm2
number\decimal\mpdecimal\msd(word := input_word)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:228](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L228) · [mpdecimal.h.in:683](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L683) · [mpdecimal.h.in:684](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L684)


<a id="method-capi_e04b279200f89c9e"></a>
## `mpd_msword`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dec` | `const mpd_t *` | Parameter of the source C declaration. |

```c
mpd_uint_t mpd_msword ( const mpd_t * dec )
```

Most significant word

**Native result:** `mpd_uint_t`.

**Call shape:**

```lm2
number\decimal\mpdecimal\msword(dec := input_dec)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:220](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L220) · [mpdecimal.h.in:681](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L681)


<a id="method-capi_658171793694bd94"></a>
## `mpd_mul`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `b` | `const mpd_t *` | Parameter of the source C declaration. |
| `ctx` | `mpd_context_t *` | Parameter of the source C declaration. |

```c
void mpd_mul ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\mul(result := input_result; a := input_a; b := input_b; ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:627](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L627)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7d4fbb46411386b2"></a>
## `mpd_mul_i32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `b` | `int32_t` | Parameter of the source C declaration. |
| `ctx` | `mpd_context_t *` | Parameter of the source C declaration. |

```c
void mpd_mul_i32 ( mpd_t * result , const mpd_t * a , int32_t b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\mul_i32(result := input_result; a := input_a; b := input_b; ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:629](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L629)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6dfc76af2e264aa9"></a>
## `mpd_mul_i64`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `b` | `int64_t` | Parameter of the source C declaration. |
| `ctx` | `mpd_context_t *` | Parameter of the source C declaration. |

```c
void mpd_mul_i64 ( mpd_t * result , const mpd_t * a , int64_t b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\mul_i64(result := input_result; a := input_a; b := input_b; ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:657](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L657)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7163c5353185566f"></a>
## `mpd_mul_ssize`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `b` | `mpd_ssize_t` | Parameter of the source C declaration. |
| `ctx` | `mpd_context_t *` | Parameter of the source C declaration. |

```c
void mpd_mul_ssize ( mpd_t * result , const mpd_t * a , mpd_ssize_t b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\mul_ssize(result := input_result; a := input_a; b := input_b; ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:628](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L628)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1b7c6b1492f30dbf"></a>
## `mpd_mul_u32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `b` | `uint32_t` | Parameter of the source C declaration. |
| `ctx` | `mpd_context_t *` | Parameter of the source C declaration. |

```c
void mpd_mul_u32 ( mpd_t * result , const mpd_t * a , uint32_t b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\mul_u32(result := input_result; a := input_a; b := input_b; ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:631](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L631)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_93dce99ed77f0eba"></a>
## `mpd_mul_u64`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `b` | `uint64_t` | Parameter of the source C declaration. |
| `ctx` | `mpd_context_t *` | Parameter of the source C declaration. |

```c
void mpd_mul_u64 ( mpd_t * result , const mpd_t * a , uint64_t b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\mul_u64(result := input_result; a := input_a; b := input_b; ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:658](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L658)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8fddc64a4c26fa30"></a>
## `mpd_mul_uint`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `b` | `mpd_uint_t` | Parameter of the source C declaration. |
| `ctx` | `mpd_context_t *` | Parameter of the source C declaration. |

```c
void mpd_mul_uint ( mpd_t * result , const mpd_t * a , mpd_uint_t b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\mul_uint(result := input_result; a := input_a; b := input_b; ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:630](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L630)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a5ecc508be7676bd"></a>
## `mpd_new`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `mpd_context_t *` | Parameter of the source C declaration. |

```c
mpd_t * mpd_new ( mpd_context_t * ctx )
```

Allocate new decimal. Caller can check for NULL or MPD_Malloc_error. Raises on error.

**Native result:** `mpd_t *`.

**Call shape:**

```lm2
number\decimal\mpdecimal\new(ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpalloc.c:186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpalloc.c#L186) · [mpdecimal.h.in:786](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L786)


<a id="method-capi_6ac4f06f9d02a7f7"></a>
## `mpd_next_minus`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `ctx` | `mpd_context_t *` | Parameter of the source C declaration. |

```c
void mpd_next_minus ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\next_minus(result := input_result; a := input_a; ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:632](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L632)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0d6b603ec2cf368e"></a>
## `mpd_next_plus`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `ctx` | `mpd_context_t *` | Parameter of the source C declaration. |

```c
void mpd_next_plus ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\next_plus(result := input_result; a := input_a; ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:633](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L633)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d674b8be1dd7f132"></a>
## `mpd_next_toward`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `b` | `const mpd_t *` | Parameter of the source C declaration. |
| `ctx` | `mpd_context_t *` | Parameter of the source C declaration. |

```c
void mpd_next_toward ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\next_toward(result := input_result; a := input_a; b := input_b; ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:634](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L634)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1bc23dd33b6e319e"></a>
## `mpd_or`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `b` | `const mpd_t *` | Parameter of the source C declaration. |
| `ctx` | `mpd_context_t *` | Parameter of the source C declaration. |

```c
void mpd_or ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\or(result := input_result; a := input_a; b := input_b; ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:589](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L589)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a808ad21e2c84351"></a>
## `mpd_parse_fmt_str`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `spec` | `mpd_spec_t *` | Parameter of the source C declaration. |
| `fmt` | `const char *` | Parameter of the source C declaration. |
| `caps` | `int` | Parameter of the source C declaration. |

```c
int mpd_parse_fmt_str ( mpd_spec_t * spec , const char * fmt , int caps )
```

**Native result:** `int`.

**Call shape:**

```lm2
number\decimal\mpdecimal\parse_fmt_str(spec := input_spec; fmt := input_fmt; caps := input_caps)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:373](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L373)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3cf0f91b99ff1b71"></a>
## `mpd_plus`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `ctx` | `mpd_context_t *` | Parameter of the source C declaration. |

```c
void mpd_plus ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\plus(result := input_result; a := input_a; ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:635](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L635)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0ef0772c3b4bcb54"></a>
## `mpd_pow`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `base` | `const mpd_t *` | Parameter of the source C declaration. |
| `exp` | `const mpd_t *` | Parameter of the source C declaration. |
| `ctx` | `mpd_context_t *` | Parameter of the source C declaration. |

```c
void mpd_pow ( mpd_t * result , const mpd_t * base , const mpd_t * exp , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\pow(result := input_result; base := input_base; exp := input_exp; ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:636](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L636)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_cec3100ecd97d96f"></a>
## `mpd_powmod`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `base` | `const mpd_t *` | Parameter of the source C declaration. |
| `exp` | `const mpd_t *` | Parameter of the source C declaration. |
| `mod` | `const mpd_t *` | Parameter of the source C declaration. |
| `ctx` | `mpd_context_t *` | Parameter of the source C declaration. |

```c
void mpd_powmod ( mpd_t * result , const mpd_t * base , const mpd_t * exp , const mpd_t * mod , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\powmod(result := input_result; base := input_base; exp := input_exp; mod := input_mod; ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:637](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L637)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8aadd68b829eada2"></a>
## `mpd_print`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dec` | `const mpd_t *` | Parameter of the source C declaration. |

```c
void mpd_print ( const mpd_t * dec )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\print(dec := input_dec)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:387](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L387)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b99290af41e6056e"></a>
## `mpd_qabs`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `ctx` | `const mpd_context_t *` | Parameter of the source C declaration. |
| `status` | `uint32_t *` | Parameter of the source C declaration. |

```c
void mpd_qabs ( mpd_t * result , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )
```

The absolute value of a. If a is negative, the result is the same as the result of the minus operation. Otherwise, the result is the result of the plus operation.

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\qabs(result := input_result; a := input_a; ctx := input_ctx; status := input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:3285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3285) · [mpdecimal.h.in:474](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L474)


<a id="method-capi_71229a12ce10b866"></a>
## `mpd_qabs_uint`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dec` | `const mpd_t *` | Parameter of the source C declaration. |
| `status` | `uint32_t *` | Parameter of the source C declaration. |

```c
mpd_uint_t mpd_qabs_uint ( const mpd_t * dec , uint32_t * status )
```

Same as above, but gets the absolute value, i.e. the sign is ignored.

**Native result:** `mpd_uint_t`.

**Call shape:**

```lm2
number\decimal\mpdecimal\qabs_uint(dec := input_dec; status := input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:1403](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1403) · [mpdecimal.h.in:422](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L422)


<a id="method-capi_b79dfc9443157755"></a>
## `mpd_qadd`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `b` | `const mpd_t *` | Parameter of the source C declaration. |
| `ctx` | `const mpd_context_t *` | Parameter of the source C declaration. |
| `status` | `uint32_t *` | Parameter of the source C declaration. |

```c
void mpd_qadd ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

Add a and b.

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\qadd(result := input_result; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:3491](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3491) · [mpdecimal.h.in:488](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L488)


<a id="method-capi_606e3e1110cf4caa"></a>
## `mpd_qadd_i32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `b` | `int32_t` | Parameter of the source C declaration. |
| `ctx` | `const mpd_context_t *` | Parameter of the source C declaration. |
| `status` | `uint32_t *` | Parameter of the source C declaration. |

```c
void mpd_qadd_i32 ( mpd_t * result , const mpd_t * a , int32_t b , const mpd_context_t * ctx , uint32_t * status )
```

Add decimal and int32_t.

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\qadd_i32(result := input_result; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:3609](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3609) · [mpdecimal.h.in:490](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L490)


<a id="method-capi_883b11bcdea005c4"></a>
## `mpd_qadd_i64`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `b` | `int64_t` | Parameter of the source C declaration. |
| `ctx` | `const mpd_context_t *` | Parameter of the source C declaration. |
| `status` | `uint32_t *` | Parameter of the source C declaration. |

```c
void mpd_qadd_i64 ( mpd_t * result , const mpd_t * a , int64_t b , const mpd_context_t * ctx , uint32_t * status )
```

Add decimal and int64_t.

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\qadd_i64(result := input_result; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:3626](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3626) · [mpdecimal.h.in:522](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L522)


<a id="method-capi_e0f96347066959b0"></a>
## `mpd_qadd_ssize`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `b` | `mpd_ssize_t` | Parameter of the source C declaration. |
| `ctx` | `const mpd_context_t *` | Parameter of the source C declaration. |
| `status` | `uint32_t *` | Parameter of the source C declaration. |

```c
void mpd_qadd_ssize ( mpd_t * result , const mpd_t * a , mpd_ssize_t b , const mpd_context_t * ctx , uint32_t * status )
```

Add decimal and mpd_ssize_t.

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\qadd_ssize(result := input_result; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:3553](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3553) · [mpdecimal.h.in:489](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L489)


<a id="method-capi_ddd8e28f7c76f34b"></a>
## `mpd_qadd_u32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `b` | `uint32_t` | Parameter of the source C declaration. |
| `ctx` | `const mpd_context_t *` | Parameter of the source C declaration. |
| `status` | `uint32_t *` | Parameter of the source C declaration. |

```c
void mpd_qadd_u32 ( mpd_t * result , const mpd_t * a , uint32_t b , const mpd_context_t * ctx , uint32_t * status )
```

Add decimal and uint32_t.

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\qadd_u32(result := input_result; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:3617](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3617) · [mpdecimal.h.in:492](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L492)


<a id="method-capi_3ca6baf373ac8d93"></a>
## `mpd_qadd_u64`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `b` | `uint64_t` | Parameter of the source C declaration. |
| `ctx` | `const mpd_context_t *` | Parameter of the source C declaration. |
| `status` | `uint32_t *` | Parameter of the source C declaration. |

```c
void mpd_qadd_u64 ( mpd_t * result , const mpd_t * a , uint64_t b , const mpd_context_t * ctx , uint32_t * status )
```

Add decimal and uint64_t.

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\qadd_u64(result := input_result; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:3634](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3634) · [mpdecimal.h.in:523](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L523)


<a id="method-capi_b0dfb4fa5a0cb834"></a>
## `mpd_qadd_uint`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `b` | `mpd_uint_t` | Parameter of the source C declaration. |
| `ctx` | `const mpd_context_t *` | Parameter of the source C declaration. |
| `status` | `uint32_t *` | Parameter of the source C declaration. |

```c
void mpd_qadd_uint ( mpd_t * result , const mpd_t * a , mpd_uint_t b , const mpd_context_t * ctx , uint32_t * status )
```

Add decimal and mpd_uint_t.

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\qadd_uint(result := input_result; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:3567](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3567) · [mpdecimal.h.in:491](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L491)


<a id="method-capi_4f79ca6e450aac40"></a>
## `mpd_qand`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `b` | `const mpd_t *` | Parameter of the source C declaration. |
| `ctx` | `const mpd_context_t *` | Parameter of the source C declaration. |
| `status` | `uint32_t *` | Parameter of the source C declaration. |

```c
void mpd_qand ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

Logical And

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\qand(result := input_result; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:2677](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L2677) · [mpdecimal.h.in:445](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L445)


<a id="method-capi_e5c59dd6791dd0ee"></a>
## `mpd_qceil`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `ctx` | `const mpd_context_t *` | Parameter of the source C declaration. |
| `status` | `uint32_t *` | Parameter of the source C declaration. |

```c
void mpd_qceil ( mpd_t * result , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\qceil(result := input_result; a := input_a; ctx := input_ctx; status := input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:472](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L472)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_670008978d38ee2a"></a>
## `mpd_qcheck_nan`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `nanresult` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `ctx` | `const mpd_context_t *` | Parameter of the source C declaration. |
| `status` | `uint32_t *` | Parameter of the source C declaration. |

```c
int mpd_qcheck_nan ( mpd_t * nanresult , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )
```

quiet functions

Check if the operand is NaN, copy to result and return 1 if this is
the case. Copying can fail since NaNs are allowed to have a payload that
does not fit in MPD_MINALLOC.

**Native result:** `int`.

**Call shape:**

```lm2
number\decimal\mpdecimal\qcheck_nan(nanresult := input_nanresult; a := input_a; ctx := input_ctx; status := input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:1616](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1616) · [mpdecimal.h.in:431](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L431) · [mpdecimal.h.in:432](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L432)


<a id="method-capi_bcc60070c8ec89c0"></a>
## `mpd_qcheck_nans`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `nanresult` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `b` | `const mpd_t *` | Parameter of the source C declaration. |
| `ctx` | `const mpd_context_t *` | Parameter of the source C declaration. |
| `status` | `uint32_t *` | Parameter of the source C declaration. |

```c
int mpd_qcheck_nans ( mpd_t * nanresult , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

Check if either operand is NaN, copy to result and return 1 if this is the case. Copying can fail since NaNs are allowed to have a payload that does not fit in MPD_MINALLOC.

**Native result:** `int`.

**Call shape:**

```lm2
number\decimal\mpdecimal\qcheck_nans(nanresult := input_nanresult; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:1635](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1635) · [mpdecimal.h.in:433](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L433)


<a id="method-capi_020356dd5cf38d5f"></a>
## `mpd_qcmp`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `b` | `const mpd_t *` | Parameter of the source C declaration. |
| `status` | `uint32_t *` | Parameter of the source C declaration. |

```c
int mpd_qcmp ( const mpd_t * a , const mpd_t * b , uint32_t * status )
```

Compare two values and return an integer result.

**Native result:** `int`.

**Call shape:**

```lm2
number\decimal\mpdecimal\qcmp(a := input_a; b := input_b; status := input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:2324](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L2324) · [mpdecimal.h.in:460](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L460)


<a id="method-capi_7f9ce503b5d41254"></a>
## `mpd_qcompare`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `b` | `const mpd_t *` | Parameter of the source C declaration. |
| `ctx` | `const mpd_context_t *` | Parameter of the source C declaration. |
| `status` | `uint32_t *` | Parameter of the source C declaration. |

```c
int mpd_qcompare ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

Compare a and b, convert the usual integer result to a decimal and store it in 'result'. For convenience, the integer result of the comparison is returned. Comparisons involving NaNs return NaN/INT_MAX.

**Native result:** `int`.

**Call shape:**

```lm2
number\decimal\mpdecimal\qcompare(result := input_result; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:2338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L2338) · [mpdecimal.h.in:461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L461)


<a id="method-capi_efb7fa4825a621ec"></a>
## `mpd_qcompare_signal`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `b` | `const mpd_t *` | Parameter of the source C declaration. |
| `ctx` | `const mpd_context_t *` | Parameter of the source C declaration. |
| `status` | `uint32_t *` | Parameter of the source C declaration. |

```c
int mpd_qcompare_signal ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

Same as mpd_compare(), but signal for all NaNs, i.e. also for quiet NaNs.

**Native result:** `int`.

**Call shape:**

```lm2
number\decimal\mpdecimal\qcompare_signal(result := input_result; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:2360](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L2360) · [mpdecimal.h.in:462](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L462)


<a id="method-capi_9b320d3db0ab648d"></a>
## `mpd_qcopy`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `status` | `uint32_t *` | Parameter of the source C declaration. |

```c
int mpd_qcopy ( mpd_t * result , const mpd_t * a , uint32_t * status )
```

Copy a decimal. In case of an error, status is set to MPD_Malloc_error.

**Native result:** `int`.

**Call shape:**

```lm2
number\decimal\mpdecimal\qcopy(result := input_result; a := input_a; status := input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:1997](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1997) · [mpdecimal.h.in:438](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L438)


<a id="method-capi_c5a62eca2e305b12"></a>
## `mpd_qcopy_abs`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `status` | `uint32_t *` | Parameter of the source C declaration. |

```c
int mpd_qcopy_abs ( mpd_t * result , const mpd_t * a , uint32_t * status )
```

Copy a decimal and set the sign to positive. In case of an error, the status is set to MPD_Malloc_error.

**Native result:** `int`.

**Call shape:**

```lm2
number\decimal\mpdecimal\qcopy_abs(result := input_result; a := input_a; status := input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:2075](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L2075) · [mpdecimal.h.in:441](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L441)


<a id="method-capi_8659fee3d7ef72f3"></a>
## `mpd_qcopy_cxx`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |

```c
int mpd_qcopy_cxx ( mpd_t * result , const mpd_t * a )
```

Same as mpd_qcopy, but do not set the result to NaN on failure.

**Native result:** `int`.

**Call shape:**

```lm2
number\decimal\mpdecimal\qcopy_cxx(result := input_result; a := input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:2018](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L2018) · [mpdecimal.h.in:439](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L439)


<a id="method-capi_75203af1e97af0bd"></a>
## `mpd_qcopy_negate`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `status` | `uint32_t *` | Parameter of the source C declaration. |

```c
int mpd_qcopy_negate ( mpd_t * result , const mpd_t * a , uint32_t * status )
```

Copy a decimal and negate the sign. In case of an error, the status is set to MPD_Malloc_error.

**Native result:** `int`.

**Call shape:**

```lm2
number\decimal\mpdecimal\qcopy_negate(result := input_result; a := input_a; status := input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:2089](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L2089) · [mpdecimal.h.in:442](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L442)


<a id="method-capi_149f4d77a49a1627"></a>
## `mpd_qcopy_sign`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `b` | `const mpd_t *` | Parameter of the source C declaration. |
| `status` | `uint32_t *` | Parameter of the source C declaration. |

```c
int mpd_qcopy_sign ( mpd_t * result , const mpd_t * a , const mpd_t * b , uint32_t * status )
```

Copy a decimal, setting the sign of the first operand to the sign of the second operand. In case of an error, the status is set to MPD_Malloc_error.

**Native result:** `int`.

**Call shape:**

```lm2
number\decimal\mpdecimal\qcopy_sign(result := input_result; a := input_a; b := input_b; status := input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:2103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L2103) · [mpdecimal.h.in:443](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L443)


<a id="method-capi_675e1a28f6926ab4"></a>
## `mpd_qdiv`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `q` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `b` | `const mpd_t *` | Parameter of the source C declaration. |
| `ctx` | `const mpd_context_t *` | Parameter of the source C declaration. |
| `status` | `uint32_t *` | Parameter of the source C declaration. |

```c
void mpd_qdiv ( mpd_t * q , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

Divide a by b.

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\qdiv(q := input_q; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:3875](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3875) · [mpdecimal.h.in:504](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L504)


<a id="method-capi_ff9f4e346eb8a039"></a>
## `mpd_qdiv_i32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `b` | `int32_t` | Parameter of the source C declaration. |
| `ctx` | `const mpd_context_t *` | Parameter of the source C declaration. |
| `status` | `uint32_t *` | Parameter of the source C declaration. |

```c
void mpd_qdiv_i32 ( mpd_t * result , const mpd_t * a , int32_t b , const mpd_context_t * ctx , uint32_t * status )
```

Divide decimal by int32_t.

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\qdiv_i32(result := input_result; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:4217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L4217) · [mpdecimal.h.in:506](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L506)


<a id="method-capi_ca1392721b2366b2"></a>
## `mpd_qdiv_i64`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `b` | `int64_t` | Parameter of the source C declaration. |
| `ctx` | `const mpd_context_t *` | Parameter of the source C declaration. |
| `status` | `uint32_t *` | Parameter of the source C declaration. |

```c
void mpd_qdiv_i64 ( mpd_t * result , const mpd_t * a , int64_t b , const mpd_context_t * ctx , uint32_t * status )
```

Divide decimal by int64_t.

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\qdiv_i64(result := input_result; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:4234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L4234) · [mpdecimal.h.in:528](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L528)


<a id="method-capi_016297d8bbf3779c"></a>
## `mpd_qdiv_ssize`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `b` | `mpd_ssize_t` | Parameter of the source C declaration. |
| `ctx` | `const mpd_context_t *` | Parameter of the source C declaration. |
| `status` | `uint32_t *` | Parameter of the source C declaration. |

```c
void mpd_qdiv_ssize ( mpd_t * result , const mpd_t * a , mpd_ssize_t b , const mpd_context_t * ctx , uint32_t * status )
```

Divide decimal by mpd_ssize_t.

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\qdiv_ssize(result := input_result; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:4189](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L4189) · [mpdecimal.h.in:505](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L505)


<a id="method-capi_db968b725c18c373"></a>
## `mpd_qdiv_u32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `b` | `uint32_t` | Parameter of the source C declaration. |
| `ctx` | `const mpd_context_t *` | Parameter of the source C declaration. |
| `status` | `uint32_t *` | Parameter of the source C declaration. |

```c
void mpd_qdiv_u32 ( mpd_t * result , const mpd_t * a , uint32_t b , const mpd_context_t * ctx , uint32_t * status )
```

Divide decimal by uint32_t.

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\qdiv_u32(result := input_result; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:4225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L4225) · [mpdecimal.h.in:508](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L508)


<a id="method-capi_efb3d7b071d5a085"></a>
## `mpd_qdiv_u64`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `b` | `uint64_t` | Parameter of the source C declaration. |
| `ctx` | `const mpd_context_t *` | Parameter of the source C declaration. |
| `status` | `uint32_t *` | Parameter of the source C declaration. |

```c
void mpd_qdiv_u64 ( mpd_t * result , const mpd_t * a , uint64_t b , const mpd_context_t * ctx , uint32_t * status )
```

Divide decimal by uint64_t.

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\qdiv_u64(result := input_result; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:4242](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L4242) · [mpdecimal.h.in:529](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L529)


<a id="method-capi_e3cb76cb8e47cd87"></a>
## `mpd_qdiv_uint`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `b` | `mpd_uint_t` | Parameter of the source C declaration. |
| `ctx` | `const mpd_context_t *` | Parameter of the source C declaration. |
| `status` | `uint32_t *` | Parameter of the source C declaration. |

```c
void mpd_qdiv_uint ( mpd_t * result , const mpd_t * a , mpd_uint_t b , const mpd_context_t * ctx , uint32_t * status )
```

Divide decimal by mpd_uint_t.

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\qdiv_uint(result := input_result; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:4203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L4203) · [mpdecimal.h.in:507](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L507)


<a id="method-capi_6bf299916a8ad17c"></a>
## `mpd_qdivint`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `q` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `b` | `const mpd_t *` | Parameter of the source C declaration. |
| `ctx` | `const mpd_context_t *` | Parameter of the source C declaration. |
| `status` | `uint32_t *` | Parameter of the source C declaration. |

```c
void mpd_qdivint ( mpd_t * q , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\qdivint(q := input_q; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:509](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L509)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_340202c4d1e70c89"></a>
## `mpd_qdivmod`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `q` | `mpd_t *` | Parameter of the source C declaration. |
| `r` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `b` | `const mpd_t *` | Parameter of the source C declaration. |
| `ctx` | `const mpd_context_t *` | Parameter of the source C declaration. |
| `status` | `uint32_t *` | Parameter of the source C declaration. |

```c
void mpd_qdivmod ( mpd_t * q , mpd_t * r , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

Integer division with remainder.

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\qdivmod(q := input_q; r := input_r; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:4092](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L4092) · [mpdecimal.h.in:512](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L512)


<a id="method-capi_aef3fb57ade467d9"></a>
## `mpd_qexp`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `ctx` | `const mpd_context_t *` | Parameter of the source C declaration. |
| `status` | `uint32_t *` | Parameter of the source C declaration. |

```c
void mpd_qexp ( mpd_t * result , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )
```

exp(a)

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\qexp(result := input_result; a := input_a; ctx := input_ctx; status := input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:4492](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L4492) · [mpdecimal.h.in:515](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L515)


<a id="method-capi_9647db99b3d1b28f"></a>
## `mpd_qexport_u16`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `rdata` | `uint16_t * *` | Parameter of the source C declaration. |
| `rlen` | `size_t` | Parameter of the source C declaration. |
| `base` | `uint32_t` | Parameter of the source C declaration. |
| `src` | `const mpd_t *` | Parameter of the source C declaration. |
| `status` | `uint32_t *` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
number\decimal\mpdecimal\qexport_u16(rdata := input_rdata; rlen := input_rlen; base := input_base; src := input_src; status := input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:8506](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L8506) · [mpdecimal.h.in:540](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L540)


<a id="method-capi_0805eaa8914e5267"></a>
## `mpd_qexport_u32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `rdata` | `uint32_t * *` | Parameter of the source C declaration. |
| `rlen` | `size_t` | Parameter of the source C declaration. |
| `base` | `uint32_t` | Parameter of the source C declaration. |
| `src` | `const mpd_t *` | Parameter of the source C declaration. |
| `status` | `uint32_t *` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
number\decimal\mpdecimal\qexport_u32(rdata := input_rdata; rlen := input_rlen; base := input_base; src := input_src; status := input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:8585](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L8585) · [mpdecimal.h.in:542](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L542)


<a id="method-capi_b2f41b533db33542"></a>
## `mpd_qfinalize`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `ctx` | `const mpd_context_t *` | Parameter of the source C declaration. |
| `status` | `uint32_t *` | Parameter of the source C declaration. |

```c
void mpd_qfinalize ( mpd_t * result , const mpd_context_t * ctx , uint32_t * status )
```

Finalize all operations.

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\qfinalize(result := input_result; ctx := input_ctx; status := input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:1963](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1963) · [mpdecimal.h.in:434](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L434)


<a id="method-capi_093dd491fc821701"></a>
## `mpd_qfloor`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `ctx` | `const mpd_context_t *` | Parameter of the source C declaration. |
| `status` | `uint32_t *` | Parameter of the source C declaration. |

```c
void mpd_qfloor ( mpd_t * result , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\qfloor(result := input_result; a := input_a; ctx := input_ctx; status := input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:471](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L471)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ec520e2df1f1eab2"></a>
## `mpd_qfma`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `b` | `const mpd_t *` | Parameter of the source C declaration. |
| `c` | `const mpd_t *` | Parameter of the source C declaration. |
| `ctx` | `const mpd_context_t *` | Parameter of the source C declaration. |
| `status` | `uint32_t *` | Parameter of the source C declaration. |

```c
void mpd_qfma ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_t * c , const mpd_context_t * ctx , uint32_t * status )
```

Fused multiply-add: (a * b) + c, with a single final rounding.

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\qfma(result := input_result; a := input_a; b := input_b; c := input_c; ctx := input_ctx; status := input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:4633](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L4633) · [mpdecimal.h.in:503](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L503)


<a id="method-capi_9debdd19922f91b2"></a>
## `mpd_qformat`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dec` | `const mpd_t *` | Parameter of the source C declaration. |
| `fmt` | `const char *` | Parameter of the source C declaration. |
| `ctx` | `const mpd_context_t *` | Parameter of the source C declaration. |
| `status` | `uint32_t *` | Parameter of the source C declaration. |

```c
char * mpd_qformat ( const mpd_t * dec , const char * fmt , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `char *`.

**Call shape:**

```lm2
number\decimal\mpdecimal\qformat(dec := input_dec; fmt := input_fmt; ctx := input_ctx; status := input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:375](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L375)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_decd3c79bbfa1a25"></a>
## `mpd_qformat_spec`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dec` | `const mpd_t *` | Parameter of the source C declaration. |
| `spec` | `const mpd_spec_t *` | Parameter of the source C declaration. |
| `ctx` | `const mpd_context_t *` | Parameter of the source C declaration. |
| `status` | `uint32_t *` | Parameter of the source C declaration. |

```c
char * mpd_qformat_spec ( const mpd_t * dec , const mpd_spec_t * spec , const mpd_context_t * ctx , uint32_t * status )
```

Return the string representation of an mpd_t, formatted according to 'spec'. The format specification is assumed to be valid. Memory errors are indicated as usual. This function is quiet.

**Native result:** `char *`.

**Call shape:**

```lm2
number\decimal\mpdecimal\qformat_spec(dec := input_dec; spec := input_spec; ctx := input_ctx; status := input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [io.c:1250](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/io.c#L1250) · [mpdecimal.h.in:374](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L374)


<a id="method-capi_9e35051f12bc7545"></a>
## `mpd_qget_i32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dec` | `const mpd_t *` | Parameter of the source C declaration. |
| `status` | `uint32_t *` | Parameter of the source C declaration. |

```c
int32_t mpd_qget_i32 ( const mpd_t * dec , uint32_t * status )
```

quietly get an int32_t from a decimal

**Native result:** `int32_t`.

**Call shape:**

```lm2
number\decimal\mpdecimal\qget_i32(dec := input_dec; status := input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:1555](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1555) · [mpdecimal.h.in:424](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L424)


<a id="method-capi_41254ebc3e87e90a"></a>
## `mpd_qget_i64`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dec` | `const mpd_t *` | Parameter of the source C declaration. |
| `status` | `uint32_t *` | Parameter of the source C declaration. |

```c
int64_t mpd_qget_i64 ( const mpd_t * dec , uint32_t * status )
```

quietly get an int64_t from a decimal

**Native result:** `int64_t`.

**Call shape:**

```lm2
number\decimal\mpdecimal\qget_i64(dec := input_dec; status := input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:1529](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1529) · [mpdecimal.h.in:427](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L427)


<a id="method-capi_17241ea38e45538a"></a>
## `mpd_qget_ssize`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dec` | `const mpd_t *` | Parameter of the source C declaration. |
| `status` | `uint32_t *` | Parameter of the source C declaration. |

```c
mpd_ssize_t mpd_qget_ssize ( const mpd_t * dec , uint32_t * status )
```

quietly get a C integer type from an mpd_t

quietly get an mpd_ssize_t from a decimal

**Native result:** `mpd_ssize_t`.

**Call shape:**

```lm2
number\decimal\mpdecimal\qget_ssize(dec := input_dec; status := input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:1410](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1410) · [mpdecimal.h.in:419](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L419) · [mpdecimal.h.in:420](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L420)


<a id="method-capi_dc79ed094fd93a9a"></a>
## `mpd_qget_u32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dec` | `const mpd_t *` | Parameter of the source C declaration. |
| `status` | `uint32_t *` | Parameter of the source C declaration. |

```c
uint32_t mpd_qget_u32 ( const mpd_t * dec , uint32_t * status )
```

quietly get a uint32_t from a decimal

**Native result:** `uint32_t`.

**Call shape:**

```lm2
number\decimal\mpdecimal\qget_u32(dec := input_dec; status := input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:1536](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1536) · [mpdecimal.h.in:425](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L425)


<a id="method-capi_e1fc065c9085093b"></a>
## `mpd_qget_u64`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dec` | `const mpd_t *` | Parameter of the source C declaration. |
| `status` | `uint32_t *` | Parameter of the source C declaration. |

```c
uint64_t mpd_qget_u64 ( const mpd_t * dec , uint32_t * status )
```

quietly get a uint64_t from a decimal

**Native result:** `uint64_t`.

**Call shape:**

```lm2
number\decimal\mpdecimal\qget_u64(dec := input_dec; status := input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:1522](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1522) · [mpdecimal.h.in:428](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L428)


<a id="method-capi_d90f35955c7ddbdf"></a>
## `mpd_qget_uint`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dec` | `const mpd_t *` | Parameter of the source C declaration. |
| `status` | `uint32_t *` | Parameter of the source C declaration. |

```c
mpd_uint_t mpd_qget_uint ( const mpd_t * dec , uint32_t * status )
```

Sets Invalid_operation for: - specials - negative numbers (except negative zero) - non-integers - overflow

**Native result:** `mpd_uint_t`.

**Call shape:**

```lm2
number\decimal\mpdecimal\qget_uint(dec := input_dec; status := input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:1390](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1390) · [mpdecimal.h.in:421](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L421)


<a id="method-capi_28e1cc46235459ac"></a>
## `mpd_qimport_u16`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `srcdata` | `const uint16_t *` | Parameter of the source C declaration. |
| `srclen` | `size_t` | Parameter of the source C declaration. |
| `srcsign` | `uint8_t` | Parameter of the source C declaration. |
| `srcbase` | `uint32_t` | Parameter of the source C declaration. |
| `ctx` | `const mpd_context_t *` | Parameter of the source C declaration. |
| `status` | `uint32_t *` | Parameter of the source C declaration. |

```c
void mpd_qimport_u16 ( mpd_t * result , const uint16_t * srcdata , size_t srclen , uint8_t srcsign , uint32_t srcbase , const mpd_context_t * ctx , uint32_t * status )
```

Converts a multiprecision integer with base <= UINT16_MAX+1 to an mpd_t. The least significant word of the source is srcdata[0].

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\qimport_u16(result := input_result; srcdata := input_srcdata; srclen := input_srclen; srcsign := input_srcsign; srcbase := input_srcbase; ctx := input_ctx; status := input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:8679](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L8679) · [mpdecimal.h.in:534](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L534)


<a id="method-capi_2d674b5c4eb091cc"></a>
## `mpd_qimport_u32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `srcdata` | `const uint32_t *` | Parameter of the source C declaration. |
| `srclen` | `size_t` | Parameter of the source C declaration. |
| `srcsign` | `uint8_t` | Parameter of the source C declaration. |
| `srcbase` | `uint32_t` | Parameter of the source C declaration. |
| `ctx` | `const mpd_context_t *` | Parameter of the source C declaration. |
| `status` | `uint32_t *` | Parameter of the source C declaration. |

```c
void mpd_qimport_u32 ( mpd_t * result , const uint32_t * srcdata , size_t srclen , uint8_t srcsign , uint32_t srcbase , const mpd_context_t * ctx , uint32_t * status )
```

Converts a multiprecision integer with base <= UINT32_MAX to an mpd_t. The least significant word of the source is srcdata[0].

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\qimport_u32(result := input_result; srcdata := input_srcdata; srclen := input_srclen; srcsign := input_srcsign; srcbase := input_srcbase; ctx := input_ctx; status := input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:8733](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L8733) · [mpdecimal.h.in:537](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L537)


<a id="method-capi_e3ebf7c4fd9cc377"></a>
## `mpd_qinvert`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `ctx` | `const mpd_context_t *` | Parameter of the source C declaration. |
| `status` | `uint32_t *` | Parameter of the source C declaration. |

```c
void mpd_qinvert ( mpd_t * result , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )
```

Logical Xor

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\qinvert(result := input_result; a := input_a; ctx := input_ctx; status := input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:2800](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L2800) · [mpdecimal.h.in:446](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L446)


<a id="method-capi_9bd682fa5402afbe"></a>
## `mpd_qinvroot`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `ctx` | `const mpd_context_t *` | Parameter of the source C declaration. |
| `status` | `uint32_t *` | Parameter of the source C declaration. |

```c
void mpd_qinvroot ( mpd_t * result , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\qinvroot(result := input_result; a := input_a; ctx := input_ctx; status := input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:520](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L520)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_fabd6609c690af90"></a>
## `mpd_qln`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `ctx` | `const mpd_context_t *` | Parameter of the source C declaration. |
| `status` | `uint32_t *` | Parameter of the source C declaration. |

```c
void mpd_qln ( mpd_t * result , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )
```

ln(a)

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\qln(result := input_result; a := input_a; ctx := input_ctx; status := input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:5057](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L5057) · [mpdecimal.h.in:517](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L517)


<a id="method-capi_37a30720fef15926"></a>
## `mpd_qln10`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `prec` | `mpd_ssize_t` | Parameter of the source C declaration. |
| `status` | `uint32_t *` | Parameter of the source C declaration. |

```c
void mpd_qln10 ( mpd_t * result , mpd_ssize_t prec , uint32_t * status )
```

Set 'result' to log(10). Ulp error: abs(result - log(10)) < ulp(log(10)) Relative error: abs(result - log(10)) < 5 * 10**-prec * log(10)

NOTE: The relative error is not derived from the ulp error, but
calculated separately using the fact that 23/10 < log(10) < 24/10.

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\qln10(result := input_result; prec := input_prec; status := input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:4744](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L4744) · [mpdecimal.h.in:516](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L516)


<a id="method-capi_8a17312f63bd317b"></a>
## `mpd_qlog10`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `ctx` | `const mpd_context_t *` | Parameter of the source C declaration. |
| `status` | `uint32_t *` | Parameter of the source C declaration. |

```c
void mpd_qlog10 ( mpd_t * result , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )
```

log10(a)

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\qlog10(result := input_result; a := input_a; ctx := input_ctx; status := input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:5249](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L5249) · [mpdecimal.h.in:518](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L518)


<a id="method-capi_a5f5f85a75b8edd7"></a>
## `mpd_qlogb`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `ctx` | `const mpd_context_t *` | Parameter of the source C declaration. |
| `status` | `uint32_t *` | Parameter of the source C declaration. |

```c
void mpd_qlogb ( mpd_t * result , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )
```

Exponent of the magnitude of the most significant digit of the operand.

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\qlogb(result := input_result; a := input_a; ctx := input_ctx; status := input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:2848](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L2848) · [mpdecimal.h.in:447](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L447)


<a id="method-capi_9e3d6c3a1bd9eabb"></a>
## `mpd_qmax`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `b` | `const mpd_t *` | Parameter of the source C declaration. |
| `ctx` | `const mpd_context_t *` | Parameter of the source C declaration. |
| `status` | `uint32_t *` | Parameter of the source C declaration. |

```c
void mpd_qmax ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

Maximum of the two operands. Attention: If one operand is a quiet NaN and the other is numeric, the numeric operand is returned. This may not be what one expects.

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\qmax(result := input_result; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:5410](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L5410) · [mpdecimal.h.in:475](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L475)


<a id="method-capi_0cb14819fcddb332"></a>
## `mpd_qmax_mag`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `b` | `const mpd_t *` | Parameter of the source C declaration. |
| `ctx` | `const mpd_context_t *` | Parameter of the source C declaration. |
| `status` | `uint32_t *` | Parameter of the source C declaration. |

```c
void mpd_qmax_mag ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

Maximum magnitude: Same as mpd_max(), but compares the operands with their sign ignored.

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\qmax_mag(result := input_result; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:5447](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L5447) · [mpdecimal.h.in:476](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L476)


<a id="method-capi_93920f6cab7b1740"></a>
## `mpd_qmaxcoeff`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `ctx` | `const mpd_context_t *` | Parameter of the source C declaration. |
| `status` | `uint32_t *` | Parameter of the source C declaration. |

```c
void mpd_qmaxcoeff ( mpd_t * result , const mpd_context_t * ctx , uint32_t * status )
```

Set the coefficient to all nines.

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\qmaxcoeff(result := input_result; ctx := input_ctx; status := input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:784](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L784) · [mpdecimal.h.in:399](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L399)


<a id="method-capi_8a9ca3aa9ce56c3e"></a>
## `mpd_qmin`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `b` | `const mpd_t *` | Parameter of the source C declaration. |
| `ctx` | `const mpd_context_t *` | Parameter of the source C declaration. |
| `status` | `uint32_t *` | Parameter of the source C declaration. |

```c
void mpd_qmin ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

Minimum of the two operands. Attention: If one operand is a quiet NaN and the other is numeric, the numeric operand is returned. This may not be what one expects.

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\qmin(result := input_result; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:5483](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L5483) · [mpdecimal.h.in:477](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L477)


<a id="method-capi_d2a60ea2ddc2db9a"></a>
## `mpd_qmin_mag`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `b` | `const mpd_t *` | Parameter of the source C declaration. |
| `ctx` | `const mpd_context_t *` | Parameter of the source C declaration. |
| `status` | `uint32_t *` | Parameter of the source C declaration. |

```c
void mpd_qmin_mag ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

Minimum magnitude: Same as mpd_min(), but compares the operands with their sign ignored.

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\qmin_mag(result := input_result; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:5520](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L5520) · [mpdecimal.h.in:478](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L478)


<a id="method-capi_ef03962884862062"></a>
## `mpd_qminus`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `ctx` | `const mpd_context_t *` | Parameter of the source C declaration. |
| `status` | `uint32_t *` | Parameter of the source C declaration. |

```c
void mpd_qminus ( mpd_t * result , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )
```

Like the minus operator.

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\qminus(result := input_result; a := input_a; ctx := input_ctx; status := input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:6242](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L6242) · [mpdecimal.h.in:479](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L479)


<a id="method-capi_d863b5fe7cab85b2"></a>
## `mpd_qmul`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `b` | `const mpd_t *` | Parameter of the source C declaration. |
| `ctx` | `const mpd_context_t *` | Parameter of the source C declaration. |
| `status` | `uint32_t *` | Parameter of the source C declaration. |

```c
void mpd_qmul ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

Multiply a and b.

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\qmul(result := input_result; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:6133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L6133) · [mpdecimal.h.in:498](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L498)


<a id="method-capi_19d79e50d213d26b"></a>
## `mpd_qmul_i32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `b` | `int32_t` | Parameter of the source C declaration. |
| `ctx` | `const mpd_context_t *` | Parameter of the source C declaration. |
| `status` | `uint32_t *` | Parameter of the source C declaration. |

```c
void mpd_qmul_i32 ( mpd_t * result , const mpd_t * a , int32_t b , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\qmul_i32(result := input_result; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:500](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L500)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ac9baed4b96110e0"></a>
## `mpd_qmul_i64`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `b` | `int64_t` | Parameter of the source C declaration. |
| `ctx` | `const mpd_context_t *` | Parameter of the source C declaration. |
| `status` | `uint32_t *` | Parameter of the source C declaration. |

```c
void mpd_qmul_i64 ( mpd_t * result , const mpd_t * a , int64_t b , const mpd_context_t * ctx , uint32_t * status )
```

Multiply decimal and int64_t.

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\qmul_i64(result := input_result; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:6213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L6213) · [mpdecimal.h.in:526](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L526)


<a id="method-capi_5e29d02cfcb3c6b0"></a>
## `mpd_qmul_ssize`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `b` | `mpd_ssize_t` | Parameter of the source C declaration. |
| `ctx` | `const mpd_context_t *` | Parameter of the source C declaration. |
| `status` | `uint32_t *` | Parameter of the source C declaration. |

```c
void mpd_qmul_ssize ( mpd_t * result , const mpd_t * a , mpd_ssize_t b , const mpd_context_t * ctx , uint32_t * status )
```

Multiply decimal and mpd_ssize_t.

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\qmul_ssize(result := input_result; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:6156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L6156) · [mpdecimal.h.in:499](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L499)


<a id="method-capi_6f919e037927ea8c"></a>
## `mpd_qmul_u32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `b` | `uint32_t` | Parameter of the source C declaration. |
| `ctx` | `const mpd_context_t *` | Parameter of the source C declaration. |
| `status` | `uint32_t *` | Parameter of the source C declaration. |

```c
void mpd_qmul_u32 ( mpd_t * result , const mpd_t * a , uint32_t b , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\qmul_u32(result := input_result; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:502](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L502)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_49006c534c2dcd4a"></a>
## `mpd_qmul_u64`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `b` | `uint64_t` | Parameter of the source C declaration. |
| `ctx` | `const mpd_context_t *` | Parameter of the source C declaration. |
| `status` | `uint32_t *` | Parameter of the source C declaration. |

```c
void mpd_qmul_u64 ( mpd_t * result , const mpd_t * a , uint64_t b , const mpd_context_t * ctx , uint32_t * status )
```

Multiply decimal and uint64_t.

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\qmul_u64(result := input_result; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:6227](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L6227) · [mpdecimal.h.in:527](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L527)


<a id="method-capi_75a1678993e9aeb6"></a>
## `mpd_qmul_uint`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `b` | `mpd_uint_t` | Parameter of the source C declaration. |
| `ctx` | `const mpd_context_t *` | Parameter of the source C declaration. |
| `status` | `uint32_t *` | Parameter of the source C declaration. |

```c
void mpd_qmul_uint ( mpd_t * result , const mpd_t * a , mpd_uint_t b , const mpd_context_t * ctx , uint32_t * status )
```

Multiply decimal and mpd_uint_t.

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\qmul_uint(result := input_result; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:6170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L6170) · [mpdecimal.h.in:501](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L501)


<a id="method-capi_19c3ecc32242fd28"></a>
## `mpd_qncopy`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const mpd_t *` | Parameter of the source C declaration. |

```c
mpd_t * mpd_qncopy ( const mpd_t * a )
```

Return a newly allocated copy of the operand. In case of an error, status is set to MPD_Malloc_error and the return value is NULL.

**Native result:** `mpd_t *`.

**Call shape:**

```lm2
number\decimal\mpdecimal\qncopy(a := input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:2054](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L2054) · [mpdecimal.h.in:440](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L440)


<a id="method-capi_b31e30c78061e850"></a>
## `mpd_qnew`

### Arguments

No arguments.

```c
mpd_t * mpd_qnew ( void )
```

Allocate a new decimal with a coefficient of length MPD_MINALLOC. In case of an error the return value is NULL.

**Native result:** `mpd_t *`.

**Call shape:**

```lm2
number\decimal\mpdecimal\qnew()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [mpalloc.c:178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpalloc.c#L178) · [mpdecimal.h.in:785](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L785)


<a id="method-capi_745e861197f94930"></a>
## `mpd_qnew_size`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `nwords` | `mpd_ssize_t` | Parameter of the source C declaration. |

```c
mpd_t * mpd_qnew_size ( mpd_ssize_t nwords )
```

Allocate a new decimal with a coefficient of length 'nwords'. In case of an error the return value is NULL.

**Native result:** `mpd_t *`.

**Call shape:**

```lm2
number\decimal\mpdecimal\qnew_size(nwords := input_nwords)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpalloc.c:149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpalloc.c#L149) · [mpdecimal.h.in:787](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L787)


<a id="method-capi_5b9fecbb7b8cfaf0"></a>
## `mpd_qnext_minus`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `ctx` | `const mpd_context_t *` | Parameter of the source C declaration. |
| `status` | `uint32_t *` | Parameter of the source C declaration. |

```c
void mpd_qnext_minus ( mpd_t * result , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )
```

The largest representable number that is smaller than the operand.

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\qnext_minus(result := input_result; a := input_a; ctx := input_ctx; status := input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:6284](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L6284) · [mpdecimal.h.in:481](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L481)


<a id="method-capi_96d85cd8365ae635"></a>
## `mpd_qnext_plus`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `ctx` | `const mpd_context_t *` | Parameter of the source C declaration. |
| `status` | `uint32_t *` | Parameter of the source C declaration. |

```c
void mpd_qnext_plus ( mpd_t * result , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )
```

The smallest representable number that is larger than the operand.

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\qnext_plus(result := input_result; a := input_a; ctx := input_ctx; status := input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:6331](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L6331) · [mpdecimal.h.in:482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L482)


<a id="method-capi_e26da8851357f325"></a>
## `mpd_qnext_toward`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `b` | `const mpd_t *` | Parameter of the source C declaration. |
| `ctx` | `const mpd_context_t *` | Parameter of the source C declaration. |
| `status` | `uint32_t *` | Parameter of the source C declaration. |

```c
void mpd_qnext_toward ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

The number closest to the first operand that is in the direction towards the second operand.

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\qnext_toward(result := input_result; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:6378](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L6378) · [mpdecimal.h.in:483](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L483)


<a id="method-capi_488391b1388b7c4c"></a>
## `mpd_qor`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `b` | `const mpd_t *` | Parameter of the source C declaration. |
| `ctx` | `const mpd_context_t *` | Parameter of the source C declaration. |
| `status` | `uint32_t *` | Parameter of the source C declaration. |

```c
void mpd_qor ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

Logical Or

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\qor(result := input_result; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:2868](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L2868) · [mpdecimal.h.in:448](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L448)


<a id="method-capi_6466e823e524dba1"></a>
## `mpd_qplus`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `ctx` | `const mpd_context_t *` | Parameter of the source C declaration. |
| `status` | `uint32_t *` | Parameter of the source C declaration. |

```c
void mpd_qplus ( mpd_t * result , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )
```

Like the plus operator.

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\qplus(result := input_result; a := input_a; ctx := input_ctx; status := input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:6263](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L6263) · [mpdecimal.h.in:480](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L480)


<a id="method-capi_79193ceb05a901f3"></a>
## `mpd_qpow`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `base` | `const mpd_t *` | Parameter of the source C declaration. |
| `exp` | `const mpd_t *` | Parameter of the source C declaration. |
| `ctx` | `const mpd_context_t *` | Parameter of the source C declaration. |
| `status` | `uint32_t *` | Parameter of the source C declaration. |

```c
void mpd_qpow ( mpd_t * result , const mpd_t * base , const mpd_t * exp , const mpd_context_t * ctx , uint32_t * status )
```

The power function: base**exp

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\qpow(result := input_result; base := input_base; exp := input_exp; ctx := input_ctx; status := input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:6849](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L6849) · [mpdecimal.h.in:513](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L513)


<a id="method-capi_af078543fe38acf7"></a>
## `mpd_qpowmod`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `base` | `const mpd_t *` | Parameter of the source C declaration. |
| `exp` | `const mpd_t *` | Parameter of the source C declaration. |
| `mod` | `const mpd_t *` | Parameter of the source C declaration. |
| `ctx` | `const mpd_context_t *` | Parameter of the source C declaration. |
| `status` | `uint32_t *` | Parameter of the source C declaration. |

```c
void mpd_qpowmod ( mpd_t * result , const mpd_t * base , const mpd_t * exp , const mpd_t * mod , const mpd_context_t * ctx , uint32_t * status )
```

The powmod function: (base**exp) % mod

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\qpowmod(result := input_result; base := input_base; exp := input_exp; mod := input_mod; ctx := input_ctx; status := input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:6970](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L6970) · [mpdecimal.h.in:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L514)


<a id="method-capi_67cacf9280bf8050"></a>
## `mpd_qquantize`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `b` | `const mpd_t *` | Parameter of the source C declaration. |
| `ctx` | `const mpd_context_t *` | Parameter of the source C declaration. |
| `status` | `uint32_t *` | Parameter of the source C declaration. |

```c
void mpd_qquantize ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\qquantize(result := input_result; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:484](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L484)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e485cf6bd2ae63ed"></a>
## `mpd_qreduce`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `ctx` | `const mpd_context_t *` | Parameter of the source C declaration. |
| `status` | `uint32_t *` | Parameter of the source C declaration. |

```c
void mpd_qreduce ( mpd_t * result , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\qreduce(result := input_result; a := input_a; ctx := input_ctx; status := input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:487](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L487)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1673691791886939"></a>
## `mpd_qrem`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `r` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `b` | `const mpd_t *` | Parameter of the source C declaration. |
| `ctx` | `const mpd_context_t *` | Parameter of the source C declaration. |
| `status` | `uint32_t *` | Parameter of the source C declaration. |

```c
void mpd_qrem ( mpd_t * r , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\qrem(r := input_r; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:510](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L510)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_df72f2e9d547c6ed"></a>
## `mpd_qrem_near`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `r` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `b` | `const mpd_t *` | Parameter of the source C declaration. |
| `ctx` | `const mpd_context_t *` | Parameter of the source C declaration. |
| `status` | `uint32_t *` | Parameter of the source C declaration. |

```c
void mpd_qrem_near ( mpd_t * r , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\qrem_near(r := input_r; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:511](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L511)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c04bca4415f09a4d"></a>
## `mpd_qrescale`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `exp` | `mpd_ssize_t` | Parameter of the source C declaration. |
| `ctx` | `const mpd_context_t *` | Parameter of the source C declaration. |
| `status` | `uint32_t *` | Parameter of the source C declaration. |

```c
void mpd_qrescale ( mpd_t * result , const mpd_t * a , mpd_ssize_t exp , const mpd_context_t * ctx , uint32_t * status )
```

Rescale a number so that it has exponent 'exp'. Does not regard context precision, emax, emin, but uses the rounding mode. Special numbers are quietly copied. Restrictions:

MPD_MIN_ETINY <= exp <= MPD_MAX_EMAX+1
result->digits <= MPD_MAX_PREC+1

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\qrescale(result := input_result; a := input_a; exp := input_exp; ctx := input_ctx; status := input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:7394](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L7394) · [mpdecimal.h.in:485](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L485)


<a id="method-capi_c39d576f5003d26d"></a>
## `mpd_qrescale_fmt`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `exp` | `mpd_ssize_t` | Parameter of the source C declaration. |
| `ctx` | `const mpd_context_t *` | Parameter of the source C declaration. |
| `status` | `uint32_t *` | Parameter of the source C declaration. |

```c
void mpd_qrescale_fmt ( mpd_t * result , const mpd_t * a , mpd_ssize_t exp , const mpd_context_t * ctx , uint32_t * status )
```

Same as mpd_qrescale, but with relaxed restrictions. The result of this function should only be used for formatting a number and never as input for other operations.

MPD_MIN_ETINY-MPD_MAX_PREC <= exp <= MPD_MAX_EMAX+1
result->digits <= MPD_MAX_PREC+1

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\qrescale_fmt(result := input_result; a := input_a; exp := input_exp; ctx := input_ctx; status := input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:7414](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L7414) · [mpdecimal.h.in:486](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L486)


<a id="method-capi_920e4c6e112d2fa5"></a>
## `mpd_qresize`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `nwords` | `mpd_ssize_t` | Parameter of the source C declaration. |
| `status` | `uint32_t *` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
number\decimal\mpdecimal\qresize(result := input_result; nwords := input_nwords; status := input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:473](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L473) · [mpdecimal.h.in:791](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L791)


<a id="method-capi_3a751992f1d4af59"></a>
## `mpd_qresize_zero`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `nwords` | `mpd_ssize_t` | Parameter of the source C declaration. |
| `status` | `uint32_t *` | Parameter of the source C declaration. |

```c
int mpd_qresize_zero ( mpd_t * result , mpd_ssize_t nwords , uint32_t * status )
```

Same as mpd_qresize, but the complete coefficient (including the old memory area!) is initialized to zero.

**Native result:** `int`.

**Call shape:**

```lm2
number\decimal\mpdecimal\qresize_zero(result := input_result; nwords := input_nwords; status := input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:540](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L540) · [mpdecimal.h.in:792](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L792)


<a id="method-capi_c9a9330bfe182707"></a>
## `mpd_qrotate`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `b` | `const mpd_t *` | Parameter of the source C declaration. |
| `ctx` | `const mpd_context_t *` | Parameter of the source C declaration. |
| `status` | `uint32_t *` | Parameter of the source C declaration. |

```c
void mpd_qrotate ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

Rotate the coefficient of 'a' by 'b' digits. 'b' must be an integer with exponent 0.

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\qrotate(result := input_result; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:2961](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L2961) · [mpdecimal.h.in:453](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L453)


<a id="method-capi_6ac06cb7ec3cc9c9"></a>
## `mpd_qround_to_int`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `ctx` | `const mpd_context_t *` | Parameter of the source C declaration. |
| `status` | `uint32_t *` | Parameter of the source C declaration. |

```c
void mpd_qround_to_int ( mpd_t * result , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\qround_to_int(result := input_result; a := input_a; ctx := input_ctx; status := input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:469](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L469)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8956a9c8b7048a50"></a>
## `mpd_qround_to_intx`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `ctx` | `const mpd_context_t *` | Parameter of the source C declaration. |
| `status` | `uint32_t *` | Parameter of the source C declaration. |

```c
void mpd_qround_to_intx ( mpd_t * result , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\qround_to_intx(result := input_result; a := input_a; ctx := input_ctx; status := input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:468](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L468)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2db6aa67476e26f4"></a>
## `mpd_qscaleb`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `b` | `const mpd_t *` | Parameter of the source C declaration. |
| `ctx` | `const mpd_context_t *` | Parameter of the source C declaration. |
| `status` | `uint32_t *` | Parameter of the source C declaration. |

```c
void mpd_qscaleb ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

b must be an integer with exponent 0 and in the range +-2*(emax + prec). XXX: In my opinion +-(2*emax + prec) would be more sensible. The result is a with the value of b added to its exponent.

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\qscaleb(result := input_result; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:3036](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3036) · [mpdecimal.h.in:449](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L449)


<a id="method-capi_30a11435d6e09686"></a>
## `mpd_qset_i32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `int32_t` | Parameter of the source C declaration. |
| `ctx` | `const mpd_context_t *` | Parameter of the source C declaration. |
| `status` | `uint32_t *` | Parameter of the source C declaration. |

```c
void mpd_qset_i32 ( mpd_t * result , int32_t a , const mpd_context_t * ctx , uint32_t * status )
```

quietly set a decimal from an int32_t

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\qset_i32(result := input_result; a := input_a; ctx := input_ctx; status := input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:1181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1181) · [mpdecimal.h.in:403](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L403)


<a id="method-capi_e90730f1fcd7cc7e"></a>
## `mpd_qset_i64`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `int64_t` | Parameter of the source C declaration. |
| `ctx` | `const mpd_context_t *` | Parameter of the source C declaration. |
| `status` | `uint32_t *` | Parameter of the source C declaration. |

```c
void mpd_qset_i64 ( mpd_t * result , int64_t a , const mpd_context_t * ctx , uint32_t * status )
```

quietly set a decimal from an int64_t

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\qset_i64(result := input_result; a := input_a; ctx := input_ctx; status := input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1260) · [mpdecimal.h.in:407](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L407)


<a id="method-capi_c79286b082b0cf21"></a>
## `mpd_qset_i64_exact`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `int64_t` | Parameter of the source C declaration. |
| `status` | `uint32_t *` | Parameter of the source C declaration. |

```c
void mpd_qset_i64_exact ( mpd_t * result , int64_t a , uint32_t * status )
```

quietly set a decimal from an int64_t, use a maxcontext for conversion

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\qset_i64_exact(result := input_result; a := input_a; status := input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:1272](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1272) · [mpdecimal.h.in:409](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L409)


<a id="method-capi_a477bc711ace37b5"></a>
## `mpd_qset_ssize`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `mpd_ssize_t` | Parameter of the source C declaration. |
| `ctx` | `const mpd_context_t *` | Parameter of the source C declaration. |
| `status` | `uint32_t *` | Parameter of the source C declaration. |

```c
void mpd_qset_ssize ( mpd_t * result , mpd_ssize_t a , const mpd_context_t * ctx , uint32_t * status )
```

quietly assign a C integer type to an mpd_t

quietly set a decimal from an mpd_ssize_t

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\qset_ssize(result := input_result; a := input_a; ctx := input_ctx; status := input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:1163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1163) · [mpdecimal.h.in:401](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L401) · [mpdecimal.h.in:402](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L402)


<a id="method-capi_b790c46b3c00b5e5"></a>
## `mpd_qset_string`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dec` | `mpd_t *` | Parameter of the source C declaration. |
| `s` | `const char *` | Parameter of the source C declaration. |
| `ctx` | `const mpd_context_t *` | Parameter of the source C declaration. |
| `status` | `uint32_t *` | Parameter of the source C declaration. |

```c
void mpd_qset_string ( mpd_t * dec , const char * s , const mpd_context_t * ctx , uint32_t * status )
```

assignment from a string

convert a character string to a decimal

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\qset_string(dec := input_dec; s := input_s; ctx := input_ctx; status := input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [io.c:196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/io.c#L196) · [mpdecimal.h.in:389](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L389) · [mpdecimal.h.in:390](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L390)


<a id="method-capi_9c6a984297435eba"></a>
## `mpd_qset_string_exact`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dec` | `mpd_t *` | Parameter of the source C declaration. |
| `s` | `const char *` | Parameter of the source C declaration. |
| `status` | `uint32_t *` | Parameter of the source C declaration. |

```c
void mpd_qset_string_exact ( mpd_t * dec , const char * s , uint32_t * status )
```

convert a character string to a decimal, use a maxcontext for conversion

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\qset_string_exact(dec := input_dec; s := input_s; status := input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [io.c:328](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/io.c#L328) · [mpdecimal.h.in:391](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L391)


<a id="method-capi_ac12e26543937568"></a>
## `mpd_qset_u32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `uint32_t` | Parameter of the source C declaration. |
| `ctx` | `const mpd_context_t *` | Parameter of the source C declaration. |
| `status` | `uint32_t *` | Parameter of the source C declaration. |

```c
void mpd_qset_u32 ( mpd_t * result , uint32_t a , const mpd_context_t * ctx , uint32_t * status )
```

quietly set a decimal from a uint32_t

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\qset_u32(result := input_result; a := input_a; ctx := input_ctx; status := input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:1189](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1189) · [mpdecimal.h.in:405](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L405)


<a id="method-capi_beabe232dc00a5ce"></a>
## `mpd_qset_u64`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `uint64_t` | Parameter of the source C declaration. |
| `ctx` | `const mpd_context_t *` | Parameter of the source C declaration. |
| `status` | `uint32_t *` | Parameter of the source C declaration. |

```c
void mpd_qset_u64 ( mpd_t * result , uint64_t a , const mpd_context_t * ctx , uint32_t * status )
```

quietly set a decimal from a uint64_t

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\qset_u64(result := input_result; a := input_a; ctx := input_ctx; status := input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:1293](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1293) · [mpdecimal.h.in:408](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L408)


<a id="method-capi_b38e775e5300a3e0"></a>
## `mpd_qset_u64_exact`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `uint64_t` | Parameter of the source C declaration. |
| `status` | `uint32_t *` | Parameter of the source C declaration. |

```c
void mpd_qset_u64_exact ( mpd_t * result , uint64_t a , uint32_t * status )
```

quietly set a decimal from a uint64_t, use a maxcontext for conversion

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\qset_u64_exact(result := input_result; a := input_a; status := input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:1305](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1305) · [mpdecimal.h.in:410](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L410)


<a id="method-capi_9e47ba39072b00e2"></a>
## `mpd_qset_uint`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `mpd_uint_t` | Parameter of the source C declaration. |
| `ctx` | `const mpd_context_t *` | Parameter of the source C declaration. |
| `status` | `uint32_t *` | Parameter of the source C declaration. |

```c
void mpd_qset_uint ( mpd_t * result , mpd_uint_t a , const mpd_context_t * ctx , uint32_t * status )
```

quietly set a decimal from an mpd_uint_t

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\qset_uint(result := input_result; a := input_a; ctx := input_ctx; status := input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:1172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1172) · [mpdecimal.h.in:404](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L404)


<a id="method-capi_7bc1d0ca456c40b5"></a>
## `mpd_qsetclamp`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `mpd_context_t *` | Parameter of the source C declaration. |
| `c` | `int` | Parameter of the source C declaration. |

```c
int mpd_qsetclamp ( mpd_context_t * ctx , int c )
```

**Native result:** `int`.

**Call shape:**

```lm2
number\decimal\mpdecimal\qsetclamp(ctx := input_ctx; c := input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:291](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L291)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b3defecdc90d59ac"></a>
## `mpd_qsetcr`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `mpd_context_t *` | Parameter of the source C declaration. |
| `c` | `int` | Parameter of the source C declaration. |

```c
int mpd_qsetcr ( mpd_context_t * ctx , int c )
```

**Native result:** `int`.

**Call shape:**

```lm2
number\decimal\mpdecimal\qsetcr(ctx := input_ctx; c := input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L292)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_badf01ca7f5be8f3"></a>
## `mpd_qsetemax`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `mpd_context_t *` | Parameter of the source C declaration. |
| `emax` | `mpd_ssize_t` | Parameter of the source C declaration. |

```c
int mpd_qsetemax ( mpd_context_t * ctx , mpd_ssize_t emax )
```

**Native result:** `int`.

**Call shape:**

```lm2
number\decimal\mpdecimal\qsetemax(ctx := input_ctx; emax := input_emax)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L286)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0dfc82c6c596b814"></a>
## `mpd_qsetemin`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `mpd_context_t *` | Parameter of the source C declaration. |
| `emin` | `mpd_ssize_t` | Parameter of the source C declaration. |

```c
int mpd_qsetemin ( mpd_context_t * ctx , mpd_ssize_t emin )
```

**Native result:** `int`.

**Call shape:**

```lm2
number\decimal\mpdecimal\qsetemin(ctx := input_ctx; emin := input_emin)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:287](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L287)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5629f1f936262237"></a>
## `mpd_qsetprec`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `mpd_context_t *` | Parameter of the source C declaration. |
| `prec` | `mpd_ssize_t` | Parameter of the source C declaration. |

```c
int mpd_qsetprec ( mpd_context_t * ctx , mpd_ssize_t prec )
```

**Native result:** `int`.

**Call shape:**

```lm2
number\decimal\mpdecimal\qsetprec(ctx := input_ctx; prec := input_prec)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L285)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_efb307872f0d6af7"></a>
## `mpd_qsetround`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `mpd_context_t *` | Parameter of the source C declaration. |
| `newround` | `int` | Parameter of the source C declaration. |

```c
int mpd_qsetround ( mpd_context_t * ctx , int newround )
```

**Native result:** `int`.

**Call shape:**

```lm2
number\decimal\mpdecimal\qsetround(ctx := input_ctx; newround := input_newround)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L288)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_00050a387be62d53"></a>
## `mpd_qsetstatus`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `mpd_context_t *` | Parameter of the source C declaration. |
| `flags` | `uint32_t` | Parameter of the source C declaration. |

```c
int mpd_qsetstatus ( mpd_context_t * ctx , uint32_t flags )
```

**Native result:** `int`.

**Call shape:**

```lm2
number\decimal\mpdecimal\qsetstatus(ctx := input_ctx; flags := input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L290)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_33ac85a9f1945ec6"></a>
## `mpd_qsettraps`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `mpd_context_t *` | Parameter of the source C declaration. |
| `flags` | `uint32_t` | Parameter of the source C declaration. |

```c
int mpd_qsettraps ( mpd_context_t * ctx , uint32_t flags )
```

**Native result:** `int`.

**Call shape:**

```lm2
number\decimal\mpdecimal\qsettraps(ctx := input_ctx; flags := input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:289](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L289)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c8c308eeae705e29"></a>
## `mpd_qshift`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `b` | `const mpd_t *` | Parameter of the source C declaration. |
| `ctx` | `const mpd_context_t *` | Parameter of the source C declaration. |
| `status` | `uint32_t *` | Parameter of the source C declaration. |

```c
void mpd_qshift ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

Same as mpd_shiftn(), but the shift is specified by the decimal b, which must be an integer with a zero exponent. Infinities remain infinities.

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\qshift(result := input_result; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:3139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3139) · [mpdecimal.h.in:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L457)


<a id="method-capi_658f87de6557b09a"></a>
## `mpd_qshiftl`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `n` | `mpd_ssize_t` | Parameter of the source C declaration. |
| `status` | `uint32_t *` | Parameter of the source C declaration. |

```c
int mpd_qshiftl ( mpd_t * result , const mpd_t * a , mpd_ssize_t n , uint32_t * status )
```

Shift the coefficient of the operand to the left, no check for specials. Both operands may be the same pointer. If the result length has to be increased, mpd_qresize() might fail with MPD_Malloc_error.

**Native result:** `int`.

**Call shape:**

```lm2
number\decimal\mpdecimal\qshiftl(result := input_result; a := input_a; n := input_n; status := input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:2497](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L2497) · [mpdecimal.h.in:454](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L454)


<a id="method-capi_8eeb727359cdd77d"></a>
## `mpd_qshiftn`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `n` | `mpd_ssize_t` | Parameter of the source C declaration. |
| `ctx` | `const mpd_context_t *` | Parameter of the source C declaration. |
| `status` | `uint32_t *` | Parameter of the source C declaration. |

```c
void mpd_qshiftn ( mpd_t * result , const mpd_t * a , mpd_ssize_t n , const mpd_context_t * ctx , uint32_t * status )
```

Shift the coefficient by n digits, positive n is a left shift. In the case of a left shift, the result is decapitated to fit the context precision. If you don't want that, use mpd_shiftl().

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\qshiftn(result := input_result; a := input_a; n := input_n; ctx := input_ctx; status := input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:3106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3106) · [mpdecimal.h.in:458](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L458)


<a id="method-capi_4f304f75db6656d5"></a>
## `mpd_qshiftr`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `n` | `mpd_ssize_t` | Parameter of the source C declaration. |
| `status` | `uint32_t *` | Parameter of the source C declaration. |

```c
mpd_uint_t mpd_qshiftr ( mpd_t * result , const mpd_t * a , mpd_ssize_t n , uint32_t * status )
```

Shift the coefficient of the operand to the right, no check for specials. Both operands may be the same pointer. Returns the rounding indicator to be used by mpd_rnd_incr(). If the result length has to be increased, mpd_qcopy() or mpd_qresize() might fail with MPD_Malloc_error. In those cases, MPD_UINT_MAX is returned.

**Native result:** `mpd_uint_t`.

**Call shape:**

```lm2
number\decimal\mpdecimal\qshiftr(result := input_result; a := input_a; n := input_n; status := input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:2622](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L2622) · [mpdecimal.h.in:455](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L455)


<a id="method-capi_749f22bbac3b28ab"></a>
## `mpd_qshiftr_inplace`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `n` | `mpd_ssize_t` | Parameter of the source C declaration. |

```c
mpd_uint_t mpd_qshiftr_inplace ( mpd_t * result , mpd_ssize_t n )
```

Inplace shift of the coefficient to the right, no check for specials. Returns the rounding indicator for mpd_rnd_incr(). The function cannot fail.

**Native result:** `mpd_uint_t`.

**Call shape:**

```lm2
number\decimal\mpdecimal\qshiftr_inplace(result := input_result; n := input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:2587](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L2587) · [mpdecimal.h.in:456](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L456)


<a id="method-capi_f86e399e7488426c"></a>
## `mpd_qsqrt`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `ctx` | `const mpd_context_t *` | Parameter of the source C declaration. |
| `status` | `uint32_t *` | Parameter of the source C declaration. |

```c
void mpd_qsqrt ( mpd_t * result , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\qsqrt(result := input_result; a := input_a; ctx := input_ctx; status := input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:519](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L519)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e163903178c6d215"></a>
## `mpd_qsset_i32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `int32_t` | Parameter of the source C declaration. |
| `ctx` | `const mpd_context_t *` | Parameter of the source C declaration. |
| `status` | `uint32_t *` | Parameter of the source C declaration. |

```c
void mpd_qsset_i32 ( mpd_t * result , int32_t a , const mpd_context_t * ctx , uint32_t * status )
```

quietly set a static decimal from an int32_t

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\qsset_i32(result := input_result; a := input_a; ctx := input_ctx; status := input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:1129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1129) · [mpdecimal.h.in:415](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L415)


<a id="method-capi_13254895d9bdcdab"></a>
## `mpd_qsset_i64`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `int64_t` | Parameter of the source C declaration. |
| `ctx` | `const mpd_context_t *` | Parameter of the source C declaration. |
| `status` | `uint32_t *` | Parameter of the source C declaration. |

```c
void mpd_qsset_i64 ( mpd_t * result , int64_t a , const mpd_context_t * ctx , uint32_t * status )
```

quietly set a static decimal from an int64_t

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\qsset_i64(result := input_result; a := input_a; ctx := input_ctx; status := input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:1146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1146) · [mpdecimal.h.in:667](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L667)


<a id="method-capi_0cebec6b55f2d282"></a>
## `mpd_qsset_ssize`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `mpd_ssize_t` | Parameter of the source C declaration. |
| `ctx` | `const mpd_context_t *` | Parameter of the source C declaration. |
| `status` | `uint32_t *` | Parameter of the source C declaration. |

```c
void mpd_qsset_ssize ( mpd_t * result , mpd_ssize_t a , const mpd_context_t * ctx , uint32_t * status )
```

quietly assign a C integer type to an mpd_t with a static coefficient

quietly set a static decimal from an mpd_ssize_t

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\qsset_ssize(result := input_result; a := input_a; ctx := input_ctx; status := input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:1095](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1095) · [mpdecimal.h.in:413](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L413) · [mpdecimal.h.in:414](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L414)


<a id="method-capi_811b08b4f675a6e2"></a>
## `mpd_qsset_u32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `uint32_t` | Parameter of the source C declaration. |
| `ctx` | `const mpd_context_t *` | Parameter of the source C declaration. |
| `status` | `uint32_t *` | Parameter of the source C declaration. |

```c
void mpd_qsset_u32 ( mpd_t * result , uint32_t a , const mpd_context_t * ctx , uint32_t * status )
```

quietly set a static decimal from a uint32_t

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\qsset_u32(result := input_result; a := input_a; ctx := input_ctx; status := input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:1137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1137) · [mpdecimal.h.in:417](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L417)


<a id="method-capi_e942bb9198ed978d"></a>
## `mpd_qsset_u64`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `uint64_t` | Parameter of the source C declaration. |
| `ctx` | `const mpd_context_t *` | Parameter of the source C declaration. |
| `status` | `uint32_t *` | Parameter of the source C declaration. |

```c
void mpd_qsset_u64 ( mpd_t * result , uint64_t a , const mpd_context_t * ctx , uint32_t * status )
```

quietly set a static decimal from a uint64_t

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\qsset_u64(result := input_result; a := input_a; ctx := input_ctx; status := input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:1154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1154) · [mpdecimal.h.in:668](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L668)


<a id="method-capi_f37720e9e6a0f6bf"></a>
## `mpd_qsset_uint`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `mpd_uint_t` | Parameter of the source C declaration. |
| `ctx` | `const mpd_context_t *` | Parameter of the source C declaration. |
| `status` | `uint32_t *` | Parameter of the source C declaration. |

```c
void mpd_qsset_uint ( mpd_t * result , mpd_uint_t a , const mpd_context_t * ctx , uint32_t * status )
```

quietly set a static decimal from an mpd_uint_t

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\qsset_uint(result := input_result; a := input_a; ctx := input_ctx; status := input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:1120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1120) · [mpdecimal.h.in:416](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L416)


<a id="method-capi_5fc2e21609a0d300"></a>
## `mpd_qsub`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `b` | `const mpd_t *` | Parameter of the source C declaration. |
| `ctx` | `const mpd_context_t *` | Parameter of the source C declaration. |
| `status` | `uint32_t *` | Parameter of the source C declaration. |

```c
void mpd_qsub ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

Subtract b from a.

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\qsub(result := input_result; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:3522](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3522) · [mpdecimal.h.in:493](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L493)


<a id="method-capi_424ad2423d51f09d"></a>
## `mpd_qsub_i32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `b` | `int32_t` | Parameter of the source C declaration. |
| `ctx` | `const mpd_context_t *` | Parameter of the source C declaration. |
| `status` | `uint32_t *` | Parameter of the source C declaration. |

```c
void mpd_qsub_i32 ( mpd_t * result , const mpd_t * a , int32_t b , const mpd_context_t * ctx , uint32_t * status )
```

Subtract int32_t from decimal.

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\qsub_i32(result := input_result; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:3671](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3671) · [mpdecimal.h.in:495](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L495)


<a id="method-capi_bf4435d33ecb474c"></a>
## `mpd_qsub_i64`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `b` | `int64_t` | Parameter of the source C declaration. |
| `ctx` | `const mpd_context_t *` | Parameter of the source C declaration. |
| `status` | `uint32_t *` | Parameter of the source C declaration. |

```c
void mpd_qsub_i64 ( mpd_t * result , const mpd_t * a , int64_t b , const mpd_context_t * ctx , uint32_t * status )
```

Subtract int64_t from decimal.

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\qsub_i64(result := input_result; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:3688](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3688) · [mpdecimal.h.in:524](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L524)


<a id="method-capi_0c89616659ab257a"></a>
## `mpd_qsub_ssize`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `b` | `mpd_ssize_t` | Parameter of the source C declaration. |
| `ctx` | `const mpd_context_t *` | Parameter of the source C declaration. |
| `status` | `uint32_t *` | Parameter of the source C declaration. |

```c
void mpd_qsub_ssize ( mpd_t * result , const mpd_t * a , mpd_ssize_t b , const mpd_context_t * ctx , uint32_t * status )
```

Subtract mpd_ssize_t from decimal.

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\qsub_ssize(result := input_result; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:3581](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3581) · [mpdecimal.h.in:494](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L494)


<a id="method-capi_373a884711400340"></a>
## `mpd_qsub_u32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `b` | `uint32_t` | Parameter of the source C declaration. |
| `ctx` | `const mpd_context_t *` | Parameter of the source C declaration. |
| `status` | `uint32_t *` | Parameter of the source C declaration. |

```c
void mpd_qsub_u32 ( mpd_t * result , const mpd_t * a , uint32_t b , const mpd_context_t * ctx , uint32_t * status )
```

Subtract uint32_t from decimal.

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\qsub_u32(result := input_result; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:3679](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3679) · [mpdecimal.h.in:497](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L497)


<a id="method-capi_4dc04436fb9438c7"></a>
## `mpd_qsub_u64`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `b` | `uint64_t` | Parameter of the source C declaration. |
| `ctx` | `const mpd_context_t *` | Parameter of the source C declaration. |
| `status` | `uint32_t *` | Parameter of the source C declaration. |

```c
void mpd_qsub_u64 ( mpd_t * result , const mpd_t * a , uint64_t b , const mpd_context_t * ctx , uint32_t * status )
```

Subtract uint64_t from decimal.

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\qsub_u64(result := input_result; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:3696](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3696) · [mpdecimal.h.in:525](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L525)


<a id="method-capi_1b5f3e8fdb2876bb"></a>
## `mpd_qsub_uint`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `b` | `mpd_uint_t` | Parameter of the source C declaration. |
| `ctx` | `const mpd_context_t *` | Parameter of the source C declaration. |
| `status` | `uint32_t *` | Parameter of the source C declaration. |

```c
void mpd_qsub_uint ( mpd_t * result , const mpd_t * a , mpd_uint_t b , const mpd_context_t * ctx , uint32_t * status )
```

Subtract mpd_uint_t from decimal.

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\qsub_uint(result := input_result; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:3595](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3595) · [mpdecimal.h.in:496](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L496)


<a id="method-capi_e49e59c223fd51e0"></a>
## `mpd_qtrunc`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `ctx` | `const mpd_context_t *` | Parameter of the source C declaration. |
| `status` | `uint32_t *` | Parameter of the source C declaration. |

```c
void mpd_qtrunc ( mpd_t * result , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\qtrunc(result := input_result; a := input_a; ctx := input_ctx; status := input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:470](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L470)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_416c8d6d5b87b32e"></a>
## `mpd_quantize`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `b` | `const mpd_t *` | Parameter of the source C declaration. |
| `ctx` | `mpd_context_t *` | Parameter of the source C declaration. |

```c
void mpd_quantize ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\quantize(result := input_result; a := input_a; b := input_b; ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:638](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L638)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_cf938dd69d1ba55e"></a>
## `mpd_qxor`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `b` | `const mpd_t *` | Parameter of the source C declaration. |
| `ctx` | `const mpd_context_t *` | Parameter of the source C declaration. |
| `status` | `uint32_t *` | Parameter of the source C declaration. |

```c
void mpd_qxor ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

Logical Xor

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\qxor(result := input_result; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:3187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3187) · [mpdecimal.h.in:450](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L450)


<a id="method-capi_f065b1982630f0cd"></a>
## `mpd_radix`

### Arguments

No arguments.

```c
long mpd_radix ( void )
```

Radix

**Native result:** `long`.

**Call shape:**

```lm2
number\decimal\mpdecimal\radix()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [mpdecimal.c:396](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L396) · [mpdecimal.h.in:719](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L719)


<a id="method-capi_7432ef6918014c08"></a>
## `mpd_realloc`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ptr` | `void *` | Parameter of the source C declaration. |
| `nmemb` | `mpd_size_t` | Parameter of the source C declaration. |
| `size` | `mpd_size_t` | Parameter of the source C declaration. |
| `err` | `uint8_t *` | Parameter of the source C declaration. |

```c
void * mpd_realloc ( void * ptr , mpd_size_t nmemb , mpd_size_t size , uint8_t * err )
```

realloc with overflow checking

**Native result:** `void *`.

**Call shape:**

```lm2
number\decimal\mpdecimal\realloc(ptr := input_ptr; nmemb := input_nmemb; size := input_size; err := input_err)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpalloc.c:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpalloc.c#L107) · [mpdecimal.h.in:782](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L782)


<a id="method-capi_9c6e3b286c77684b"></a>
## `mpd_reduce`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `ctx` | `mpd_context_t *` | Parameter of the source C declaration. |

```c
void mpd_reduce ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\reduce(result := input_result; a := input_a; ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:640](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L640)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_930566aece8b5697"></a>
## `mpd_rem`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `r` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `b` | `const mpd_t *` | Parameter of the source C declaration. |
| `ctx` | `mpd_context_t *` | Parameter of the source C declaration. |

```c
void mpd_rem ( mpd_t * r , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\rem(r := input_r; a := input_a; b := input_b; ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:641](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L641)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e3dfa222a01b0454"></a>
## `mpd_rem_near`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `r` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `b` | `const mpd_t *` | Parameter of the source C declaration. |
| `ctx` | `mpd_context_t *` | Parameter of the source C declaration. |

```c
void mpd_rem_near ( mpd_t * r , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\rem_near(r := input_r; a := input_a; b := input_b; ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:642](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L642)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e46e832305fff667"></a>
## `mpd_rescale`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `exp` | `mpd_ssize_t` | Parameter of the source C declaration. |
| `ctx` | `mpd_context_t *` | Parameter of the source C declaration. |

```c
void mpd_rescale ( mpd_t * result , const mpd_t * a , mpd_ssize_t exp , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\rescale(result := input_result; a := input_a; exp := input_exp; ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:639](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L639)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_01ef105f22ef7c50"></a>
## `mpd_resize`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `nwords` | `mpd_ssize_t` | Parameter of the source C declaration. |
| `ctx` | `mpd_context_t *` | Parameter of the source C declaration. |

```c
int mpd_resize ( mpd_t * result , mpd_ssize_t nwords , mpd_context_t * ctx )
```

**Native result:** `int`.

**Call shape:**

```lm2
number\decimal\mpdecimal\resize(result := input_result; nwords := input_nwords; ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:795](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L795)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_887ddb8c87d29948"></a>
## `mpd_resize_zero`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `nwords` | `mpd_ssize_t` | Parameter of the source C declaration. |
| `ctx` | `mpd_context_t *` | Parameter of the source C declaration. |

```c
int mpd_resize_zero ( mpd_t * result , mpd_ssize_t nwords , mpd_context_t * ctx )
```

**Native result:** `int`.

**Call shape:**

```lm2
number\decimal\mpdecimal\resize_zero(result := input_result; nwords := input_nwords; ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:796](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L796)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c5c5029b23f8741e"></a>
## `mpd_rotate`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `b` | `const mpd_t *` | Parameter of the source C declaration. |
| `ctx` | `mpd_context_t *` | Parameter of the source C declaration. |

```c
void mpd_rotate ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\rotate(result := input_result; a := input_a; b := input_b; ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:590](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L590)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_86352a1681e974ab"></a>
## `mpd_round_to_int`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `ctx` | `mpd_context_t *` | Parameter of the source C declaration. |

```c
void mpd_round_to_int ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\round_to_int(result := input_result; a := input_a; ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:644](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L644)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b9c598e307f2610e"></a>
## `mpd_round_to_intx`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `ctx` | `mpd_context_t *` | Parameter of the source C declaration. |

```c
void mpd_round_to_intx ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\round_to_intx(result := input_result; a := input_a; ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:643](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L643)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_efadacc0e1ed6a0d"></a>
## `mpd_same_quantum`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `b` | `const mpd_t *` | Parameter of the source C declaration. |

```c
int mpd_same_quantum ( const mpd_t * a , const mpd_t * b )
```

**Native result:** `int`.

**Call shape:**

```lm2
number\decimal\mpdecimal\same_quantum(a := input_a; b := input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:451](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L451)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5d7cba2ff2aa429f"></a>
## `mpd_scaleb`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `b` | `const mpd_t *` | Parameter of the source C declaration. |
| `ctx` | `mpd_context_t *` | Parameter of the source C declaration. |

```c
void mpd_scaleb ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\scaleb(result := input_result; a := input_a; b := input_b; ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:591](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L591)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7cdd6d59b4a78de9"></a>
## `mpd_set_const_data`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |

```c
void mpd_set_const_data ( mpd_t * result )
```

Set data to const

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\set_const_data(result := input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:715](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L715) · [mpdecimal.h.in:748](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L748)


<a id="method-capi_696c1de3b48d09ac"></a>
## `mpd_set_dynamic`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |

```c
void mpd_set_dynamic ( mpd_t * result )
```

Set to dynamic

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\set_dynamic(result := input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:678](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L678) · [mpdecimal.h.in:743](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L743)


<a id="method-capi_7fa2e124afca33ec"></a>
## `mpd_set_dynamic_data`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |

```c
void mpd_set_dynamic_data ( mpd_t * result )
```

Set data to dynamic

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\set_dynamic_data(result := input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:692](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L692) · [mpdecimal.h.in:745](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L745)


<a id="method-capi_4a879a9d551a11b3"></a>
## `mpd_set_flags`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `flags` | `uint8_t` | Parameter of the source C declaration. |

```c
void mpd_set_flags ( mpd_t * result , uint8_t flags )
```

Set flags, preserving memory attributes.

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\set_flags(result := input_result; flags := input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:730](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L730) · [mpdecimal.h.in:750](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L750)


<a id="method-capi_06e17d7748be1163"></a>
## `mpd_set_i32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `int32_t` | Parameter of the source C declaration. |
| `ctx` | `mpd_context_t *` | Parameter of the source C declaration. |

```c
void mpd_set_i32 ( mpd_t * result , int32_t a , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\set_i32(result := input_result; a := input_a; ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:565](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L565)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_eb87744862b1323b"></a>
## `mpd_set_i64`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `int64_t` | Parameter of the source C declaration. |
| `ctx` | `mpd_context_t *` | Parameter of the source C declaration. |

```c
void mpd_set_i64 ( mpd_t * result , int64_t a , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\set_i64(result := input_result; a := input_a; ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:569](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L569)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9c9572159f27bf97"></a>
## `mpd_set_infinity`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |

```c
void mpd_set_infinity ( mpd_t * result )
```

Set infinity

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\set_infinity(result := input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:640](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L640) · [mpdecimal.h.in:738](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L738)


<a id="method-capi_fb680819e2214c44"></a>
## `mpd_set_negative`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |

```c
void mpd_set_negative ( mpd_t * result )
```

Set to negative

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\set_negative(result := input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:664](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L664) · [mpdecimal.h.in:741](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L741)


<a id="method-capi_62db07bba1f38cc0"></a>
## `mpd_set_positive`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |

```c
void mpd_set_positive ( mpd_t * result )
```

Set to positive

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\set_positive(result := input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:671](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L671) · [mpdecimal.h.in:742](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L742)


<a id="method-capi_c2f97f04a02f75a1"></a>
## `mpd_set_qnan`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |

```c
void mpd_set_qnan ( mpd_t * result )
```

Set qNaN

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\set_qnan(result := input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:648](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L648) · [mpdecimal.h.in:739](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L739)


<a id="method-capi_845fb43957813535"></a>
## `mpd_set_shared_data`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |

```c
void mpd_set_shared_data ( mpd_t * result )
```

Set data to shared

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\set_shared_data(result := input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:707](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L707) · [mpdecimal.h.in:747](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L747)


<a id="method-capi_bcabcce5036cb73e"></a>
## `mpd_set_sign`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `sign` | `uint8_t` | Parameter of the source C declaration. |

```c
void mpd_set_sign ( mpd_t * result , uint8_t sign )
```

Set sign

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\set_sign(result := input_result; sign := input_sign)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:622](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L622) · [mpdecimal.h.in:735](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L735)


<a id="method-capi_6f0371a9040fc06d"></a>
## `mpd_set_snan`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |

```c
void mpd_set_snan ( mpd_t * result )
```

Set sNaN

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\set_snan(result := input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:656](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L656) · [mpdecimal.h.in:740](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L740)


<a id="method-capi_a209d3fa84fe84a6"></a>
## `mpd_set_ssize`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `mpd_ssize_t` | Parameter of the source C declaration. |
| `ctx` | `mpd_context_t *` | Parameter of the source C declaration. |

```c
void mpd_set_ssize ( mpd_t * result , mpd_ssize_t a , mpd_context_t * ctx )
```

set mpd from signed integer

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\set_ssize(result := input_result; a := input_a; ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpsignal.c:187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L187) · [mpdecimal.h.in:564](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L564)


<a id="method-capi_fe43a77da9c31e6d"></a>
## `mpd_set_static`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |

```c
void mpd_set_static ( mpd_t * result )
```

Set to static

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\set_static(result := input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:685](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L685) · [mpdecimal.h.in:744](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L744)


<a id="method-capi_99cd67865d0c4ad2"></a>
## `mpd_set_static_data`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |

```c
void mpd_set_static_data ( mpd_t * result )
```

Set data to static

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\set_static_data(result := input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:699](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L699) · [mpdecimal.h.in:746](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L746)


<a id="method-capi_eb39b3f1d3245c8c"></a>
## `mpd_set_string`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `s` | `const char *` | Parameter of the source C declaration. |
| `ctx` | `mpd_context_t *` | Parameter of the source C declaration. |

```c
void mpd_set_string ( mpd_t * result , const char * s , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\set_string(result := input_result; s := input_s; ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:558](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L558)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_fa9d843549a2d233"></a>
## `mpd_set_u32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `uint32_t` | Parameter of the source C declaration. |
| `ctx` | `mpd_context_t *` | Parameter of the source C declaration. |

```c
void mpd_set_u32 ( mpd_t * result , uint32_t a , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\set_u32(result := input_result; a := input_a; ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:567](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L567)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ed1508852758315e"></a>
## `mpd_set_u64`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `uint64_t` | Parameter of the source C declaration. |
| `ctx` | `mpd_context_t *` | Parameter of the source C declaration. |

```c
void mpd_set_u64 ( mpd_t * result , uint64_t a , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\set_u64(result := input_result; a := input_a; ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:570](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L570)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c061783771108727"></a>
## `mpd_set_uint`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `mpd_uint_t` | Parameter of the source C declaration. |
| `ctx` | `mpd_context_t *` | Parameter of the source C declaration. |

```c
void mpd_set_uint ( mpd_t * result , mpd_uint_t a , mpd_context_t * ctx )
```

set mpd from unsigned integer

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\set_uint(result := input_result; a := input_a; ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpsignal.c:214](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L214) · [mpdecimal.h.in:566](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L566)


<a id="method-capi_20c51e6173227caf"></a>
## `mpd_setdigits`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |

```c
void mpd_setdigits ( mpd_t * result )
```

set number of decimal digits in the coefficient

Set digits. Assumption: result->len is initialized and > 0.

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\setdigits(result := input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L614) · [mpdecimal.h.in:733](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L733) · [mpdecimal.h.in:734](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L734)


<a id="method-capi_d984798d3580c9d6"></a>
## `mpd_seterror`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `flags` | `uint32_t` | Parameter of the source C declaration. |
| `status` | `uint32_t *` | Parameter of the source C declaration. |

```c
void mpd_seterror ( mpd_t * result , uint32_t flags , uint32_t * status )
```

set to NaN with error flags

Set result of NaN with an error status

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\seterror(result := input_result; flags := input_flags; status := input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:1084](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1084) · [mpdecimal.h.in:393](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L393) · [mpdecimal.h.in:394](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L394)


<a id="method-capi_449b5b3db138e472"></a>
## `mpd_setminalloc`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `n` | `mpd_ssize_t` | Parameter of the source C declaration. |

```c
void mpd_setminalloc ( mpd_ssize_t n )
```

Set guaranteed minimum number of coefficient words. The function may be used once at program start. Setting MPD_MINALLOC to out-of-bounds values is a catastrophic error, so in that case the function exits rather than relying on the user to check a return value.

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\setminalloc(n := input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [context.c:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/context.c#L45) · [mpdecimal.h.in:268](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L268)


<a id="method-capi_73e9658e26b13252"></a>
## `mpd_setspecial`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `sign` | `uint8_t` | Parameter of the source C declaration. |
| `type` | `uint8_t` | Parameter of the source C declaration. |

```c
void mpd_setspecial ( mpd_t * result , uint8_t sign , uint8_t type )
```

set a special with sign and type

Set a special number from a triple

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\setspecial(result := input_result; sign := input_sign; type := input_type)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:1074](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1074) · [mpdecimal.h.in:395](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L395) · [mpdecimal.h.in:396](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L396)


<a id="method-capi_ff500135bebfbb6d"></a>
## `mpd_sh_alloc`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `struct_size` | `mpd_size_t` | Parameter of the source C declaration. |
| `nmemb` | `mpd_size_t` | Parameter of the source C declaration. |
| `size` | `mpd_size_t` | Parameter of the source C declaration. |

```c
void * mpd_sh_alloc ( mpd_size_t struct_size , mpd_size_t nmemb , mpd_size_t size )
```

struct hack malloc with overflow checking

**Native result:** `void *`.

**Call shape:**

```lm2
number\decimal\mpdecimal\sh_alloc(struct_size := input_struct_size; nmemb := input_nmemb; size := input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpalloc.c:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpalloc.c#L129) · [mpdecimal.h.in:783](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L783)


<a id="method-capi_ebbd3b7c86b18cb7"></a>
## `mpd_shift`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `b` | `const mpd_t *` | Parameter of the source C declaration. |
| `ctx` | `mpd_context_t *` | Parameter of the source C declaration. |

```c
void mpd_shift ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\shift(result := input_result; a := input_a; b := input_b; ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:595](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L595)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_73d0eed52429178c"></a>
## `mpd_shiftl`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `n` | `mpd_ssize_t` | Parameter of the source C declaration. |
| `ctx` | `mpd_context_t *` | Parameter of the source C declaration. |

```c
void mpd_shiftl ( mpd_t * result , const mpd_t * a , mpd_ssize_t n , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\shiftl(result := input_result; a := input_a; n := input_n; ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:592](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L592)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_955eea628b7a2a13"></a>
## `mpd_shiftn`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `n` | `mpd_ssize_t` | Parameter of the source C declaration. |
| `ctx` | `mpd_context_t *` | Parameter of the source C declaration. |

```c
void mpd_shiftn ( mpd_t * result , const mpd_t * a , mpd_ssize_t n , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\shiftn(result := input_result; a := input_a; n := input_n; ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:594](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L594)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8af0624450a22123"></a>
## `mpd_shiftr`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `n` | `mpd_ssize_t` | Parameter of the source C declaration. |
| `ctx` | `mpd_context_t *` | Parameter of the source C declaration. |

```c
mpd_uint_t mpd_shiftr ( mpd_t * result , const mpd_t * a , mpd_ssize_t n , mpd_context_t * ctx )
```

**Native result:** `mpd_uint_t`.

**Call shape:**

```lm2
number\decimal\mpdecimal\shiftr(result := input_result; a := input_a; n := input_n; ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:593](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L593)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d34a5e3ddeed4266"></a>
## `mpd_sign`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dec` | `const mpd_t *` | Parameter of the source C declaration. |

```c
uint8_t mpd_sign ( const mpd_t * dec )
```

0 if dec is positive, 1 if dec is negative

**Native result:** `uint8_t`.

**Call shape:**

```lm2
number\decimal\mpdecimal\sign(dec := input_dec)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:382](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L382) · [mpdecimal.h.in:715](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L715) · [mpdecimal.h.in:716](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L716)


<a id="method-capi_6b30829bfd70e2c6"></a>
## `mpd_signcpy`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |

```c
void mpd_signcpy ( mpd_t * result , const mpd_t * a )
```

copy sign from another decimal

Copy sign from another decimal

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\signcpy(result := input_result; a := input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:630](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L630) · [mpdecimal.h.in:736](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L736) · [mpdecimal.h.in:737](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L737)


<a id="method-capi_ec944a3a3d0217e0"></a>
## `mpd_sizeinbase`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `base` | `uint32_t` | Parameter of the source C declaration. |

```c
size_t mpd_sizeinbase ( const mpd_t * a , uint32_t base )
```

Space needed to represent an integer mpd_t in base 'base'.

**Native result:** `size_t`.

**Call shape:**

```lm2
number\decimal\mpdecimal\sizeinbase(a := input_a; base := input_base)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:8223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L8223) · [mpdecimal.h.in:533](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L533)


<a id="method-capi_2f8fb6fa09f49f91"></a>
## `mpd_snprint_flags`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dest` | `char *` | Parameter of the source C declaration. |
| `nmemb` | `int` | Parameter of the source C declaration. |
| `flags` | `uint32_t` | Parameter of the source C declaration. |

```c
int mpd_snprint_flags ( char * dest , int nmemb , uint32_t flags )
```

print conditions to buffer, separated by spaces

**Native result:** `int`.

**Call shape:**

```lm2
number\decimal\mpdecimal\snprint_flags(dest := input_dest; nmemb := input_nmemb; flags := input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [io.c:1476](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/io.c#L1476) · [mpdecimal.h.in:381](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L381)


<a id="method-capi_d37617e3865b5ae4"></a>
## `mpd_sqrt`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `ctx` | `mpd_context_t *` | Parameter of the source C declaration. |

```c
void mpd_sqrt ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\sqrt(result := input_result; a := input_a; ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:648](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L648)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_99e68c4ab8f4d054"></a>
## `mpd_sset_i32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `int32_t` | Parameter of the source C declaration. |
| `ctx` | `mpd_context_t *` | Parameter of the source C declaration. |

```c
void mpd_sset_i32 ( mpd_t * result , int32_t a , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\sset_i32(result := input_result; a := input_a; ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:561](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L561)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_43d6f20a463f848f"></a>
## `mpd_sset_i64`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `int64_t` | Parameter of the source C declaration. |
| `ctx` | `mpd_context_t *` | Parameter of the source C declaration. |

```c
void mpd_sset_i64 ( mpd_t * result , int64_t a , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\sset_i64(result := input_result; a := input_a; ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:669](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L669)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3d124cfe6ed39ab2"></a>
## `mpd_sset_ssize`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `mpd_ssize_t` | Parameter of the source C declaration. |
| `ctx` | `mpd_context_t *` | Parameter of the source C declaration. |

```c
void mpd_sset_ssize ( mpd_t * result , mpd_ssize_t a , mpd_context_t * ctx )
```

set static mpd from signed integer

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\sset_ssize(result := input_result; a := input_a; ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpsignal.c:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L133) · [mpdecimal.h.in:560](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L560)


<a id="method-capi_db361987e08c9cc8"></a>
## `mpd_sset_u32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `uint32_t` | Parameter of the source C declaration. |
| `ctx` | `mpd_context_t *` | Parameter of the source C declaration. |

```c
void mpd_sset_u32 ( mpd_t * result , uint32_t a , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\sset_u32(result := input_result; a := input_a; ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:563](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L563)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_03cd21ef3f5b8a7f"></a>
## `mpd_sset_u64`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `uint64_t` | Parameter of the source C declaration. |
| `ctx` | `mpd_context_t *` | Parameter of the source C declaration. |

```c
void mpd_sset_u64 ( mpd_t * result , uint64_t a , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\sset_u64(result := input_result; a := input_a; ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:670](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L670)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c380eb506f2570ac"></a>
## `mpd_sset_uint`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `mpd_uint_t` | Parameter of the source C declaration. |
| `ctx` | `mpd_context_t *` | Parameter of the source C declaration. |

```c
void mpd_sset_uint ( mpd_t * result , mpd_uint_t a , mpd_context_t * ctx )
```

set static mpd from unsigned integer

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\sset_uint(result := input_result; a := input_a; ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpsignal.c:160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L160) · [mpdecimal.h.in:562](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L562)


<a id="method-capi_17e994e2adea7842"></a>
## `mpd_sub`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `b` | `const mpd_t *` | Parameter of the source C declaration. |
| `ctx` | `mpd_context_t *` | Parameter of the source C declaration. |

```c
void mpd_sub ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\sub(result := input_result; a := input_a; b := input_b; ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:606](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L606)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6c7b4439dea41840"></a>
## `mpd_sub_i32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `b` | `int32_t` | Parameter of the source C declaration. |
| `ctx` | `mpd_context_t *` | Parameter of the source C declaration. |

```c
void mpd_sub_i32 ( mpd_t * result , const mpd_t * a , int32_t b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\sub_i32(result := input_result; a := input_a; b := input_b; ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:608](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L608)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_cf648ea1e37d78bf"></a>
## `mpd_sub_i64`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `b` | `int64_t` | Parameter of the source C declaration. |
| `ctx` | `mpd_context_t *` | Parameter of the source C declaration. |

```c
void mpd_sub_i64 ( mpd_t * result , const mpd_t * a , int64_t b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\sub_i64(result := input_result; a := input_a; b := input_b; ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:653](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L653)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_48eeae7501a0b7f7"></a>
## `mpd_sub_ssize`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `b` | `mpd_ssize_t` | Parameter of the source C declaration. |
| `ctx` | `mpd_context_t *` | Parameter of the source C declaration. |

```c
void mpd_sub_ssize ( mpd_t * result , const mpd_t * a , mpd_ssize_t b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\sub_ssize(result := input_result; a := input_a; b := input_b; ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:607](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L607)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f208c54809865e57"></a>
## `mpd_sub_u32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `b` | `uint32_t` | Parameter of the source C declaration. |
| `ctx` | `mpd_context_t *` | Parameter of the source C declaration. |

```c
void mpd_sub_u32 ( mpd_t * result , const mpd_t * a , uint32_t b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\sub_u32(result := input_result; a := input_a; b := input_b; ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:610](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L610)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_11a7b35a18b2263b"></a>
## `mpd_sub_u64`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `b` | `uint64_t` | Parameter of the source C declaration. |
| `ctx` | `mpd_context_t *` | Parameter of the source C declaration. |

```c
void mpd_sub_u64 ( mpd_t * result , const mpd_t * a , uint64_t b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\sub_u64(result := input_result; a := input_a; b := input_b; ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:654](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L654)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7aedc756f877e822"></a>
## `mpd_sub_uint`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `b` | `mpd_uint_t` | Parameter of the source C declaration. |
| `ctx` | `mpd_context_t *` | Parameter of the source C declaration. |

```c
void mpd_sub_uint ( mpd_t * result , const mpd_t * a , mpd_uint_t b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\sub_uint(result := input_result; a := input_a; b := input_b; ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:609](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L609)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_be3b64fd80f351ac"></a>
## `mpd_to_eng`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dec` | `const mpd_t *` | Parameter of the source C declaration. |
| `fmt` | `int` | Parameter of the source C declaration. |

```c
char * mpd_to_eng ( const mpd_t * dec , int fmt )
```

**Native result:** `char *`.

**Call shape:**

```lm2
number\decimal\mpdecimal\to_eng(dec := input_dec; fmt := input_fmt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:369](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L369)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_27bc65fbb08e2ac4"></a>
## `mpd_to_eng_size`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `res` | `char * *` | Parameter of the source C declaration. |
| `dec` | `const mpd_t *` | Parameter of the source C declaration. |
| `fmt` | `int` | Parameter of the source C declaration. |

```c
mpd_ssize_t mpd_to_eng_size ( char * * res , const mpd_t * dec , int fmt )
```

**Native result:** `mpd_ssize_t`.

**Call shape:**

```lm2
number\decimal\mpdecimal\to_eng_size(res := input_res; dec := input_dec; fmt := input_fmt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:371](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L371)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c66a0b2cee26d33b"></a>
## `mpd_to_sci`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dec` | `const mpd_t *` | Parameter of the source C declaration. |
| `fmt` | `int` | Parameter of the source C declaration. |

```c
char * mpd_to_sci ( const mpd_t * dec , int fmt )
```

output to a string

**Native result:** `char *`.

**Call shape:**

```lm2
number\decimal\mpdecimal\to_sci(dec := input_dec; fmt := input_fmt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:367](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L367) · [mpdecimal.h.in:368](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L368)


<a id="method-capi_bb338f5ca9b58195"></a>
## `mpd_to_sci_size`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `res` | `char * *` | Parameter of the source C declaration. |
| `dec` | `const mpd_t *` | Parameter of the source C declaration. |
| `fmt` | `int` | Parameter of the source C declaration. |

```c
mpd_ssize_t mpd_to_sci_size ( char * * res , const mpd_t * dec , int fmt )
```

**Native result:** `mpd_ssize_t`.

**Call shape:**

```lm2
number\decimal\mpdecimal\to_sci_size(res := input_res; dec := input_dec; fmt := input_fmt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:370](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L370)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d473c0bb2cc674ce"></a>
## `mpd_trail_zeros`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dec` | `const mpd_t *` | Parameter of the source C declaration. |

```c
mpd_ssize_t mpd_trail_zeros ( const mpd_t * dec )
```

Return number of trailing zeros. No errors are possible.

**Native result:** `mpd_ssize_t`.

**Call shape:**

```lm2
number\decimal\mpdecimal\trail_zeros(dec := input_dec)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:925](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L925) · [mpdecimal.h.in:726](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L726)


<a id="method-capi_3dd4a717653dfa48"></a>
## `mpd_trunc`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `ctx` | `mpd_context_t *` | Parameter of the source C declaration. |

```c
void mpd_trunc ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\trunc(result := input_result; a := input_a; ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:645](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L645)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d88161a96035c632"></a>
## `mpd_uint_zero`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dest` | `mpd_uint_t *` | Parameter of the source C declaration. |
| `len` | `mpd_size_t` | Parameter of the source C declaration. |

```c
void mpd_uint_zero ( mpd_uint_t * dest , mpd_size_t len )
```

Fill destination with zeros

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\uint_zero(dest := input_dest; len := input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:450](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L450) · [mpdecimal.h.in:790](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L790)


<a id="method-capi_3f01da1f9709f10c"></a>
## `mpd_validate_lconv`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `spec` | `mpd_spec_t *` | Parameter of the source C declaration. |

```c
int mpd_validate_lconv ( mpd_spec_t * spec )
```

**Native result:** `int`.

**Call shape:**

```lm2
number\decimal\mpdecimal\validate_lconv(spec := input_spec)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L372)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e8ef50354fd09630"></a>
## `mpd_version`

### Arguments

No arguments.

```c
const char * mpd_version ( void )
```

**Native result:** `const char *`.

**Call shape:**

```lm2
number\decimal\mpdecimal\version()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [mpdecimal.h.in:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L76)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d105d3542d797f06"></a>
## `mpd_word_digits`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `word` | `mpd_uint_t` | Parameter of the source C declaration. |

```c
int mpd_word_digits ( mpd_uint_t word )
```

Digits in a word, primarily useful for the most significant word.

**Native result:** `int`.

**Call shape:**

```lm2
number\decimal\mpdecimal\word_digits(word := input_word)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L140) · [mpdecimal.h.in:682](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L682)


<a id="method-capi_89c6527768ba62f2"></a>
## `mpd_xor`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |
| `a` | `const mpd_t *` | Parameter of the source C declaration. |
| `b` | `const mpd_t *` | Parameter of the source C declaration. |
| `ctx` | `mpd_context_t *` | Parameter of the source C declaration. |

```c
void mpd_xor ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\xor(result := input_result; a := input_a; b := input_b; ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.h.in:596](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L596)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_535f4954735a01ca"></a>
## `mpd_zerocoeff`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `mpd_t *` | Parameter of the source C declaration. |

```c
void mpd_zerocoeff ( mpd_t * result )
```

set coefficient to zero or all nines

Set coefficient to zero

**Native result:** `void`.

**Call shape:**

```lm2
number\decimal\mpdecimal\zerocoeff(result := input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpdecimal.c:774](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L774) · [mpdecimal.h.in:397](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L397) · [mpdecimal.h.in:398](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L398)
