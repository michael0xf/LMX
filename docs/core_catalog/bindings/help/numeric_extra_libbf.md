# numeric_extra:libbf — method reference

Pinned source version: `2025-06-03`. License: MIT.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

<a id="method-capi_d2d973366e726240"></a>
## `bf_acos`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@c.bf_t` | — |
| `a` | `c.lmx_numeric_extra_libbf_readonly_bf_t_1dde63b635` | — |
| `prec` | `c.limb_t` | — |
| `flags` | `c.bf_flags_t` | — |

```c
int bf_acos ( bf_t * r , const bf_t * a , limb_t prec , bf_flags_t flags )
```

**Native result:** `int`.

**Call shape [`bf_acos`](../number.lm2#L15200):**

```lm2
number\real\libbf\acos(input_r input_a input_prec input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libbf.h:414](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L414)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_40fbf3b4bdad0bea"></a>
## `bf_add`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@c.bf_t` | — |
| `a` | `c.lmx_numeric_extra_libbf_readonly_bf_t_1dde63b635` | — |
| `b` | `c.lmx_numeric_extra_libbf_readonly_bf_t_1dde63b635` | — |
| `prec` | `c.limb_t` | — |
| `flags` | `c.bf_flags_t` | — |

```c
int bf_add ( bf_t * r , const bf_t * a , const bf_t * b , limb_t prec , bf_flags_t flags )
```

**Native result:** `int`.

**Call shape [`bf_add`](../number.lm2#L15282):**

```lm2
number\real\libbf\add(input_r input_a input_b input_prec input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libbf.h:282](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L282)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_11151dd089183532"></a>
## `bf_add_si`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@c.bf_t` | — |
| `a` | `c.lmx_numeric_extra_libbf_readonly_bf_t_1dde63b635` | — |
| `b1` | `c.int64_t` | — |
| `prec` | `c.limb_t` | — |
| `flags` | `c.bf_flags_t` | — |

```c
int bf_add_si ( bf_t * r , const bf_t * a , int64_t b1 , limb_t prec , bf_flags_t flags )
```

**Native result:** `int`.

**Call shape [`bf_add_si`](../number.lm2#L15362):**

```lm2
number\real\libbf\add_si(input_r input_a input_b1 input_prec input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libbf.h:284](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L284)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4f5d4530d6164277"></a>
## `bf_asin`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@c.bf_t` | — |
| `a` | `c.lmx_numeric_extra_libbf_readonly_bf_t_1dde63b635` | — |
| `prec` | `c.limb_t` | — |
| `flags` | `c.bf_flags_t` | — |

```c
int bf_asin ( bf_t * r , const bf_t * a , limb_t prec , bf_flags_t flags )
```

**Native result:** `int`.

**Call shape [`bf_asin`](../number.lm2#L15208):**

```lm2
number\real\libbf\asin(input_r input_a input_prec input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libbf.h:413](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L413)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_222a546fd2c86a66"></a>
## `bf_atan`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@c.bf_t` | — |
| `a` | `c.lmx_numeric_extra_libbf_readonly_bf_t_1dde63b635` | — |
| `prec` | `c.limb_t` | — |
| `flags` | `c.bf_flags_t` | — |

```c
int bf_atan ( bf_t * r , const bf_t * a , limb_t prec , bf_flags_t flags )
```

**Native result:** `int`.

**Call shape [`bf_atan`](../number.lm2#L15216):**

```lm2
number\real\libbf\atan(input_r input_a input_prec input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libbf.h:410](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L410)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c922f0bed533db98"></a>
## `bf_atan2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@c.bf_t` | — |
| `y` | `c.lmx_numeric_extra_libbf_readonly_bf_t_1dde63b635` | — |
| `x` | `c.lmx_numeric_extra_libbf_readonly_bf_t_1dde63b635` | — |
| `prec` | `c.limb_t` | — |
| `flags` | `c.bf_flags_t` | — |

```c
int bf_atan2 ( bf_t * r , const bf_t * y , const bf_t * x , limb_t prec , bf_flags_t flags )
```

**Native result:** `int`.

**Call shape [`bf_atan2`](../number.lm2#L15344):**

```lm2
number\real\libbf\atan2(input_r input_y input_x input_prec input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libbf.h:411](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L411)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9f888009c89e55f5"></a>
## `bf_atof`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@c.bf_t` | — |
| `str` | `c.lmx_numeric_extra_libbf_readonly_char_1b94855ec6` | — |
| `pnext` | `c.lmx_numeric_extra_libbf_readonly_char_7200dac8ec` | — |
| `radix` | `int` | — |
| `prec` | `c.limb_t` | — |
| `flags` | `c.bf_flags_t` | — |

```c
int bf_atof ( bf_t * a , const char * str , const char * * pnext , int radix , limb_t prec , bf_flags_t flags )
```

return the exponent separately

**Native result:** `int`.

**Call shape [`bf_atof`](../number.lm2#L15427):**

```lm2
number\real\libbf\atof(input_a input_str input_pnext input_radix input_prec input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libbf.h:315](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L315) · [libbf.h:318](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L318)


<a id="method-capi_9b76c8a8c91e5e13"></a>
## `bf_atof2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@c.bf_t` | — |
| `pexponent` | `@c.slimb_t` | — |
| `str` | `c.lmx_numeric_extra_libbf_readonly_char_1b94855ec6` | — |
| `pnext` | `c.lmx_numeric_extra_libbf_readonly_char_7200dac8ec` | — |
| `radix` | `int` | — |
| `prec` | `c.limb_t` | — |
| `flags` | `c.bf_flags_t` | — |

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

**Call shape [`bf_atof2`](../number.lm2#L15560):**

```lm2
number\real\libbf\atof2(input_r input_pexponent input_str input_pnext input_radix input_prec input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libbf.c:3148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L3148) · [libbf.h:320](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L320) · [libbf.h:322](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L322)


<a id="method-capi_1f94194f44ff425d"></a>
## `bf_can_round`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `c.lmx_numeric_extra_libbf_readonly_bf_t_1dde63b635` | — |
| `prec` | `c.slimb_t` | — |
| `rnd_mode` | `c.bf_rnd_t` | — |
| `k` | `c.slimb_t` | — |

```c
int bf_can_round ( const bf_t * a , slimb_t prec , bf_rnd_t rnd_mode , slimb_t k )
```

XXX: check the case where the exponent would be incremented by the rounding

**Native result:** `int`.

**Call shape [`bf_can_round`](../number.lm2#L14680):**

```lm2
number\real\libbf\can_round(input_a input_prec input_rnd_mode input_k)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libbf.c:647](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L647) · [libbf.h:387](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L387)


<a id="method-capi_47bbd9dc90a56774"></a>
## `bf_clear_cache`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `@c.bf_context_t` | — |

```c
void bf_clear_cache ( bf_context_t * s )
```

free memory allocated for the bf cache data

**Native result:** `void`.

**Call shape [`bf_clear_cache`](../number.lm2#L16112):**

```lm2
number\real\libbf\clear_cache(input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libbf.h:197](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L197) · [libbf.h:198](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L198)


<a id="method-capi_da0b7b16007e4fd2"></a>
## `bf_cmp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `c.lmx_numeric_extra_libbf_readonly_bf_t_1dde63b635` | — |
| `b` | `c.lmx_numeric_extra_libbf_readonly_bf_t_1dde63b635` | — |

```c
int bf_cmp ( const bf_t * a , const bf_t * b )
```

Standard floating point comparison: return 2 if one of the operands is NaN (unordered) or -1, 0, 1 depending on the ordering assuming -0 == +0

**Native result:** `int`.

**Call shape [`bf_cmp`](../number.lm2#L14480):**

```lm2
number\real\libbf\cmp(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libbf.c:803](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L803) · [libbf.h:266](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L266)


<a id="method-capi_72d483ccc0f6925a"></a>
## `bf_cmp_eq`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `c.lmx_numeric_extra_libbf_readonly_bf_t_1dde63b635` | — |
| `b` | `c.lmx_numeric_extra_libbf_readonly_bf_t_1dde63b635` | — |

```c
static inline int bf_cmp_eq ( const bf_t * a , const bf_t * b )
```

**Native result:** `int`.

**Call shape [`bf_cmp_eq`](../number.lm2#L14486):**

```lm2
number\real\libbf\cmp_eq(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libbf.h:267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L267)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6e56743d98b2dc2f"></a>
## `bf_cmp_full`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `c.lmx_numeric_extra_libbf_readonly_bf_t_1dde63b635` | — |
| `b` | `c.lmx_numeric_extra_libbf_readonly_bf_t_1dde63b635` | — |

```c
int bf_cmp_full ( const bf_t * a , const bf_t * b )
```

Full order: -0 < 0, NaN == NaN and NaN is larger than all other numbers

**Native result:** `int`.

**Call shape [`bf_cmp_full`](../number.lm2#L14493):**

```lm2
number\real\libbf\cmp_full(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libbf.c:781](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L781) · [libbf.h:265](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L265)


<a id="method-capi_e0ed8d93d89cac66"></a>
## `bf_cmp_le`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `c.lmx_numeric_extra_libbf_readonly_bf_t_1dde63b635` | — |
| `b` | `c.lmx_numeric_extra_libbf_readonly_bf_t_1dde63b635` | — |

```c
static inline int bf_cmp_le ( const bf_t * a , const bf_t * b )
```

**Native result:** `int`.

**Call shape [`bf_cmp_le`](../number.lm2#L14499):**

```lm2
number\real\libbf\cmp_le(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libbf.h:272](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L272)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_18388a5dd92e3c90"></a>
## `bf_cmp_lt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `c.lmx_numeric_extra_libbf_readonly_bf_t_1dde63b635` | — |
| `b` | `c.lmx_numeric_extra_libbf_readonly_bf_t_1dde63b635` | — |

```c
static inline int bf_cmp_lt ( const bf_t * a , const bf_t * b )
```

**Native result:** `int`.

**Call shape [`bf_cmp_lt`](../number.lm2#L14505):**

```lm2
number\real\libbf\cmp_lt(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libbf.h:277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L277)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d932f4d8cc7c673e"></a>
## `bf_cmpu`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `c.lmx_numeric_extra_libbf_readonly_bf_t_1dde63b635` | — |
| `b` | `c.lmx_numeric_extra_libbf_readonly_bf_t_1dde63b635` | — |

```c
int bf_cmpu ( const bf_t * a , const bf_t * b )
```

compare the absolute value of 'a' and 'b'. Return < 0 if a < b, 0 if a = b and > 0 otherwise.

**Native result:** `int`.

**Call shape [`bf_cmpu`](../number.lm2#L14512):**

```lm2
number\real\libbf\cmpu(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libbf.c:754](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L754) · [libbf.h:264](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L264)


<a id="method-capi_276b1f570ec2f057"></a>
## `bf_const_log2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `T` | `@c.bf_t` | — |
| `prec` | `c.limb_t` | — |
| `flags` | `c.bf_flags_t` | — |

```c
int bf_const_log2 ( bf_t * T , limb_t prec , bf_flags_t flags )
```

transcendental functions

**Native result:** `int`.

**Call shape [`bf_const_log2`](../number.lm2#L15054):**

```lm2
number\real\libbf\const_log2(input_T input_prec input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libbf.h:400](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L400) · [libbf.h:401](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L401)


<a id="method-capi_2b78612ef40998b3"></a>
## `bf_const_pi`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `T` | `@c.bf_t` | — |
| `prec` | `c.limb_t` | — |
| `flags` | `c.bf_flags_t` | — |

```c
int bf_const_pi ( bf_t * T , limb_t prec , bf_flags_t flags )
```

**Native result:** `int`.

**Call shape [`bf_const_pi`](../number.lm2#L15061):**

```lm2
number\real\libbf\const_pi(input_T input_prec input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libbf.h:402](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L402)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4ed51b1f7bfdc6a8"></a>
## `bf_context_end`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `@c.bf_context_t` | — |

```c
void bf_context_end ( bf_context_t * s )
```

**Native result:** `void`.

**Call shape [`bf_context_end`](../number.lm2#L16117):**

```lm2
number\real\libbf\context_end(input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libbf.h:196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L196)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6ff60e60e0353b1c"></a>
## `bf_context_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `@c.bf_context_t` | — |
| `realloc_func` | `@c.bf_realloc_func_t` | — |
| `realloc_opaque` | `@` | — |

```c
void bf_context_init ( bf_context_t * s , bf_realloc_func_t * realloc_func , void * realloc_opaque )
```

**Native result:** `void`.

**Call shape [`bf_context_init`](../number.lm2#L14921):**

```lm2
number\real\libbf\context_init(input_s input_realloc_func input_realloc_opaque)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libbf.h:194](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L194)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2c50a2d45866896e"></a>
## `bf_cos`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@c.bf_t` | — |
| `a` | `c.lmx_numeric_extra_libbf_readonly_bf_t_1dde63b635` | — |
| `prec` | `c.limb_t` | — |
| `flags` | `c.bf_flags_t` | — |

```c
int bf_cos ( bf_t * r , const bf_t * a , limb_t prec , bf_flags_t flags )
```

**Native result:** `int`.

**Call shape [`bf_cos`](../number.lm2#L15224):**

```lm2
number\real\libbf\cos(input_r input_a input_prec input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libbf.h:407](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L407)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_487d280ed8a51e14"></a>
## `bf_delete`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@c.bf_t` | — |

```c
static inline void bf_delete ( bf_t * r )
```

**Native result:** `void`.

**Call shape [`bf_delete`](../number.lm2#L16126):**

```lm2
number\real\libbf\delete(input_r)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libbf.h:220](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L220)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b8f10be2d77b158a"></a>
## `bf_div`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@c.bf_t` | — |
| `a` | `c.lmx_numeric_extra_libbf_readonly_bf_t_1dde63b635` | — |
| `b` | `c.lmx_numeric_extra_libbf_readonly_bf_t_1dde63b635` | — |
| `prec` | `c.limb_t` | — |
| `flags` | `c.bf_flags_t` | — |

```c
int bf_div ( bf_t * r , const bf_t * a , const bf_t * b , limb_t prec , bf_flags_t flags )
```

**Native result:** `int`.

**Call shape [`bf_div`](../number.lm2#L15291):**

```lm2
number\real\libbf\div(input_r input_a input_b input_prec input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libbf.h:290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L290)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1035c68376448cbb"></a>
## `bf_divrem`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `q` | `@c.bf_t` | — |
| `r` | `@c.bf_t` | — |
| `a` | `c.lmx_numeric_extra_libbf_readonly_bf_t_1dde63b635` | — |
| `b` | `c.lmx_numeric_extra_libbf_readonly_bf_t_1dde63b635` | — |
| `prec` | `c.limb_t` | — |
| `flags` | `c.bf_flags_t` | — |
| `rnd_mode` | `int` | — |

```c
int bf_divrem ( bf_t * q , bf_t * r , const bf_t * a , const bf_t * b , limb_t prec , bf_flags_t flags , int rnd_mode )
```

division and remainder.

rnd_mode is the rounding mode for the quotient. The additional
rounding mode BF_RND_EUCLIDIAN is supported.

'q' is an integer. 'r' is rounded with prec and flags (prec can be
BF_PREC_INF).

**Native result:** `int`.

**Call shape [`bf_divrem`](../number.lm2#L15537):**

```lm2
number\real\libbf\divrem(input_q input_r input_a input_b input_prec input_flags input_rnd_mode)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libbf.c:1743](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L1743) · [libbf.h:292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L292)


<a id="method-capi_9bf952830b155e9c"></a>
## `bf_exp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@c.bf_t` | — |
| `a` | `c.lmx_numeric_extra_libbf_readonly_bf_t_1dde63b635` | — |
| `prec` | `c.limb_t` | — |
| `flags` | `c.bf_flags_t` | — |

```c
int bf_exp ( bf_t * r , const bf_t * a , limb_t prec , bf_flags_t flags )
```

**Native result:** `int`.

**Call shape [`bf_exp`](../number.lm2#L15232):**

```lm2
number\real\libbf\exp(input_r input_a input_prec input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libbf.h:403](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L403)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a915f313b72729a0"></a>
## `bf_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `@c.bf_context_t` | — |
| `ptr` | `@` | — |

```c
static inline void bf_free ( bf_context_t * s , void * ptr )
```

**Native result:** `void`.

**Call shape [`bf_free`](../number.lm2#L14894):**

```lm2
number\real\libbf\free(input_s input_ptr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libbf.h:211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L211)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0572138ef2b679cb"></a>
## `bf_ftoa`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `plen` | `@size_t` | — |
| `a` | `c.lmx_numeric_extra_libbf_readonly_bf_t_1dde63b635` | — |
| `radix` | `int` | — |
| `prec` | `c.limb_t` | — |
| `flags` | `c.bf_flags_t` | — |

```c
char * bf_ftoa ( size_t * plen , const bf_t * a , int radix , limb_t prec , bf_flags_t flags )
```

return "Infinity" instead of "Inf" and add a "+" for positive exponents

**Native result:** `char *`.

**Call shape [`bf_ftoa`](../number.lm2#L16063):**

```lm2
number\real\libbf\ftoa(input_plen input_a input_radix input_prec input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libbf.h:368](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L368) · [libbf.h:372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L372)


<a id="method-capi_c6f7119684b5d039"></a>
## `bf_get_exp_bits`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `flags` | `c.bf_flags_t` | — |

```c
static inline int bf_get_exp_bits ( bf_flags_t flags )
```

**Native result:** `int`.

**Call shape [`bf_get_exp_bits`](../number.lm2#L14426):**

```lm2
number\real\libbf\get_exp_bits(input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libbf.h:152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L152)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_db382467ffe60684"></a>
## `bf_get_exp_min`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `c.lmx_numeric_extra_libbf_readonly_bf_t_1dde63b635` | — |

```c
slimb_t bf_get_exp_min ( const bf_t * a )
```

Return e such as a=m*2^e with m odd integer. return 0 if a is zero, Infinite or Nan.

**Native result:** `slimb_t`.

**Call shape [`bf_get_exp_min`](../number.lm2#L14448):**

```lm2
number\real\libbf\get_exp_min(input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libbf.c:1637](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L1637) · [libbf.h:303](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L303)


<a id="method-capi_191ddf7f12270312"></a>
## `bf_get_fft_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdpl` | `@int` | — |
| `pnb_mods` | `@int` | — |
| `len` | `c.limb_t` | — |

```c
int bf_get_fft_size ( int * pdpl , int * pnb_mods , limb_t len )
```

**Native result:** `int`.

**Call shape [`bf_get_fft_size`](../number.lm2#L16044):**

```lm2
number\real\libbf\get_fft_size(input_pdpl input_pnb_mods input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libbf.h:385](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L385)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_89460ca5a3853585"></a>
## `bf_get_float64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `c.lmx_numeric_extra_libbf_readonly_bf_t_1dde63b635` | — |
| `pres` | `@double` | — |
| `rnd_mode` | `c.bf_rnd_t` | — |

```c
int bf_get_float64 ( const bf_t * a , double * pres , bf_rnd_t rnd_mode )
```

**Native result:** `int`.

**Call shape [`bf_get_float64`](../number.lm2#L14694):**

```lm2
number\real\libbf\get_float64(input_a input_pres input_rnd_mode)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libbf.h:261](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L261)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b9755024318ed55b"></a>
## `bf_get_int32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pres` | `@int` | — |
| `a` | `c.lmx_numeric_extra_libbf_readonly_bf_t_1dde63b635` | — |
| `flags` | `int` | — |

```c
int bf_get_int32 ( int * pres , const bf_t * a , int flags )
```

modulo 2^n instead of saturation. NaN and infinity return 0

The rounding mode is always BF_RNDZ. Return BF_ST_INVALID_OP if there
is an overflow and 0 otherwise.

**Native result:** `int`.

**Call shape [`bf_get_int32`](../number.lm2#L16016):**

```lm2
number\real\libbf\get_int32(input_pres input_a input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libbf.c:2550](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L2550) · [libbf.h:375](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L375) · [libbf.h:377](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L377)


<a id="method-capi_26de958ce1107171"></a>
## `bf_get_int64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pres` | `@c.int64_t` | — |
| `a` | `c.lmx_numeric_extra_libbf_readonly_bf_t_1dde63b635` | — |
| `flags` | `int` | — |

```c
int bf_get_int64 ( int64_t * pres , const bf_t * a , int flags )
```

The rounding mode is always BF_RNDZ. Return BF_ST_OVERFLOW if there is an overflow and 0 otherwise.

**Native result:** `int`.

**Call shape [`bf_get_int64`](../number.lm2#L15872):**

```lm2
number\real\libbf\get_int64(input_pres input_a input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libbf.c:2594](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L2594) · [libbf.h:378](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L378)


<a id="method-capi_b8dfab4e78b286c6"></a>
## `bf_get_uint64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pres` | `@c.uint64_t` | — |
| `a` | `c.lmx_numeric_extra_libbf_readonly_bf_t_1dde63b635` | — |

```c
int bf_get_uint64 ( uint64_t * pres , const bf_t * a )
```

The rounding mode is always BF_RNDZ. Return BF_ST_INVALID_OP if there is an overflow and 0 otherwise.

**Native result:** `int`.

**Call shape [`bf_get_uint64`](../number.lm2#L15939):**

```lm2
number\real\libbf\get_uint64(input_pres input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libbf.c:2655](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L2655) · [libbf.h:379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L379)


<a id="method-capi_7f930b09ea096b4e"></a>
## `bf_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `@c.bf_context_t` | — |
| `r` | `@c.bf_t` | — |

```c
void bf_init ( bf_context_t * s , bf_t * r )
```

**Native result:** `void`.

**Call shape [`bf_init`](../number.lm2#L14932):**

```lm2
number\real\libbf\init(input_s input_r)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libbf.h:218](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L218)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_858e9215d96658f9"></a>
## `bf_is_finite`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `c.lmx_numeric_extra_libbf_readonly_bf_t_1dde63b635` | — |

```c
static inline int bf_is_finite ( const bf_t * a )
```

**Native result:** `int`.

**Call shape [`bf_is_finite`](../number.lm2#L14457):**

```lm2
number\real\libbf\is_finite(input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libbf.h:234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L234)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b7b6b7def5381422"></a>
## `bf_is_nan`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `c.lmx_numeric_extra_libbf_readonly_bf_t_1dde63b635` | — |

```c
static inline int bf_is_nan ( const bf_t * a )
```

**Native result:** `int`.

**Call shape [`bf_is_nan`](../number.lm2#L14462):**

```lm2
number\real\libbf\is_nan(input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libbf.h:239](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L239)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_68347bd44ec60f0b"></a>
## `bf_is_zero`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `c.lmx_numeric_extra_libbf_readonly_bf_t_1dde63b635` | — |

```c
static inline int bf_is_zero ( const bf_t * a )
```

**Native result:** `int`.

**Call shape [`bf_is_zero`](../number.lm2#L14467):**

```lm2
number\real\libbf\is_zero(input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libbf.h:244](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L244)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_345ed07460974413"></a>
## `bf_isqrt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `c.limb_t` | — |

```c
limb_t bf_isqrt ( limb_t a )
```

return floor(sqrt(a))

**Native result:** `limb_t`.

**Call shape [`bf_isqrt`](../number.lm2#L14437):**

```lm2
number\real\libbf\isqrt(input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libbf.c:1949](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L1949) · [libbf.h:398](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L398)


<a id="method-capi_4d061f477eb79022"></a>
## `bf_log`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@c.bf_t` | — |
| `a` | `c.lmx_numeric_extra_libbf_readonly_bf_t_1dde63b635` | — |
| `prec` | `c.limb_t` | — |
| `flags` | `c.bf_flags_t` | — |

```c
int bf_log ( bf_t * r , const bf_t * a , limb_t prec , bf_flags_t flags )
```

**Native result:** `int`.

**Call shape [`bf_log`](../number.lm2#L15240):**

```lm2
number\real\libbf\log(input_r input_a input_prec input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libbf.h:404](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L404)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6cba8d131c3a6d77"></a>
## `bf_logic_and`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@c.bf_t` | — |
| `a` | `c.lmx_numeric_extra_libbf_readonly_bf_t_1dde63b635` | — |
| `b` | `c.lmx_numeric_extra_libbf_readonly_bf_t_1dde63b635` | — |

```c
int bf_logic_and ( bf_t * r , const bf_t * a , const bf_t * b )
```

'a' and 'b' must be integers. Return 0 or BF_ST_MEM_ERROR.

**Native result:** `int`.

**Call shape [`bf_logic_and`](../number.lm2#L15168):**

```lm2
number\real\libbf\logic_and(input_r input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libbf.c:2439](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L2439) · [libbf.h:306](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L306)


<a id="method-capi_bb593c1ff96d9cfd"></a>
## `bf_logic_or`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@c.bf_t` | — |
| `a` | `c.lmx_numeric_extra_libbf_readonly_bf_t_1dde63b635` | — |
| `b` | `c.lmx_numeric_extra_libbf_readonly_bf_t_1dde63b635` | — |

```c
int bf_logic_or ( bf_t * r , const bf_t * a , const bf_t * b )
```

'a' and 'b' must be integers. Return 0 or BF_ST_MEM_ERROR.

**Native result:** `int`.

**Call shape [`bf_logic_or`](../number.lm2#L15176):**

```lm2
number\real\libbf\logic_or(input_r input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libbf.c:2427](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L2427) · [libbf.h:304](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L304)


<a id="method-capi_a4d27fb2ccb12955"></a>
## `bf_logic_xor`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@c.bf_t` | — |
| `a` | `c.lmx_numeric_extra_libbf_readonly_bf_t_1dde63b635` | — |
| `b` | `c.lmx_numeric_extra_libbf_readonly_bf_t_1dde63b635` | — |

```c
int bf_logic_xor ( bf_t * r , const bf_t * a , const bf_t * b )
```

'a' and 'b' must be integers. Return 0 or BF_ST_MEM_ERROR.

**Native result:** `int`.

**Call shape [`bf_logic_xor`](../number.lm2#L15184):**

```lm2
number\real\libbf\logic_xor(input_r input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libbf.c:2433](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L2433) · [libbf.h:305](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L305)


<a id="method-capi_a9cb5a4804cd5372"></a>
## `bf_malloc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `@c.bf_context_t` | — |
| `size` | `size_t` | — |

```c
static inline void * bf_malloc ( bf_context_t * s , size_t size )
```

'size' must be != 0

**Native result:** `void *`.

**Call shape [`bf_malloc`](../number.lm2#L15013):**

```lm2
number\real\libbf\malloc(input_s input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libbf.h:205](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L205) · [libbf.h:206](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L206)


<a id="method-capi_5f942455c6375ec8"></a>
## `bf_max`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `c.slimb_t` | — |
| `b` | `c.slimb_t` | — |

```c
static inline slimb_t bf_max ( slimb_t a , slimb_t b )
```

**Native result:** `slimb_t`.

**Call shape [`bf_max`](../number.lm2#L14600):**

```lm2
number\real\libbf\max(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libbf.h:178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L178)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_016aac46c700d1ac"></a>
## `bf_memcpy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@c.bf_t` | — |
| `a` | `c.lmx_numeric_extra_libbf_readonly_bf_t_1dde63b635` | — |

```c
static inline void bf_memcpy ( bf_t * r , const bf_t * a )
```

**Native result:** `void`.

**Call shape [`bf_memcpy`](../number.lm2#L15112):**

```lm2
number\real\libbf\memcpy(input_r input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libbf.h:249](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L249)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ceea2093a7c26836"></a>
## `bf_min`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `c.slimb_t` | — |
| `b` | `c.slimb_t` | — |

```c
static inline slimb_t bf_min ( slimb_t a , slimb_t b )
```

**Native result:** `slimb_t`.

**Call shape [`bf_min`](../number.lm2#L14606):**

```lm2
number\real\libbf\min(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libbf.h:186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L186)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_adc5f17dcd68908d"></a>
## `bf_move`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@c.bf_t` | — |
| `a` | `@c.bf_t` | — |

```c
void bf_move ( bf_t * r , bf_t * a )
```

equivalent to bf_set(r, a); bf_delete(a)

**Native result:** `void`.

**Call shape [`bf_move`](../number.lm2#L16147):**

```lm2
number\real\libbf\move(input_r input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libbf.c:317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L317) · [libbf.h:260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L260)


<a id="method-capi_b8b79c72bfa05c6e"></a>
## `bf_mul`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@c.bf_t` | — |
| `a` | `c.lmx_numeric_extra_libbf_readonly_bf_t_1dde63b635` | — |
| `b` | `c.lmx_numeric_extra_libbf_readonly_bf_t_1dde63b635` | — |
| `prec` | `c.limb_t` | — |
| `flags` | `c.bf_flags_t` | — |

```c
int bf_mul ( bf_t * r , const bf_t * a , const bf_t * b , limb_t prec , bf_flags_t flags )
```

**Native result:** `int`.

**Call shape [`bf_mul`](../number.lm2#L15300):**

```lm2
number\real\libbf\mul(input_r input_a input_b input_prec input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libbf.h:285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L285)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_30083e3c852a611f"></a>
## `bf_mul_2exp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@c.bf_t` | — |
| `e` | `c.slimb_t` | — |
| `prec` | `c.limb_t` | — |
| `flags` | `c.bf_flags_t` | — |

```c
int bf_mul_2exp ( bf_t * r , slimb_t e , limb_t prec , bf_flags_t flags )
```

multiply 'r' by 2^e

**Native result:** `int`.

**Call shape [`bf_mul_2exp`](../number.lm2#L15444):**

```lm2
number\real\libbf\mul_2exp(input_r input_e input_prec input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libbf.c:1624](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L1624) · [libbf.h:289](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L289)


<a id="method-capi_20ae7197e6d55e04"></a>
## `bf_mul_log2_radix`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a1` | `c.slimb_t` | — |
| `radix` | `unsigned` | — |
| `is_inv` | `int` | — |
| `is_ceil1` | `int` | — |

```c
slimb_t bf_mul_log2_radix ( slimb_t a1 , unsigned int radix , int is_inv , int is_ceil1 )
```

compute floor(a*b) or ceil(a*b) with b = log2(radix) or b=1/log2(radix). For is_inv = 0, strict accuracy is not guaranteed when radix is not a power of two.

**Native result:** `slimb_t`.

**Call shape [`bf_mul_log2_radix`](../number.lm2#L14779):**

```lm2
number\real\libbf\mul_log2_radix(input_a1 input_radix input_is_inv input_is_ceil1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libbf.c:3331](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L3331) · [libbf.h:388](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L388)


<a id="method-capi_f8d9dbe3a5deb830"></a>
## `bf_mul_pow_radix`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@c.bf_t` | — |
| `T` | `c.lmx_numeric_extra_libbf_readonly_bf_t_1dde63b635` | — |
| `radix` | `c.limb_t` | — |
| `expn` | `c.slimb_t` | — |
| `prec` | `c.limb_t` | — |
| `flags` | `c.bf_flags_t` | — |

```c
int bf_mul_pow_radix ( bf_t * r , const bf_t * T , limb_t radix , slimb_t expn , limb_t prec , bf_flags_t flags )
```

compute and round T * radix^expn.

**Native result:** `int`.

**Call shape [`bf_mul_pow_radix`](../number.lm2#L15153):**

```lm2
number\real\libbf\mul_pow_radix(input_r input_T input_radix input_expn input_prec input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libbf.c:2774](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L2774) · [libbf.h:325](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L325)


<a id="method-capi_1c0a505e70244aa1"></a>
## `bf_mul_si`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@c.bf_t` | — |
| `a` | `c.lmx_numeric_extra_libbf_readonly_bf_t_1dde63b635` | — |
| `b1` | `c.int64_t` | — |
| `prec` | `c.limb_t` | — |
| `flags` | `c.bf_flags_t` | — |

```c
int bf_mul_si ( bf_t * r , const bf_t * a , int64_t b1 , limb_t prec , bf_flags_t flags )
```

**Native result:** `int`.

**Call shape [`bf_mul_si`](../number.lm2#L15371):**

```lm2
number\real\libbf\mul_si(input_r input_a input_b1 input_prec input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libbf.h:287](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L287)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_692e7d836ebc10c9"></a>
## `bf_mul_ui`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@c.bf_t` | — |
| `a` | `c.lmx_numeric_extra_libbf_readonly_bf_t_1dde63b635` | — |
| `b1` | `c.uint64_t` | — |
| `prec` | `c.limb_t` | — |
| `flags` | `c.bf_flags_t` | — |

```c
int bf_mul_ui ( bf_t * r , const bf_t * a , uint64_t b1 , limb_t prec , bf_flags_t flags )
```

**Native result:** `int`.

**Call shape [`bf_mul_ui`](../number.lm2#L15389):**

```lm2
number\real\libbf\mul_ui(input_r input_a input_b1 input_prec input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libbf.h:286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L286)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3757aac35f030522"></a>
## `bf_neg`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@c.bf_t` | — |

```c
static inline void bf_neg ( bf_t * r )
```

**Native result:** `void`.

**Call shape [`bf_neg`](../number.lm2#L16131):**

```lm2
number\real\libbf\neg(input_r)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libbf.h:229](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L229)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_af2ec6c129d47d06"></a>
## `bf_normalize_and_round`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@c.bf_t` | — |
| `prec1` | `c.limb_t` | — |
| `flags` | `c.bf_flags_t` | — |

```c
int bf_normalize_and_round ( bf_t * r , limb_t prec1 , bf_flags_t flags )
```

'r' must be a finite number.

**Native result:** `int`.

**Call shape [`bf_normalize_and_round`](../number.lm2#L15075):**

```lm2
number\real\libbf\normalize_and_round(input_r input_prec1 input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libbf.c:609](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L609) · [libbf.h:386](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L386)


<a id="method-capi_0182f6ab12e9f336"></a>
## `bf_pow`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@c.bf_t` | — |
| `x` | `c.lmx_numeric_extra_libbf_readonly_bf_t_1dde63b635` | — |
| `y` | `c.lmx_numeric_extra_libbf_readonly_bf_t_1dde63b635` | — |
| `prec` | `c.limb_t` | — |
| `flags` | `c.bf_flags_t` | — |

```c
int bf_pow ( bf_t * r , const bf_t * x , const bf_t * y , limb_t prec , bf_flags_t flags )
```

prec = BF_PREC_INF is accepted for x and y integers and y >= 0

**Native result:** `int`.

**Call shape [`bf_pow`](../number.lm2#L15327):**

```lm2
number\real\libbf\pow(input_r input_x input_y input_prec input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libbf.c:4652](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L4652) · [libbf.h:406](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L406)


<a id="method-capi_e0f2b0069ed0f28b"></a>
## `bf_print_str`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `c.lmx_numeric_extra_libbf_readonly_char_1b94855ec6` | — |
| `a` | `c.lmx_numeric_extra_libbf_readonly_bf_t_1dde63b635` | — |

```c
void bf_print_str ( const char * str , const bf_t * a )
```

for debugging

**Native result:** `void`.

**Call shape [`bf_print_str`](../number.lm2#L14706):**

```lm2
number\real\libbf\print_str(input_str input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libbf.c:729](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L729) · [libbf.h:383](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L383)


<a id="method-capi_de97c4bb9a40f8dc"></a>
## `bf_realloc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `@c.bf_context_t` | — |
| `ptr` | `@` | — |
| `size` | `size_t` | — |

```c
static inline void * bf_realloc ( bf_context_t * s , void * ptr , size_t size )
```

**Native result:** `void *`.

**Call shape [`bf_realloc`](../number.lm2#L14908):**

```lm2
number\real\libbf\realloc(input_s input_ptr input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libbf.h:200](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L200)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2f8afe2a7c6198aa"></a>
## `bf_rem`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@c.bf_t` | — |
| `a` | `c.lmx_numeric_extra_libbf_readonly_bf_t_1dde63b635` | — |
| `b` | `c.lmx_numeric_extra_libbf_readonly_bf_t_1dde63b635` | — |
| `prec` | `c.limb_t` | — |
| `flags` | `c.bf_flags_t` | — |
| `rnd_mode` | `int` | — |

```c
int bf_rem ( bf_t * r , const bf_t * a , const bf_t * b , limb_t prec , bf_flags_t flags , int rnd_mode )
```

**Native result:** `int`.

**Call shape [`bf_rem`](../number.lm2#L15132):**

```lm2
number\real\libbf\rem(input_r input_a input_b input_prec input_flags input_rnd_mode)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libbf.h:294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L294)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8a660ec350654cc7"></a>
## `bf_remquo`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pq` | `@c.slimb_t` | — |
| `r` | `@c.bf_t` | — |
| `a` | `c.lmx_numeric_extra_libbf_readonly_bf_t_1dde63b635` | — |
| `b` | `c.lmx_numeric_extra_libbf_readonly_bf_t_1dde63b635` | — |
| `prec` | `c.limb_t` | — |
| `flags` | `c.bf_flags_t` | — |
| `rnd_mode` | `int` | — |

```c
int bf_remquo ( slimb_t * pq , bf_t * r , const bf_t * a , const bf_t * b , limb_t prec , bf_flags_t flags , int rnd_mode )
```

**Native result:** `int`.

**Call shape [`bf_remquo`](../number.lm2#L15926):**

```lm2
number\real\libbf\remquo(input_pq input_r input_a input_b input_prec input_flags input_rnd_mode)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libbf.h:296](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L296)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0817dbcfc406c738"></a>
## `bf_resize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@c.bf_t` | — |
| `len` | `c.limb_t` | — |

```c
int bf_resize ( bf_t * r , limb_t len )
```

return 0 if OK, -1 if alloc error

**Native result:** `int`.

**Call shape [`bf_resize`](../number.lm2#L15039):**

```lm2
number\real\libbf\resize(input_r input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libbf.c:211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L211) · [libbf.h:384](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L384)


<a id="method-capi_75fbac45f1fa7937"></a>
## `bf_rint`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@c.bf_t` | — |
| `rnd_mode` | `int` | — |

```c
int bf_rint ( bf_t * r , int rnd_mode )
```

round to integer with infinite precision

convert to integer (infinite precision)

**Native result:** `int`.

**Call shape [`bf_rint`](../number.lm2#L15498):**

```lm2
number\real\libbf\rint(input_r input_rnd_mode)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libbf.c:2317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L2317) · [libbf.h:298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L298) · [libbf.h:299](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L299)


<a id="method-capi_91408160fff3fef6"></a>
## `bf_round`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@c.bf_t` | — |
| `prec` | `c.limb_t` | — |
| `flags` | `c.bf_flags_t` | — |

```c
int bf_round ( bf_t * r , limb_t prec , bf_flags_t flags )
```

Cannot fail with BF_ST_MEM_ERROR.

**Native result:** `int`.

**Call shape [`bf_round`](../number.lm2#L15089):**

```lm2
number\real\libbf\round(input_r input_prec input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libbf.c:684](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L684) · [libbf.h:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L300)


<a id="method-capi_543d821aaf9341eb"></a>
## `bf_set`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@c.bf_t` | — |
| `a` | `c.lmx_numeric_extra_libbf_readonly_bf_t_1dde63b635` | — |

```c
int bf_set ( bf_t * r , const bf_t * a )
```

return 0 or BF_ST_MEM_ERROR

**Native result:** `int`.

**Call shape [`bf_set`](../number.lm2#L15102):**

```lm2
number\real\libbf\set(input_r input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libbf.c:302](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L302) · [libbf.h:259](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L259)


<a id="method-capi_0ea20f78ba9de14b"></a>
## `bf_set_exp_bits`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | — |

```c
static inline bf_flags_t bf_set_exp_bits ( int n )
```

**Native result:** `bf_flags_t`.

**Call shape [`bf_set_exp_bits`](../number.lm2#L14650):**

```lm2
number\real\libbf\set_exp_bits(input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libbf.h:162](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L162)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0542aec3f2a72265"></a>
## `bf_set_float64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@c.bf_t` | — |
| `d` | `double` | — |

```c
int bf_set_float64 ( bf_t * a , double d )
```

**Native result:** `int`.

**Call shape [`bf_set_float64`](../number.lm2#L15469):**

```lm2
number\real\libbf\set_float64(input_a input_d)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libbf.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L262)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_81af920de0f98e69"></a>
## `bf_set_inf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@c.bf_t` | — |
| `is_neg` | `int` | — |

```c
void bf_set_inf ( bf_t * r , int is_neg )
```

**Native result:** `void`.

**Call shape [`bf_set_inf`](../number.lm2#L15480):**

```lm2
number\real\libbf\set_inf(input_r input_is_neg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libbf.h:258](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L258)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5dc00a71ef0d0230"></a>
## `bf_set_nan`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@c.bf_t` | — |

```c
void bf_set_nan ( bf_t * r )
```

**Native result:** `void`.

**Call shape [`bf_set_nan`](../number.lm2#L16136):**

```lm2
number\real\libbf\set_nan(input_r)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libbf.h:256](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L256)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ebccf2b4e5b03801"></a>
## `bf_set_si`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@c.bf_t` | — |
| `a` | `c.int64_t` | — |

```c
int bf_set_si ( bf_t * r , int64_t a )
```

return 0 or BF_ST_MEM_ERROR

**Native result:** `int`.

**Call shape [`bf_set_si`](../number.lm2#L15026):**

```lm2
number\real\libbf\set_si(input_r input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libbf.c:267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L267) · [libbf.h:255](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L255)


<a id="method-capi_e05ec20c7410f2ac"></a>
## `bf_set_ui`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@c.bf_t` | — |
| `a` | `c.uint64_t` | — |

```c
int bf_set_ui ( bf_t * r , uint64_t a )
```

return 0 or BF_ST_MEM_ERROR

**Native result:** `int`.

**Call shape [`bf_set_ui`](../number.lm2#L15457):**

```lm2
number\real\libbf\set_ui(input_r input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libbf.c:226](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L226) · [libbf.h:254](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L254)


<a id="method-capi_efc90be011d59ffa"></a>
## `bf_set_zero`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@c.bf_t` | — |
| `is_neg` | `int` | — |

```c
void bf_set_zero ( bf_t * r , int is_neg )
```

**Native result:** `void`.

**Call shape [`bf_set_zero`](../number.lm2#L15486):**

```lm2
number\real\libbf\set_zero(input_r input_is_neg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libbf.h:257](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L257)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9bb0678881715dc8"></a>
## `bf_sin`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@c.bf_t` | — |
| `a` | `c.lmx_numeric_extra_libbf_readonly_bf_t_1dde63b635` | — |
| `prec` | `c.limb_t` | — |
| `flags` | `c.bf_flags_t` | — |

```c
int bf_sin ( bf_t * r , const bf_t * a , limb_t prec , bf_flags_t flags )
```

**Native result:** `int`.

**Call shape [`bf_sin`](../number.lm2#L15248):**

```lm2
number\real\libbf\sin(input_r input_a input_prec input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libbf.h:408](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L408)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_44c211ab62339d27"></a>
## `bf_sqrt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@c.bf_t` | — |
| `a` | `c.lmx_numeric_extra_libbf_readonly_bf_t_1dde63b635` | — |
| `prec` | `c.limb_t` | — |
| `flags` | `c.bf_flags_t` | — |

```c
int bf_sqrt ( bf_t * r , const bf_t * a , limb_t prec , bf_flags_t flags )
```

**Native result:** `int`.

**Call shape [`bf_sqrt`](../number.lm2#L15256):**

```lm2
number\real\libbf\sqrt(input_r input_a input_prec input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libbf.h:302](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L302)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_959def0550091688"></a>
## `bf_sqrtrem`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@c.bf_t` | — |
| `rem1` | `@c.bf_t` | — |
| `a` | `c.lmx_numeric_extra_libbf_readonly_bf_t_1dde63b635` | — |

```c
int bf_sqrtrem ( bf_t * r , bf_t * rem1 , const bf_t * a )
```

Integer square root with remainder. 'a' must be an integer. r = floor(sqrt(a)) and rem = a - r^2. BF_ST_INEXACT is set if the result is inexact. 'rem' can be NULL if the remainder is not needed.

**Native result:** `int`.

**Call shape [`bf_sqrtrem`](../number.lm2#L15514):**

```lm2
number\real\libbf\sqrtrem(input_r input_rem1 input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libbf.c:2089](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L2089) · [libbf.h:301](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L301)


<a id="method-capi_a57b85c5788a183e"></a>
## `bf_sub`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@c.bf_t` | — |
| `a` | `c.lmx_numeric_extra_libbf_readonly_bf_t_1dde63b635` | — |
| `b` | `c.lmx_numeric_extra_libbf_readonly_bf_t_1dde63b635` | — |
| `prec` | `c.limb_t` | — |
| `flags` | `c.bf_flags_t` | — |

```c
int bf_sub ( bf_t * r , const bf_t * a , const bf_t * b , limb_t prec , bf_flags_t flags )
```

**Native result:** `int`.

**Call shape [`bf_sub`](../number.lm2#L15309):**

```lm2
number\real\libbf\sub(input_r input_a input_b input_prec input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libbf.h:283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L283)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_09b1affb58faf55d"></a>
## `bf_tan`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@c.bf_t` | — |
| `a` | `c.lmx_numeric_extra_libbf_readonly_bf_t_1dde63b635` | — |
| `prec` | `c.limb_t` | — |
| `flags` | `c.bf_flags_t` | — |

```c
int bf_tan ( bf_t * r , const bf_t * a , limb_t prec , bf_flags_t flags )
```

**Native result:** `int`.

**Call shape [`bf_tan`](../number.lm2#L15264):**

```lm2
number\real\libbf\tan(input_r input_a input_prec input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libbf.h:409](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L409)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b935cc3e8bb22c57"></a>
## `bfdec_add`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@c.bfdec_t` | — |
| `a` | `c.lmx_numeric_extra_libbf_readonly_bfdec_t_f088f3b181` | — |
| `b` | `c.lmx_numeric_extra_libbf_readonly_bfdec_t_f088f3b181` | — |
| `prec` | `c.limb_t` | — |
| `flags` | `c.bf_flags_t` | — |

```c
int bfdec_add ( bfdec_t * r , const bfdec_t * a , const bfdec_t * b , limb_t prec , bf_flags_t flags )
```

**Native result:** `int`.

**Call shape [`bfdec_add`](../number.lm2#L15701):**

```lm2
number\real\libbf\bfdec_add(input_r input_a input_b input_prec input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libbf.h:500](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L500)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4f2f6e001edf7d6d"></a>
## `bfdec_add_si`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@c.bfdec_t` | — |
| `a` | `c.lmx_numeric_extra_libbf_readonly_bfdec_t_f088f3b181` | — |
| `b1` | `c.int64_t` | — |
| `prec` | `c.limb_t` | — |
| `flags` | `c.bf_flags_t` | — |

```c
int bfdec_add_si ( bfdec_t * r , const bfdec_t * a , int64_t b1 , limb_t prec , bf_flags_t flags )
```

**Native result:** `int`.

**Call shape [`bfdec_add_si`](../number.lm2#L15766):**

```lm2
number\real\libbf\bfdec_add_si(input_r input_a input_b1 input_prec input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libbf.h:504](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L504)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0a9fc8a04ca610a5"></a>
## `bfdec_atof`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@c.bfdec_t` | — |
| `str` | `c.lmx_numeric_extra_libbf_readonly_char_1b94855ec6` | — |
| `pnext` | `c.lmx_numeric_extra_libbf_readonly_char_7200dac8ec` | — |
| `prec` | `c.limb_t` | — |
| `flags` | `c.bf_flags_t` | — |

```c
int bfdec_atof ( bfdec_t * r , const char * str , const char * * pnext , limb_t prec , bf_flags_t flags )
```

**Native result:** `int`.

**Call shape [`bfdec_atof`](../number.lm2#L15793):**

```lm2
number\real\libbf\bfdec_atof(input_r input_str input_pnext input_prec input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libbf.h:523](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L523)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_68748a2e4fed1df8"></a>
## `bfdec_cmp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `c.lmx_numeric_extra_libbf_readonly_bfdec_t_f088f3b181` | — |
| `b` | `c.lmx_numeric_extra_libbf_readonly_bfdec_t_f088f3b181` | — |

```c
static inline int bfdec_cmp ( const bfdec_t * a , const bfdec_t * b )
```

**Native result:** `int`.

**Call shape [`bfdec_cmp`](../number.lm2#L14543):**

```lm2
number\real\libbf\bfdec_cmp(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libbf.h:483](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L483)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_daef5b9c45617055"></a>
## `bfdec_cmp_eq`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `c.lmx_numeric_extra_libbf_readonly_bfdec_t_f088f3b181` | — |
| `b` | `c.lmx_numeric_extra_libbf_readonly_bfdec_t_f088f3b181` | — |

```c
static inline int bfdec_cmp_eq ( const bfdec_t * a , const bfdec_t * b )
```

**Native result:** `int`.

**Call shape [`bfdec_cmp_eq`](../number.lm2#L14549):**

```lm2
number\real\libbf\bfdec_cmp_eq(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libbf.h:487](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L487)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c96fa220e2ed13c5"></a>
## `bfdec_cmp_full`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `c.lmx_numeric_extra_libbf_readonly_bfdec_t_f088f3b181` | — |
| `b` | `c.lmx_numeric_extra_libbf_readonly_bfdec_t_f088f3b181` | — |

```c
static inline int bfdec_cmp_full ( const bfdec_t * a , const bfdec_t * b )
```

**Native result:** `int`.

**Call shape [`bfdec_cmp_full`](../number.lm2#L14555):**

```lm2
number\real\libbf\bfdec_cmp_full(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libbf.h:479](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L479)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9ff606d07da55da3"></a>
## `bfdec_cmp_le`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `c.lmx_numeric_extra_libbf_readonly_bfdec_t_f088f3b181` | — |
| `b` | `c.lmx_numeric_extra_libbf_readonly_bfdec_t_f088f3b181` | — |

```c
static inline int bfdec_cmp_le ( const bfdec_t * a , const bfdec_t * b )
```

**Native result:** `int`.

**Call shape [`bfdec_cmp_le`](../number.lm2#L14561):**

```lm2
number\real\libbf\bfdec_cmp_le(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libbf.h:491](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L491)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7c021c27ea610efb"></a>
## `bfdec_cmp_lt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `c.lmx_numeric_extra_libbf_readonly_bfdec_t_f088f3b181` | — |
| `b` | `c.lmx_numeric_extra_libbf_readonly_bfdec_t_f088f3b181` | — |

```c
static inline int bfdec_cmp_lt ( const bfdec_t * a , const bfdec_t * b )
```

**Native result:** `int`.

**Call shape [`bfdec_cmp_lt`](../number.lm2#L14567):**

```lm2
number\real\libbf\bfdec_cmp_lt(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libbf.h:495](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L495)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0eee2c75869d4b56"></a>
## `bfdec_cmpu`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `c.lmx_numeric_extra_libbf_readonly_bfdec_t_f088f3b181` | — |
| `b` | `c.lmx_numeric_extra_libbf_readonly_bfdec_t_f088f3b181` | — |

```c
static inline int bfdec_cmpu ( const bfdec_t * a , const bfdec_t * b )
```

**Native result:** `int`.

**Call shape [`bfdec_cmpu`](../number.lm2#L14573):**

```lm2
number\real\libbf\bfdec_cmpu(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libbf.h:475](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L475)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_cf1e4849947b38bf"></a>
## `bfdec_delete`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@c.bfdec_t` | — |

```c
static inline void bfdec_delete ( bfdec_t * r )
```

**Native result:** `void`.

**Call shape [`bfdec_delete`](../number.lm2#L16156):**

```lm2
number\real\libbf\bfdec_delete(input_r)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libbf.h:422](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L422)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6dd19e96cf628012"></a>
## `bfdec_div`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@c.bfdec_t` | — |
| `a` | `c.lmx_numeric_extra_libbf_readonly_bfdec_t_f088f3b181` | — |
| `b` | `c.lmx_numeric_extra_libbf_readonly_bfdec_t_f088f3b181` | — |
| `prec` | `c.limb_t` | — |
| `flags` | `c.bf_flags_t` | — |

```c
int bfdec_div ( bfdec_t * r , const bfdec_t * a , const bfdec_t * b , limb_t prec , bf_flags_t flags )
```

**Native result:** `int`.

**Call shape [`bfdec_div`](../number.lm2#L15710):**

```lm2
number\real\libbf\bfdec_div(input_r input_a input_b input_prec input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libbf.h:510](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L510)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_edd2de0aa5e8c2c8"></a>
## `bfdec_divrem`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `q` | `@c.bfdec_t` | — |
| `r` | `@c.bfdec_t` | — |
| `a` | `c.lmx_numeric_extra_libbf_readonly_bfdec_t_f088f3b181` | — |
| `b` | `c.lmx_numeric_extra_libbf_readonly_bfdec_t_f088f3b181` | — |
| `prec` | `c.limb_t` | — |
| `flags` | `c.bf_flags_t` | — |
| `rnd_mode` | `int` | — |

```c
int bfdec_divrem ( bfdec_t * q , bfdec_t * r , const bfdec_t * a , const bfdec_t * b , limb_t prec , bf_flags_t flags , int rnd_mode )
```

division and remainder.

rnd_mode is the rounding mode for the quotient. The additional
rounding mode BF_RND_EUCLIDIAN is supported.

'q' is an integer. 'r' is rounded with prec and flags (prec can be
BF_PREC_INF).

**Native result:** `int`.

**Call shape [`bfdec_divrem`](../number.lm2#L15857):**

```lm2
number\real\libbf\bfdec_divrem(input_q input_r input_a input_b input_prec input_flags input_rnd_mode)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libbf.c:6923](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L6923) · [libbf.h:512](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L512)


<a id="method-capi_8cde6e90baae9fd4"></a>
## `bfdec_from_f`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@c.bfdec_t` | — |
| `a` | `c.lmx_numeric_extra_libbf_readonly_bf_t_1dde63b635` | — |
| `prec` | `c.limb_t` | — |
| `flags` | `c.bf_flags_t` | — |

```c
int bfdec_from_f ( bfdec_t * r , const bf_t * a , limb_t prec , bf_flags_t flags )
```

convert a binary float to decimal float.

**Native result:** `int`.

**Call shape [`bfdec_from_f`](../number.lm2#L15630):**

```lm2
number\real\libbf\bfdec_from_f(input_r input_a input_prec input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libbf.c:7242](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L7242) · [libbf.h:526](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L526)


<a id="method-capi_5e8f3d6fcfbc7438"></a>
## `bfdec_ftoa`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `plen` | `@size_t` | — |
| `a` | `c.lmx_numeric_extra_libbf_readonly_bfdec_t_f088f3b181` | — |
| `prec` | `c.limb_t` | — |
| `flags` | `c.bf_flags_t` | — |

```c
char * bfdec_ftoa ( size_t * plen , const bfdec_t * a , limb_t prec , bf_flags_t flags )
```

**Native result:** `char *`.

**Call shape [`bfdec_ftoa`](../number.lm2#L16079):**

```lm2
number\real\libbf\bfdec_ftoa(input_plen input_a input_prec input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libbf.h:522](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L522)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_bbefd6dc01cb1250"></a>
## `bfdec_get_int32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pres` | `@int` | — |
| `a` | `c.lmx_numeric_extra_libbf_readonly_bfdec_t_f088f3b181` | — |

```c
int bfdec_get_int32 ( int * pres , const bfdec_t * a )
```

The rounding mode is always BF_RNDZ. Return BF_ST_OVERFLOW if there is an overflow and 0 otherwise. No memory error is possible.

**Native result:** `int`.

**Call shape [`bfdec_get_int32`](../number.lm2#L16030):**

```lm2
number\real\libbf\bfdec_get_int32(input_pres input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libbf.c:7136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L7136) · [libbf.h:519](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L519)


<a id="method-capi_260405adae2be8c3"></a>
## `bfdec_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `@c.bf_context_t` | — |
| `r` | `@c.bfdec_t` | — |

```c
static inline void bfdec_init ( bf_context_t * s , bfdec_t * r )
```

decimal floating point

**Native result:** `void`.

**Call shape [`bfdec_init`](../number.lm2#L14944):**

```lm2
number\real\libbf\bfdec_init(input_s input_r)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libbf.h:416](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L416) · [libbf.h:418](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L418)


<a id="method-capi_1c24b4caa6fbd56d"></a>
## `bfdec_is_finite`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `c.lmx_numeric_extra_libbf_readonly_bfdec_t_f088f3b181` | — |

```c
static inline int bfdec_is_finite ( const bfdec_t * a )
```

**Native result:** `int`.

**Call shape [`bfdec_is_finite`](../number.lm2#L14522):**

```lm2
number\real\libbf\bfdec_is_finite(input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libbf.h:432](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L432)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_99e98c85bda73cb1"></a>
## `bfdec_is_nan`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `c.lmx_numeric_extra_libbf_readonly_bfdec_t_f088f3b181` | — |

```c
static inline int bfdec_is_nan ( const bfdec_t * a )
```

**Native result:** `int`.

**Call shape [`bfdec_is_nan`](../number.lm2#L14527):**

```lm2
number\real\libbf\bfdec_is_nan(input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libbf.h:437](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L437)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_63cae543134b0467"></a>
## `bfdec_is_zero`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `c.lmx_numeric_extra_libbf_readonly_bfdec_t_f088f3b181` | — |

```c
static inline int bfdec_is_zero ( const bfdec_t * a )
```

**Native result:** `int`.

**Call shape [`bfdec_is_zero`](../number.lm2#L14532):**

```lm2
number\real\libbf\bfdec_is_zero(input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libbf.h:442](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L442)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_cc9862ef86beeb78"></a>
## `bfdec_memcpy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@c.bfdec_t` | — |
| `a` | `c.lmx_numeric_extra_libbf_readonly_bfdec_t_f088f3b181` | — |

```c
static inline void bfdec_memcpy ( bfdec_t * r , const bfdec_t * a )
```

**Native result:** `void`.

**Call shape [`bfdec_memcpy`](../number.lm2#L15652):**

```lm2
number\real\libbf\bfdec_memcpy(input_r input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libbf.h:447](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L447)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_479c50cc8742a857"></a>
## `bfdec_move`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@c.bfdec_t` | — |
| `a` | `@c.bfdec_t` | — |

```c
static inline void bfdec_move ( bfdec_t * r , bfdec_t * a )
```

**Native result:** `void`.

**Call shape [`bfdec_move`](../number.lm2#L16176):**

```lm2
number\real\libbf\bfdec_move(input_r input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libbf.h:471](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L471)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f0bdfa54c8acb96c"></a>
## `bfdec_mul`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@c.bfdec_t` | — |
| `a` | `c.lmx_numeric_extra_libbf_readonly_bfdec_t_f088f3b181` | — |
| `b` | `c.lmx_numeric_extra_libbf_readonly_bfdec_t_f088f3b181` | — |
| `prec` | `c.limb_t` | — |
| `flags` | `c.bf_flags_t` | — |

```c
int bfdec_mul ( bfdec_t * r , const bfdec_t * a , const bfdec_t * b , limb_t prec , bf_flags_t flags )
```

**Native result:** `int`.

**Call shape [`bfdec_mul`](../number.lm2#L15719):**

```lm2
number\real\libbf\bfdec_mul(input_r input_a input_b input_prec input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libbf.h:506](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L506)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8d9f06075530acf5"></a>
## `bfdec_mul_si`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@c.bfdec_t` | — |
| `a` | `c.lmx_numeric_extra_libbf_readonly_bfdec_t_f088f3b181` | — |
| `b1` | `c.int64_t` | — |
| `prec` | `c.limb_t` | — |
| `flags` | `c.bf_flags_t` | — |

```c
int bfdec_mul_si ( bfdec_t * r , const bfdec_t * a , int64_t b1 , limb_t prec , bf_flags_t flags )
```

**Native result:** `int`.

**Call shape [`bfdec_mul_si`](../number.lm2#L15775):**

```lm2
number\real\libbf\bfdec_mul_si(input_r input_a input_b1 input_prec input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libbf.h:508](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L508)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ec0d3338f87c168e"></a>
## `bfdec_neg`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@c.bfdec_t` | — |

```c
static inline void bfdec_neg ( bfdec_t * r )
```

**Native result:** `void`.

**Call shape [`bfdec_neg`](../number.lm2#L16161):**

```lm2
number\real\libbf\bfdec_neg(input_r)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libbf.h:427](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L427)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2b573dc88d5868fd"></a>
## `bfdec_normalize_and_round`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@c.bfdec_t` | — |
| `prec1` | `c.limb_t` | — |
| `flags` | `c.bf_flags_t` | — |

```c
int bfdec_normalize_and_round ( bfdec_t * r , limb_t prec1 , bf_flags_t flags )
```

'r' must be a finite number. Cannot fail with BF_ST_MEM_ERROR.

**Native result:** `int`.

**Call shape [`bfdec_normalize_and_round`](../number.lm2#L15599):**

```lm2
number\real\libbf\bfdec_normalize_and_round(input_r input_prec1 input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libbf.c:6508](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L6508) · [libbf.h:535](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L535)


<a id="method-capi_e451b242b811ff66"></a>
## `bfdec_pow_ui`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@c.bfdec_t` | — |
| `a` | `c.lmx_numeric_extra_libbf_readonly_bfdec_t_f088f3b181` | — |
| `b` | `c.limb_t` | — |

```c
int bfdec_pow_ui ( bfdec_t * r , const bfdec_t * a , limb_t b )
```

power to an integer with infinite precision

**Native result:** `int`.

**Call shape [`bfdec_pow_ui`](../number.lm2#L15667):**

```lm2
number\real\libbf\bfdec_pow_ui(input_r input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libbf.c:7185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L7185) · [libbf.h:520](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L520)


<a id="method-capi_d518c77c391450a3"></a>
## `bfdec_print_str`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `c.lmx_numeric_extra_libbf_readonly_char_1b94855ec6` | — |
| `a` | `c.lmx_numeric_extra_libbf_readonly_bfdec_t_f088f3b181` | — |

```c
void bfdec_print_str ( const char * str , const bfdec_t * a )
```

for debugging

**Native result:** `void`.

**Call shape [`bfdec_print_str`](../number.lm2#L14718):**

```lm2
number\real\libbf\bfdec_print_str(input_str input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libbf.c:6251](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L6251) · [libbf.h:530](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L530)


<a id="method-capi_5db9bb540f23fe41"></a>
## `bfdec_rem`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@c.bfdec_t` | — |
| `a` | `c.lmx_numeric_extra_libbf_readonly_bfdec_t_f088f3b181` | — |
| `b` | `c.lmx_numeric_extra_libbf_readonly_bfdec_t_f088f3b181` | — |
| `prec` | `c.limb_t` | — |
| `flags` | `c.bf_flags_t` | — |
| `rnd_mode` | `int` | — |

```c
int bfdec_rem ( bfdec_t * r , const bfdec_t * a , const bfdec_t * b , limb_t prec , bf_flags_t flags , int rnd_mode )
```

**Native result:** `int`.

**Call shape [`bfdec_rem`](../number.lm2#L15748):**

```lm2
number\real\libbf\bfdec_rem(input_r input_a input_b input_prec input_flags input_rnd_mode)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libbf.h:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L514)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_420dd0ba183f77a4"></a>
## `bfdec_resize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@c.bfdec_t` | — |
| `len` | `c.limb_t` | — |

```c
static inline int bfdec_resize ( bfdec_t * r , limb_t len )
```

**Native result:** `int`.

**Call shape [`bfdec_resize`](../number.lm2#L15584):**

```lm2
number\real\libbf\bfdec_resize(input_r input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libbf.h:531](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L531)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a50ce035e8b8625f"></a>
## `bfdec_rint`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@c.bfdec_t` | — |
| `rnd_mode` | `int` | — |

```c
int bfdec_rint ( bfdec_t * r , int rnd_mode )
```

convert to integer (infinite precision)

**Native result:** `int`.

**Call shape [`bfdec_rint`](../number.lm2#L15834):**

```lm2
number\real\libbf\bfdec_rint(input_r input_rnd_mode)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libbf.c:7048](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L7048) · [libbf.h:516](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L516)


<a id="method-capi_4e67051435674471"></a>
## `bfdec_round`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@c.bfdec_t` | — |
| `prec` | `c.limb_t` | — |
| `flags` | `c.bf_flags_t` | — |

```c
int bfdec_round ( bfdec_t * r , limb_t prec , bf_flags_t flags )
```

Cannot fail with BF_ST_MEM_ERROR.

**Native result:** `int`.

**Call shape [`bfdec_round`](../number.lm2#L15613):**

```lm2
number\real\libbf\bfdec_round(input_r input_prec input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libbf.c:6500](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L6500) · [libbf.h:518](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L518)


<a id="method-capi_3e68d59ab265b450"></a>
## `bfdec_set`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@c.bfdec_t` | — |
| `a` | `c.lmx_numeric_extra_libbf_readonly_bfdec_t_f088f3b181` | — |

```c
static inline int bfdec_set ( bfdec_t * r , const bfdec_t * a )
```

**Native result:** `int`.

**Call shape [`bfdec_set`](../number.lm2#L15642):**

```lm2
number\real\libbf\bfdec_set(input_r input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libbf.h:467](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L467)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d223ca9914128778"></a>
## `bfdec_set_inf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@c.bfdec_t` | — |
| `is_neg` | `int` | — |

```c
static inline void bfdec_set_inf ( bfdec_t * r , int is_neg )
```

**Native result:** `void`.

**Call shape [`bfdec_set_inf`](../number.lm2#L15816):**

```lm2
number\real\libbf\bfdec_set_inf(input_r input_is_neg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libbf.h:463](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L463)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9dac58158323e931"></a>
## `bfdec_set_nan`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@c.bfdec_t` | — |

```c
static inline void bfdec_set_nan ( bfdec_t * r )
```

**Native result:** `void`.

**Call shape [`bfdec_set_nan`](../number.lm2#L16166):**

```lm2
number\real\libbf\bfdec_set_nan(input_r)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libbf.h:455](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L455)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7991ddc3b763cefa"></a>
## `bfdec_set_si`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@c.bfdec_t` | — |
| `a` | `c.int64_t` | — |

```c
int bfdec_set_si ( bfdec_t * r , int64_t a )
```

**Native result:** `int`.

**Call shape [`bfdec_set_si`](../number.lm2#L15572):**

```lm2
number\real\libbf\bfdec_set_si(input_r input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libbf.h:453](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L453)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_cf16cf534f9875f5"></a>
## `bfdec_set_ui`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@c.bfdec_t` | — |
| `a` | `c.uint64_t` | — |

```c
int bfdec_set_ui ( bfdec_t * r , uint64_t a )
```

**Native result:** `int`.

**Call shape [`bfdec_set_ui`](../number.lm2#L15805):**

```lm2
number\real\libbf\bfdec_set_ui(input_r input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libbf.h:452](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L452)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_84db3940ff82e735"></a>
## `bfdec_set_zero`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@c.bfdec_t` | — |
| `is_neg` | `int` | — |

```c
static inline void bfdec_set_zero ( bfdec_t * r , int is_neg )
```

**Native result:** `void`.

**Call shape [`bfdec_set_zero`](../number.lm2#L15822):**

```lm2
number\real\libbf\bfdec_set_zero(input_r input_is_neg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libbf.h:459](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L459)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a9964ff9e4118428"></a>
## `bfdec_sqrt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@c.bfdec_t` | — |
| `a` | `c.lmx_numeric_extra_libbf_readonly_bfdec_t_f088f3b181` | — |
| `prec` | `c.limb_t` | — |
| `flags` | `c.bf_flags_t` | — |

```c
int bfdec_sqrt ( bfdec_t * r , const bfdec_t * a , limb_t prec , bf_flags_t flags )
```

**Native result:** `int`.

**Call shape [`bfdec_sqrt`](../number.lm2#L15683):**

```lm2
number\real\libbf\bfdec_sqrt(input_r input_a input_prec input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libbf.h:517](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L517)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4d2a7af96201d181"></a>
## `bfdec_sub`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@c.bfdec_t` | — |
| `a` | `c.lmx_numeric_extra_libbf_readonly_bfdec_t_f088f3b181` | — |
| `b` | `c.lmx_numeric_extra_libbf_readonly_bfdec_t_f088f3b181` | — |
| `prec` | `c.limb_t` | — |
| `flags` | `c.bf_flags_t` | — |

```c
int bfdec_sub ( bfdec_t * r , const bfdec_t * a , const bfdec_t * b , limb_t prec , bf_flags_t flags )
```

**Native result:** `int`.

**Call shape [`bfdec_sub`](../number.lm2#L15728):**

```lm2
number\real\libbf\bfdec_sub(input_r input_a input_b input_prec input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libbf.h:502](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L502)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4fba6d3872f296b5"></a>
## `bfdec_to_f`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@c.bf_t` | — |
| `a` | `c.lmx_numeric_extra_libbf_readonly_bfdec_t_f088f3b181` | — |
| `prec` | `c.limb_t` | — |
| `flags` | `c.bf_flags_t` | — |

```c
int bfdec_to_f ( bf_t * r , const bfdec_t * a , limb_t prec , bf_flags_t flags )
```

convert a decimal float to binary float.

**Native result:** `int`.

**Call shape [`bfdec_to_f`](../number.lm2#L15406):**

```lm2
number\real\libbf\bfdec_to_f(input_r input_a input_prec input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libbf.c:7216](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L7216) · [libbf.h:525](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L525)


<a id="method-capi_50ad8168b6ceb3ba"></a>
## `clamp_int`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `val` | `int` | — |
| `min_val` | `int` | — |
| `max_val` | `int` | — |

```c
static inline int clamp_int ( int val , int min_val , int max_val )
```

**Native result:** `int`.

**Call shape [`clamp_int`](../number.lm2#L14663):**

```lm2
number\real\libbf\clamp_int(input_val input_min_val input_max_val)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cutils.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L77)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a78e57fb2a55e230"></a>
## `clz32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `unsigned` | — |

```c
static inline int clz32 ( unsigned int a )
```

WARNING: undefined if a = 0

**Native result:** `int`.

**Call shape [`clz32`](../number.lm2#L16187):**

```lm2
number\real\libbf\clz32(input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cutils.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L87) · [cutils.h:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L88)


<a id="method-capi_94c0b73bb37c7b47"></a>
## `clz64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `c.uint64_t` | — |

```c
static inline int clz64 ( uint64_t a )
```

WARNING: undefined if a = 0

**Native result:** `int`.

**Call shape [`clz64`](../number.lm2#L14617):**

```lm2
number\real\libbf\clz64(input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cutils.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L93) · [cutils.h:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L94)


<a id="method-capi_aa932435fa2a5e51"></a>
## `ctz32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `unsigned` | — |

```c
static inline int ctz32 ( unsigned int a )
```

WARNING: undefined if a = 0

**Native result:** `int`.

**Call shape [`ctz32`](../number.lm2#L16193):**

```lm2
number\real\libbf\ctz32(input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cutils.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L99) · [cutils.h:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L100)


<a id="method-capi_94c5bffbfa030b78"></a>
## `ctz64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `c.uint64_t` | — |

```c
static inline int ctz64 ( uint64_t a )
```

WARNING: undefined if a = 0

**Native result:** `int`.

**Call shape [`ctz64`](../number.lm2#L14623):**

```lm2
number\real\libbf\ctz64(input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cutils.h:105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L105) · [cutils.h:106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L106)


<a id="method-capi_daeafcb0e886021c"></a>
## `dbuf_error`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `@c.DynBuf` | — |

```c
static inline BOOL dbuf_error ( DynBuf * s )
```

**Native result:** `BOOL`.

**Call shape [`dbuf_error`](../number.lm2#L16089):**

```lm2
number\real\libbf\dbuf_error(input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cutils.h:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L168)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_24734d37f4d63c22"></a>
## `dbuf_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `@c.DynBuf` | — |

```c
void dbuf_free ( DynBuf * s )
```

**Native result:** `void`.

**Call shape [`dbuf_free`](../number.lm2#L16097):**

```lm2
number\real\libbf\dbuf_free(input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cutils.h:167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L167)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b6e8d4bacefbee34"></a>
## `dbuf_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `@c.DynBuf` | — |

```c
void dbuf_init ( DynBuf * s )
```

**Native result:** `void`.

**Call shape [`dbuf_init`](../number.lm2#L16102):**

```lm2
number\real\libbf\dbuf_init(input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cutils.h:150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L150)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_37d4e8eb69b291fe"></a>
## `dbuf_init2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `@c.DynBuf` | — |
| `opaque` | `@` | — |
| `realloc_func` | `@c.DynBufReallocFunc` | — |

```c
void dbuf_init2 ( DynBuf * s , void * opaque , DynBufReallocFunc * realloc_func )
```

**Native result:** `void`.

**Call shape [`dbuf_init2`](../number.lm2#L14854):**

```lm2
number\real\libbf\dbuf_init2(input_s input_opaque input_realloc_func)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cutils.h:151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L151)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_cc04122f1d3d5c9e"></a>
## `dbuf_printf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `@c.DynBuf` | — |
| `fmt` | `c.lmx_numeric_extra_libbf_readonly_char_1b94855ec6` | — |
| `varargs` | `[]lmx` | — |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

```c
int __attribute__ ( ( format ( printf , 2 , 3 ) ) ) dbuf_printf ( DynBuf * s , const char * fmt , ... )
```

**Native result:** `int )`.

**Call form `dbuf_printf`:** variadic arguments require a finite typed specialization; result: unbalanced C declarator

Source: [cutils.h:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L165)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_db5f88b4de481195"></a>
## `dbuf_put`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `@c.DynBuf` | — |
| `data` | `c.lmx_numeric_extra_libbf_readonly_uint8_t_0f3cfc12db` | — |
| `len` | `size_t` | — |

```c
int dbuf_put ( DynBuf * s , const uint8_t * data , size_t len )
```

**Native result:** `int`.

**Call shape [`dbuf_put`](../number.lm2#L14805):**

```lm2
number\real\libbf\dbuf_put(input_s input_data input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cutils.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L154)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d587c69df2190991"></a>
## `dbuf_put_u16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `@c.DynBuf` | — |
| `val` | `c.uint16_t` | — |

```c
static inline int dbuf_put_u16 ( DynBuf * s , uint16_t val )
```

**Native result:** `int`.

**Call shape [`dbuf_put_u16`](../number.lm2#L14817):**

```lm2
number\real\libbf\dbuf_put_u16(input_s input_val)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cutils.h:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L161)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9d21cf271e0c05b3"></a>
## `dbuf_put_u32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `@c.DynBuf` | — |
| `val` | `c.uint32_t` | — |

```c
static inline int dbuf_put_u32 ( DynBuf * s , uint32_t val )
```

**Native result:** `int`.

**Call shape [`dbuf_put_u32`](../number.lm2#L14829):**

```lm2
number\real\libbf\dbuf_put_u32(input_s input_val)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cutils.h:157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L157)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4db99230635cbedd"></a>
## `dbuf_putc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `@c.DynBuf` | — |
| `c` | `c.uint8_t` | — |

```c
int dbuf_putc ( DynBuf * s , uint8_t c )
```

**Native result:** `int`.

**Call shape [`dbuf_putc`](../number.lm2#L14841):**

```lm2
number\real\libbf\dbuf_putc(input_s input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cutils.h:155](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L155)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f5a681b15b72a573"></a>
## `dbuf_putstr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `@c.DynBuf` | — |
| `str` | `c.lmx_numeric_extra_libbf_readonly_char_1b94855ec6` | — |

```c
int dbuf_putstr ( DynBuf * s , const char * str )
```

**Native result:** `int`.

**Call shape [`dbuf_putstr`](../number.lm2#L14791):**

```lm2
number\real\libbf\dbuf_putstr(input_s input_str)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cutils.h:156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L156)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ba894702a7d1b1cf"></a>
## `dbuf_realloc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `@c.DynBuf` | — |
| `new_size` | `size_t` | — |

```c
int dbuf_realloc ( DynBuf * s , size_t new_size )
```

return < 0 if error

**Native result:** `int`.

**Call shape [`dbuf_realloc`](../number.lm2#L14867):**

```lm2
number\real\libbf\dbuf_realloc(input_s input_new_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cutils.c:160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.c#L160) · [cutils.h:152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L152)


<a id="method-capi_089d2c3ccf35cb00"></a>
## `dbuf_write`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `@c.DynBuf` | — |
| `offset` | `size_t` | — |
| `data` | `c.lmx_numeric_extra_libbf_readonly_uint8_t_0f3cfc12db` | — |
| `len` | `size_t` | — |

```c
int dbuf_write ( DynBuf * s , size_t offset , const uint8_t * data , size_t len )
```

**Native result:** `int`.

**Call shape [`dbuf_write`](../number.lm2#L14883):**

```lm2
number\real\libbf\dbuf_write(input_s input_offset input_data input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cutils.h:153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L153)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b2b9719a77e881b7"></a>
## `get_u16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tab` | `c.lmx_numeric_extra_libbf_readonly_uint8_t_0f3cfc12db` | — |

```c
static inline uint32_t get_u16 ( const uint8_t * tab )
```

**Native result:** `uint32_t`.

**Call shape [`get_u16`](../number.lm2#L14583):**

```lm2
number\real\libbf\get_u16(input_tab)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cutils.h:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L129)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a1bf1a3f0c71b441"></a>
## `get_u32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tab` | `c.lmx_numeric_extra_libbf_readonly_uint8_t_0f3cfc12db` | — |

```c
static inline uint32_t get_u32 ( const uint8_t * tab )
```

**Native result:** `uint32_t`.

**Call shape [`get_u32`](../number.lm2#L14588):**

```lm2
number\real\libbf\get_u32(input_tab)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cutils.h:119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L119)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e2197016912d4fff"></a>
## `max_int`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `int` | — |
| `b` | `int` | — |

```c
static inline int max_int ( int a , int b )
```

**Native result:** `int`.

**Call shape [`max_int`](../number.lm2#L14635):**

```lm2
number\real\libbf\max_int(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cutils.h:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L61)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5b4d32ac5267f622"></a>
## `min_int`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `int` | — |
| `b` | `int` | — |

```c
static inline int min_int ( int a , int b )
```

**Native result:** `int`.

**Call shape [`min_int`](../number.lm2#L14641):**

```lm2
number\real\libbf\min_int(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cutils.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L69)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8312182933c41b88"></a>
## `mp_add`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `res` | `@c.limb_t` | — |
| `op1` | `c.lmx_numeric_extra_libbf_readonly_limb_t_f5d0eb2c8b` | — |
| `op2` | `c.lmx_numeric_extra_libbf_readonly_limb_t_f5d0eb2c8b` | — |
| `n` | `c.limb_t` | — |
| `carry` | `c.limb_t` | — |

```c
limb_t mp_add ( limb_t * res , const limb_t * op1 , const limb_t * op2 , limb_t n , limb_t carry )
```

**Native result:** `limb_t`.

**Call shape [`mp_add`](../number.lm2#L15904):**

```lm2
number\real\libbf\mp_add(input_res input_op1 input_op2 input_n input_carry)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libbf.h:393](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L393)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f6eec8629a9d1111"></a>
## `mp_add_ui`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tab` | `@c.limb_t` | — |
| `b` | `c.limb_t` | — |
| `n` | `size_t` | — |

```c
limb_t mp_add_ui ( limb_t * tab , limb_t b , size_t n )
```

**Native result:** `limb_t`.

**Call shape [`mp_add_ui`](../number.lm2#L15886):**

```lm2
number\real\libbf\mp_add_ui(input_tab input_b input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libbf.h:395](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L395)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_cdfa10d0667a4a68"></a>
## `mp_mul`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `@c.bf_context_t` | — |
| `result` | `@c.limb_t` | — |
| `op1` | `c.lmx_numeric_extra_libbf_readonly_limb_t_f5d0eb2c8b` | — |
| `op1_size` | `c.limb_t` | — |
| `op2` | `c.lmx_numeric_extra_libbf_readonly_limb_t_f5d0eb2c8b` | — |
| `op2_size` | `c.limb_t` | — |

```c
int mp_mul ( bf_context_t * s , limb_t * result , const limb_t * op1 , limb_t op1_size , const limb_t * op2 , limb_t op2_size )
```

XXX: change API so that result can be allocated

**Native result:** `int`.

**Call shape [`mp_mul`](../number.lm2#L14983):**

```lm2
number\real\libbf\mp_mul(input_s input_result input_op1 input_op1_size input_op2 input_op2_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libbf.c:1193](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L1193) · [libbf.h:390](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L390)


<a id="method-capi_5bbfe1a319d1ffab"></a>
## `mp_print_str`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `c.lmx_numeric_extra_libbf_readonly_char_1b94855ec6` | — |
| `tab` | `c.lmx_numeric_extra_libbf_readonly_limb_t_f5d0eb2c8b` | — |
| `n` | `c.limb_t` | — |

```c
void mp_print_str ( const char * str , const limb_t * tab , limb_t n )
```

the following functions are exported for testing only.

**Native result:** `void`.

**Call shape [`mp_print_str`](../number.lm2#L14746):**

```lm2
number\real\libbf\mp_print_str(input_str input_tab input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libbf.h:381](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L381) · [libbf.h:382](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L382)


<a id="method-capi_e648f88c0ca0576a"></a>
## `mp_recip`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `@c.bf_context_t` | — |
| `tabr` | `@c.limb_t` | — |
| `taba` | `c.lmx_numeric_extra_libbf_readonly_limb_t_f5d0eb2c8b` | — |
| `n` | `c.limb_t` | — |

```c
int mp_recip ( bf_context_t * s , limb_t * tabr , const limb_t * taba , limb_t n )
```

compute r=B^(2*n)/a such as a*r < B^(2*n) < a*r + 2 with n >= 1. 'a' has n limbs with a[n-1] >= B/2 and 'r' has n+1 limbs with r[n] = 1.

See Modern Computer Arithmetic by Richard P. Brent and Paul
Zimmermann, algorithm 3.5

**Native result:** `int`.

**Call shape [`mp_recip`](../number.lm2#L14962):**

```lm2
number\real\libbf\mp_recip(input_s input_tabr input_taba input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libbf.c:1362](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L1362) · [libbf.h:397](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L397)


<a id="method-capi_f9f1ec93d6bc034e"></a>
## `mp_sqrtrem`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `@c.bf_context_t` | — |
| `tabs` | `@c.limb_t` | — |
| `taba` | `@c.limb_t` | — |
| `n` | `c.limb_t` | — |

```c
int mp_sqrtrem ( bf_context_t * s , limb_t * tabs , limb_t * taba , limb_t n )
```

Algorithm from the article "Karatsuba Square Root" by Paul Zimmermann and inspirated from its GMP implementation

**Native result:** `int`.

**Call shape [`mp_sqrtrem`](../number.lm2#L15000):**

```lm2
number\real\libbf\mp_sqrtrem(input_s input_tabs input_taba input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libbf.c:2067](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L2067) · [libbf.h:396](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L396)


<a id="method-capi_4700be90f5073a78"></a>
## `pstrcat`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buf` | `@char` | — |
| `buf_size` | `int` | — |
| `s` | `c.lmx_numeric_extra_libbf_readonly_char_1b94855ec6` | — |

```c
char * pstrcat ( char * buf , int buf_size , const char * s )
```

strcat and truncate.

**Native result:** `char *`.

**Call shape [`pstrcat`](../number.lm2#L15989):**

```lm2
number\real\libbf\pstrcat(input_buf input_buf_size input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cutils.c:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.c#L47) · [cutils.h:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L58)


<a id="method-capi_4b70cc672378faa6"></a>
## `pstrcpy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buf` | `@char` | — |
| `buf_size` | `int` | — |
| `str` | `c.lmx_numeric_extra_libbf_readonly_char_1b94855ec6` | — |

```c
void pstrcpy ( char * buf , int buf_size , const char * str )
```

**Native result:** `void`.

**Call shape [`pstrcpy`](../number.lm2#L16001):**

```lm2
number\real\libbf\pstrcpy(input_buf input_buf_size input_str)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cutils.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L57)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1de74354ee1a02fa"></a>
## `put_u16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tab` | `@c.uint8_t` | — |
| `val` | `c.uint16_t` | — |

```c
static inline void put_u16 ( uint8_t * tab , uint16_t val )
```

**Native result:** `void`.

**Call shape [`put_u16`](../number.lm2#L15950):**

```lm2
number\real\libbf\put_u16(input_tab input_val)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cutils.h:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L134)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f06e09c4c96a910f"></a>
## `put_u32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tab` | `@c.uint8_t` | — |
| `val` | `c.uint32_t` | — |

```c
static inline void put_u32 ( uint8_t * tab , uint32_t val )
```

**Native result:** `void`.

**Call shape [`put_u32`](../number.lm2#L15961):**

```lm2
number\real\libbf\put_u32(input_tab input_val)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cutils.h:124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L124)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e4216f6ad082ba4b"></a>
## `strstart`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `c.lmx_numeric_extra_libbf_readonly_char_1b94855ec6` | — |
| `val` | `c.lmx_numeric_extra_libbf_readonly_char_1b94855ec6` | — |
| `ptr` | `c.lmx_numeric_extra_libbf_readonly_char_7200dac8ec` | — |

```c
int strstart ( const char * str , const char * val , const char * * ptr )
```

**Native result:** `int`.

**Call shape [`strstart`](../number.lm2#L14732):**

```lm2
number\real\libbf\strstart(input_str input_val input_ptr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cutils.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L59)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d828f607eb066697"></a>
## `unicode_from_utf8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `c.lmx_numeric_extra_libbf_readonly_uint8_t_0f3cfc12db` | — |
| `max_len` | `int` | — |
| `pp` | `c.lmx_numeric_extra_libbf_readonly_uint8_t_a1f291f149` | — |

```c
int unicode_from_utf8 ( const uint8_t * p , int max_len , const uint8_t * * pp )
```

return -1 if error. *pp is not updated in this case. max_len must be >= 1.

**Native result:** `int`.

**Call shape [`unicode_from_utf8`](../number.lm2#L14761):**

```lm2
number\real\libbf\unicode_from_utf8(input_p input_max_len input_pp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cutils.c:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.c#L102) · [cutils.h:176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L176)


<a id="method-capi_d7e23a9e8940c7b4"></a>
## `unicode_to_utf8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buf` | `@c.uint8_t` | — |
| `c` | `unsigned` | — |

```c
int unicode_to_utf8 ( uint8_t * buf , unsigned int c )
```

Note: at most 21 bits are encoded. At most UTF8_CHAR_LEN_MAX bytes are output.

**Native result:** `int`.

**Call shape [`unicode_to_utf8`](../number.lm2#L15974):**

```lm2
number\real\libbf\unicode_to_utf8(input_buf input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cutils.c:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.c#L73) · [cutils.h:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L175)
