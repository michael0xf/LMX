# bundles_extra:ea_libc — method reference

Pinned source version: `snapshot 6f23cc0848d1`. License: MIT AND BSD-2-Clause AND BSD-3-Clause AND ISC AND TCL.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

<a id="method-capi_611d815c6d5a9e84"></a>
## `lmx_ea_abs`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `value` | `int` | Parameter of the source C declaration. |

```c
int lmx_ea_abs ( int value )
```

**Native result:** `int`.

**LMX example:**

```lm2
math\ea_libc\lmx_ea_abs(-17)
```

Source-grounded example from the component help. Expected result: 17. Execution: NOT_RUN.

**Call shape:**

```lm2
math\ea_libc\lmx_ea_abs(value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L64)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_582f7d6d42446691"></a>
## `lmx_ea_bsearch`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `key` | `const void *` | Parameter of the source C declaration. |
| `base` | `const void *` | Parameter of the source C declaration. |
| `count` | `size_t` | Parameter of the source C declaration. |
| `size` | `size_t` | Parameter of the source C declaration. |
| `compare` | `int ( * ) ( const void * , const void * )` | Parameter of the source C declaration. |

```c
void * lmx_ea_bsearch ( const void * key , const void * base , size_t count , size_t size , int ( * compare ) ( const void * , const void * ) )
```

**Native result:** `void *`.

**Call shape:**

```lm2
seq\ea_libc\lmx_ea_bsearch(key := input_key; base := input_base; count := input_count; size := input_size; compare := input_compare)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L59)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1d19b0ee2943cd26"></a>
## `lmx_ea_calloc`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `count` | `size_t` | Parameter of the source C declaration. |
| `size` | `size_t` | Parameter of the source C declaration. |

```c
void * lmx_ea_calloc ( size_t count , size_t size )
```

**Native result:** `void *`.

**Call shape:**

```lm2
os\memory\ea_libc\lmx_ea_calloc(count := input_count; size := input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L58)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7a9c6b5ec7388ce2"></a>
## `lmx_ea_div`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `int` | Parameter of the source C declaration. |
| `b` | `int` | Parameter of the source C declaration. |

```c
div_t lmx_ea_div ( int a , int b )
```

**Native result:** `div_t`.

**Call shape:**

```lm2
math\ea_libc\lmx_ea_div(a := input_a; b := input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L68)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_81358cc9833f4734"></a>
## `lmx_ea_fabs`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `value` | `double` | Parameter of the source C declaration. |

```c
double lmx_ea_fabs ( double value )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\ea_libc\lmx_ea_fabs(value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:81](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L81)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_deabe52783243778"></a>
## `lmx_ea_fabsf`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `value` | `float` | Parameter of the source C declaration. |

```c
float lmx_ea_fabsf ( float value )
```

**Native result:** `float`.

**Call shape:**

```lm2
math\ea_libc\lmx_ea_fabsf(value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L80)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f11f474f4e7dff2e"></a>
## `lmx_ea_fls`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `value` | `int` | Parameter of the source C declaration. |

```c
int lmx_ea_fls ( int value )
```

**Native result:** `int`.

**Call shape:**

```lm2
math\ea_libc\lmx_ea_fls(value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L77)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2d108501493de904"></a>
## `lmx_ea_flsl`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `value` | `long` | Parameter of the source C declaration. |

```c
int lmx_ea_flsl ( long value )
```

**Native result:** `int`.

**Call shape:**

```lm2
math\ea_libc\lmx_ea_flsl(value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L78)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e92da7a5a91c5453"></a>
## `lmx_ea_flsll`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `value` | `long long` | Parameter of the source C declaration. |

```c
int lmx_ea_flsll ( long long value )
```

**Native result:** `int`.

**Call shape:**

```lm2
math\ea_libc\lmx_ea_flsll(value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L79)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5469bac945ea6632"></a>
## `lmx_ea_heapsort`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `base` | `void *` | Parameter of the source C declaration. |
| `count` | `size_t` | Parameter of the source C declaration. |
| `size` | `size_t` | Parameter of the source C declaration. |
| `compare` | `int ( * ) ( const void * , const void * )` | Parameter of the source C declaration. |

```c
int lmx_ea_heapsort ( void * base , size_t count , size_t size , int ( * compare ) ( const void * , const void * ) )
```

**Native result:** `int`.

**Call shape:**

```lm2
seq\ea_libc\lmx_ea_heapsort(base := input_base; count := input_count; size := input_size; compare := input_compare)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L62)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4c1457398634b472"></a>
## `lmx_ea_heapsort_r`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `base` | `void *` | Parameter of the source C declaration. |
| `count` | `size_t` | Parameter of the source C declaration. |
| `size` | `size_t` | Parameter of the source C declaration. |
| `context` | `void *` | Parameter of the source C declaration. |
| `compare` | `int ( * ) ( void * , const void * , const void * )` | Parameter of the source C declaration. |

```c
int lmx_ea_heapsort_r ( void * base , size_t count , size_t size , void * context , int ( * compare ) ( void * , const void * , const void * ) )
```

**Native result:** `int`.

**Call shape:**

```lm2
seq\ea_libc\lmx_ea_heapsort_r(base := input_base; count := input_count; size := input_size; context := input_context; compare := input_compare)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:63](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L63)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d2948e57fe591eb2"></a>
## `lmx_ea_imaxabs`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `value` | `intmax_t` | Parameter of the source C declaration. |

```c
intmax_t lmx_ea_imaxabs ( intmax_t value )
```

**Native result:** `intmax_t`.

**Call shape:**

```lm2
math\ea_libc\lmx_ea_imaxabs(value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L67)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_23d06dff8a7bf394"></a>
## `lmx_ea_imaxdiv`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `intmax_t` | Parameter of the source C declaration. |
| `b` | `intmax_t` | Parameter of the source C declaration. |

```c
imaxdiv_t lmx_ea_imaxdiv ( intmax_t a , intmax_t b )
```

**Native result:** `imaxdiv_t`.

**Call shape:**

```lm2
math\ea_libc\lmx_ea_imaxdiv(a := input_a; b := input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L71)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e5bc4b24504078cb"></a>
## `lmx_ea_isalnum`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ch` | `int` | Parameter of the source C declaration. |

```c
int lmx_ea_isalnum ( int ch )
```

**Native result:** `int`.

**Call shape:**

```lm2
text\ea_libc\lmx_ea_isalnum(ch := input_ch)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L18)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3b4535afa504ce1c"></a>
## `lmx_ea_isalpha`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ch` | `int` | Parameter of the source C declaration. |

```c
int lmx_ea_isalpha ( int ch )
```

**Native result:** `int`.

**Call shape:**

```lm2
text\ea_libc\lmx_ea_isalpha(ch := input_ch)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L19)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_cd2e82028847f303"></a>
## `lmx_ea_isascii`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ch` | `int` | Parameter of the source C declaration. |

```c
int lmx_ea_isascii ( int ch )
```

**Native result:** `int`.

**Call shape:**

```lm2
text\ea_libc\lmx_ea_isascii(ch := input_ch)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L20)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_387a25d37a5c0768"></a>
## `lmx_ea_isblank`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ch` | `int` | Parameter of the source C declaration. |

```c
int lmx_ea_isblank ( int ch )
```

**Native result:** `int`.

**Call shape:**

```lm2
text\ea_libc\lmx_ea_isblank(ch := input_ch)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L21)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_68c5efc446c2355c"></a>
## `lmx_ea_iscntrl`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ch` | `int` | Parameter of the source C declaration. |

```c
int lmx_ea_iscntrl ( int ch )
```

**Native result:** `int`.

**Call shape:**

```lm2
text\ea_libc\lmx_ea_iscntrl(ch := input_ch)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L22)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9a2aed75c5c48fc4"></a>
## `lmx_ea_isdigit`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ch` | `int` | Parameter of the source C declaration. |

```c
int lmx_ea_isdigit ( int ch )
```

**Native result:** `int`.

**Call shape:**

```lm2
text\ea_libc\lmx_ea_isdigit(ch := input_ch)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L23)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_88d2a49b6601dc3d"></a>
## `lmx_ea_isgraph`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ch` | `int` | Parameter of the source C declaration. |

```c
int lmx_ea_isgraph ( int ch )
```

**Native result:** `int`.

**Call shape:**

```lm2
text\ea_libc\lmx_ea_isgraph(ch := input_ch)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L24)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_dae5ed49158f2718"></a>
## `lmx_ea_islower`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ch` | `int` | Parameter of the source C declaration. |

```c
int lmx_ea_islower ( int ch )
```

**Native result:** `int`.

**Call shape:**

```lm2
text\ea_libc\lmx_ea_islower(ch := input_ch)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L25)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_444249b92f83877b"></a>
## `lmx_ea_isprint`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ch` | `int` | Parameter of the source C declaration. |

```c
int lmx_ea_isprint ( int ch )
```

**Native result:** `int`.

**Call shape:**

```lm2
text\ea_libc\lmx_ea_isprint(ch := input_ch)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L26)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4837bc69ae28d6db"></a>
## `lmx_ea_ispunct`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ch` | `int` | Parameter of the source C declaration. |

```c
int lmx_ea_ispunct ( int ch )
```

**Native result:** `int`.

**Call shape:**

```lm2
text\ea_libc\lmx_ea_ispunct(ch := input_ch)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L27)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_70b7e7aaec43040c"></a>
## `lmx_ea_isspace`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ch` | `int` | Parameter of the source C declaration. |

```c
int lmx_ea_isspace ( int ch )
```

**Native result:** `int`.

**Call shape:**

```lm2
text\ea_libc\lmx_ea_isspace(ch := input_ch)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L28)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c06fee2119988cf1"></a>
## `lmx_ea_isupper`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ch` | `int` | Parameter of the source C declaration. |

```c
int lmx_ea_isupper ( int ch )
```

**Native result:** `int`.

**Call shape:**

```lm2
text\ea_libc\lmx_ea_isupper(ch := input_ch)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L29)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6eeefe0602ba068d"></a>
## `lmx_ea_iswalnum`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `codepoint` | `lmx_ea_wint_t` | Parameter of the source C declaration. |

```c
int lmx_ea_iswalnum ( lmx_ea_wint_t codepoint )
```

**Native result:** `int`.

**Call shape:**

```lm2
text\unicode\ea_libc\lmx_ea_iswalnum(codepoint := input_codepoint)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L82)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_948646d5de508299"></a>
## `lmx_ea_iswalpha`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `codepoint` | `lmx_ea_wint_t` | Parameter of the source C declaration. |

```c
int lmx_ea_iswalpha ( lmx_ea_wint_t codepoint )
```

**Native result:** `int`.

**Call shape:**

```lm2
text\unicode\ea_libc\lmx_ea_iswalpha(codepoint := input_codepoint)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L83)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6962c9adda983a8a"></a>
## `lmx_ea_iswblank`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `codepoint` | `lmx_ea_wint_t` | Parameter of the source C declaration. |

```c
int lmx_ea_iswblank ( lmx_ea_wint_t codepoint )
```

**Native result:** `int`.

**Call shape:**

```lm2
text\unicode\ea_libc\lmx_ea_iswblank(codepoint := input_codepoint)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L84)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4c4d278fdc6084fe"></a>
## `lmx_ea_iswcntrl`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `codepoint` | `lmx_ea_wint_t` | Parameter of the source C declaration. |

```c
int lmx_ea_iswcntrl ( lmx_ea_wint_t codepoint )
```

**Native result:** `int`.

**Call shape:**

```lm2
text\unicode\ea_libc\lmx_ea_iswcntrl(codepoint := input_codepoint)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L85)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_925fe7e90e803d0c"></a>
## `lmx_ea_iswdigit`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `codepoint` | `lmx_ea_wint_t` | Parameter of the source C declaration. |

```c
int lmx_ea_iswdigit ( lmx_ea_wint_t codepoint )
```

**Native result:** `int`.

**Call shape:**

```lm2
text\unicode\ea_libc\lmx_ea_iswdigit(codepoint := input_codepoint)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L86)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2807173db2507c60"></a>
## `lmx_ea_iswgraph`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `codepoint` | `lmx_ea_wint_t` | Parameter of the source C declaration. |

```c
int lmx_ea_iswgraph ( lmx_ea_wint_t codepoint )
```

**Native result:** `int`.

**Call shape:**

```lm2
text\unicode\ea_libc\lmx_ea_iswgraph(codepoint := input_codepoint)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L87)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6d928da308b2070e"></a>
## `lmx_ea_iswlower`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `codepoint` | `lmx_ea_wint_t` | Parameter of the source C declaration. |

```c
int lmx_ea_iswlower ( lmx_ea_wint_t codepoint )
```

**Native result:** `int`.

**Call shape:**

```lm2
text\unicode\ea_libc\lmx_ea_iswlower(codepoint := input_codepoint)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L88)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1829053fbb0edc07"></a>
## `lmx_ea_iswprint`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `codepoint` | `lmx_ea_wint_t` | Parameter of the source C declaration. |

```c
int lmx_ea_iswprint ( lmx_ea_wint_t codepoint )
```

**Native result:** `int`.

**Call shape:**

```lm2
text\unicode\ea_libc\lmx_ea_iswprint(codepoint := input_codepoint)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L89)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_324696f2076e537b"></a>
## `lmx_ea_iswpunct`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `codepoint` | `lmx_ea_wint_t` | Parameter of the source C declaration. |

```c
int lmx_ea_iswpunct ( lmx_ea_wint_t codepoint )
```

**Native result:** `int`.

**Call shape:**

```lm2
text\unicode\ea_libc\lmx_ea_iswpunct(codepoint := input_codepoint)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L90)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c343c25b57e928b5"></a>
## `lmx_ea_iswspace`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `codepoint` | `lmx_ea_wint_t` | Parameter of the source C declaration. |

```c
int lmx_ea_iswspace ( lmx_ea_wint_t codepoint )
```

**Native result:** `int`.

**Call shape:**

```lm2
text\unicode\ea_libc\lmx_ea_iswspace(codepoint := input_codepoint)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L91)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_882686ad9b257eb6"></a>
## `lmx_ea_iswupper`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `codepoint` | `lmx_ea_wint_t` | Parameter of the source C declaration. |

```c
int lmx_ea_iswupper ( lmx_ea_wint_t codepoint )
```

**Native result:** `int`.

**Call shape:**

```lm2
text\unicode\ea_libc\lmx_ea_iswupper(codepoint := input_codepoint)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L92)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ba7b1015a91ce359"></a>
## `lmx_ea_iswxdigit`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `codepoint` | `lmx_ea_wint_t` | Parameter of the source C declaration. |

```c
int lmx_ea_iswxdigit ( lmx_ea_wint_t codepoint )
```

**Native result:** `int`.

**Call shape:**

```lm2
text\unicode\ea_libc\lmx_ea_iswxdigit(codepoint := input_codepoint)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L93)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a0ad1e46f99deb5a"></a>
## `lmx_ea_isxdigit`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ch` | `int` | Parameter of the source C declaration. |

```c
int lmx_ea_isxdigit ( int ch )
```

**Native result:** `int`.

**Call shape:**

```lm2
text\ea_libc\lmx_ea_isxdigit(ch := input_ch)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L30)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b72175bf5ca4bcf3"></a>
## `lmx_ea_labs`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `value` | `long` | Parameter of the source C declaration. |

```c
long lmx_ea_labs ( long value )
```

**Native result:** `long`.

**Call shape:**

```lm2
math\ea_libc\lmx_ea_labs(value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L65)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5988ffbe970a835a"></a>
## `lmx_ea_ldiv`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `long` | Parameter of the source C declaration. |
| `b` | `long` | Parameter of the source C declaration. |

```c
ldiv_t lmx_ea_ldiv ( long a , long b )
```

**Native result:** `ldiv_t`.

**Call shape:**

```lm2
math\ea_libc\lmx_ea_ldiv(a := input_a; b := input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L69)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_50165eb495cd789e"></a>
## `lmx_ea_llabs`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `value` | `long long` | Parameter of the source C declaration. |

```c
long long lmx_ea_llabs ( long long value )
```

**Native result:** `long long`.

**Call shape:**

```lm2
math\ea_libc\lmx_ea_llabs(value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L66)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8d958d9728488890"></a>
## `lmx_ea_lldiv`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `long long` | Parameter of the source C declaration. |
| `b` | `long long` | Parameter of the source C declaration. |

```c
lldiv_t lmx_ea_lldiv ( long long a , long long b )
```

**Native result:** `lldiv_t`.

**Call shape:**

```lm2
math\ea_libc\lmx_ea_lldiv(a := input_a; b := input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L70)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3b3ba37911e6f72b"></a>
## `lmx_ea_memchr`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `src` | `const void *` | Parameter of the source C declaration. |
| `value` | `int` | Parameter of the source C declaration. |
| `n` | `size_t` | Parameter of the source C declaration. |

```c
void * lmx_ea_memchr ( const void * src , int value , size_t n )
```

**Native result:** `void *`.

**Call shape:**

```lm2
os\memory\ea_libc\lmx_ea_memchr(src := input_src; value := input_value; n := input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L38)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e3d3c92578b9a147"></a>
## `lmx_ea_memcmp`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const void *` | Parameter of the source C declaration. |
| `b` | `const void *` | Parameter of the source C declaration. |
| `n` | `size_t` | Parameter of the source C declaration. |

```c
int lmx_ea_memcmp ( const void * a , const void * b , size_t n )
```

**Native result:** `int`.

**Call shape:**

```lm2
os\memory\ea_libc\lmx_ea_memcmp(a := input_a; b := input_b; n := input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L37)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_195a6386dbe920a8"></a>
## `lmx_ea_memcpy`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dst` | `void *` | Parameter of the source C declaration. |
| `src` | `const void *` | Parameter of the source C declaration. |
| `n` | `size_t` | Parameter of the source C declaration. |

```c
void * lmx_ea_memcpy ( void * dst , const void * src , size_t n )
```

**Native result:** `void *`.

**Call shape:**

```lm2
os\memory\ea_libc\lmx_ea_memcpy(dst := input_dst; src := input_src; n := input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L34)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7d3aad6999a6938d"></a>
## `lmx_ea_memmem`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `hay` | `const void *` | Parameter of the source C declaration. |
| `hay_n` | `size_t` | Parameter of the source C declaration. |
| `needle` | `const void *` | Parameter of the source C declaration. |
| `needle_n` | `size_t` | Parameter of the source C declaration. |

```c
void * lmx_ea_memmem ( const void * hay , size_t hay_n , const void * needle , size_t needle_n )
```

**Native result:** `void *`.

**Call shape:**

```lm2
os\memory\ea_libc\lmx_ea_memmem(hay := input_hay; hay_n := input_hay_n; needle := input_needle; needle_n := input_needle_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L40)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a801a34c83a6bb99"></a>
## `lmx_ea_memmove`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dst` | `void *` | Parameter of the source C declaration. |
| `src` | `const void *` | Parameter of the source C declaration. |
| `n` | `size_t` | Parameter of the source C declaration. |

```c
void * lmx_ea_memmove ( void * dst , const void * src , size_t n )
```

**Native result:** `void *`.

**Call shape:**

```lm2
os\memory\ea_libc\lmx_ea_memmove(dst := input_dst; src := input_src; n := input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L35)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9aec3123261ce331"></a>
## `lmx_ea_memrchr`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `src` | `const void *` | Parameter of the source C declaration. |
| `value` | `int` | Parameter of the source C declaration. |
| `n` | `size_t` | Parameter of the source C declaration. |

```c
void * lmx_ea_memrchr ( const void * src , int value , size_t n )
```

**Native result:** `void *`.

**Call shape:**

```lm2
os\memory\ea_libc\lmx_ea_memrchr(src := input_src; value := input_value; n := input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L39)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_186cf5fad08173b8"></a>
## `lmx_ea_memset`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dst` | `void *` | Parameter of the source C declaration. |
| `value` | `int` | Parameter of the source C declaration. |
| `n` | `size_t` | Parameter of the source C declaration. |

```c
void * lmx_ea_memset ( void * dst , int value , size_t n )
```

**Native result:** `void *`.

**Call shape:**

```lm2
os\memory\ea_libc\lmx_ea_memset(dst := input_dst; value := input_value; n := input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L36)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2b8cc9503a024faf"></a>
## `lmx_ea_qsort`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `base` | `void *` | Parameter of the source C declaration. |
| `count` | `size_t` | Parameter of the source C declaration. |
| `size` | `size_t` | Parameter of the source C declaration. |
| `compare` | `int ( * ) ( const void * , const void * )` | Parameter of the source C declaration. |

```c
void lmx_ea_qsort ( void * base , size_t count , size_t size , int ( * compare ) ( const void * , const void * ) )
```

**Native result:** `void`.

**Call shape:**

```lm2
seq\ea_libc\lmx_ea_qsort(base := input_base; count := input_count; size := input_size; compare := input_compare)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L60)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e095861ff5677b80"></a>
## `lmx_ea_qsort_r`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `base` | `void *` | Parameter of the source C declaration. |
| `count` | `size_t` | Parameter of the source C declaration. |
| `size` | `size_t` | Parameter of the source C declaration. |
| `context` | `void *` | Parameter of the source C declaration. |
| `compare` | `int ( * ) ( void * , const void * , const void * )` | Parameter of the source C declaration. |

```c
void lmx_ea_qsort_r ( void * base , size_t count , size_t size , void * context , int ( * compare ) ( void * , const void * , const void * ) )
```

**Native result:** `void`.

**Call shape:**

```lm2
seq\ea_libc\lmx_ea_qsort_r(base := input_base; count := input_count; size := input_size; context := input_context; compare := input_compare)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L61)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8a0f7e5dfb168d21"></a>
## `lmx_ea_rand`

### Arguments

No arguments.

```c
int lmx_ea_rand ( void )
```

**Native result:** `int`.

**Call shape:**

```lm2
random\ea_libc\lmx_ea_rand()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [lmx_ea_libc.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L74)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7f214dd7071225bf"></a>
## `lmx_ea_rand_r`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `state` | `unsigned int *` | Parameter of the source C declaration. |

```c
int lmx_ea_rand_r ( unsigned int * state )
```

**Native result:** `int`.

**Call shape:**

```lm2
random\ea_libc\lmx_ea_rand_r(state := input_state)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L75)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_477788641df03cf1"></a>
## `lmx_ea_srand`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `seed` | `unsigned int` | Parameter of the source C declaration. |

```c
void lmx_ea_srand ( unsigned int seed )
```

**Native result:** `void`.

**Call shape:**

```lm2
random\ea_libc\lmx_ea_srand(seed := input_seed)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L76)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3a6fd19398f31ffe"></a>
## `lmx_ea_strchr`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `s` | `const char *` | Parameter of the source C declaration. |
| `c` | `int` | Parameter of the source C declaration. |

```c
char * lmx_ea_strchr ( const char * s , int c )
```

**Native result:** `char *`.

**Call shape:**

```lm2
text\ea_libc\lmx_ea_strchr(s := input_s; c := input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L46)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0d5d07337858b7a6"></a>
## `lmx_ea_strchrnul`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `s` | `const char *` | Parameter of the source C declaration. |
| `c` | `int` | Parameter of the source C declaration. |

```c
char * lmx_ea_strchrnul ( const char * s , int c )
```

**Native result:** `char *`.

**Call shape:**

```lm2
text\ea_libc\lmx_ea_strchrnul(s := input_s; c := input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L47)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f16b3223a7de23a8"></a>
## `lmx_ea_strcmp`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const char *` | Parameter of the source C declaration. |
| `b` | `const char *` | Parameter of the source C declaration. |

```c
int lmx_ea_strcmp ( const char * a , const char * b )
```

**Native result:** `int`.

**Call shape:**

```lm2
text\ea_libc\lmx_ea_strcmp(a := input_a; b := input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L43)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b424c41a817776bd"></a>
## `lmx_ea_strcoll`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const char *` | Parameter of the source C declaration. |
| `b` | `const char *` | Parameter of the source C declaration. |

```c
int lmx_ea_strcoll ( const char * a , const char * b )
```

**Native result:** `int`.

**Call shape:**

```lm2
text\ea_libc\lmx_ea_strcoll(a := input_a; b := input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L45)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4b4594aaf822e48b"></a>
## `lmx_ea_strcspn`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `s` | `const char *` | Parameter of the source C declaration. |
| `reject` | `const char *` | Parameter of the source C declaration. |

```c
size_t lmx_ea_strcspn ( const char * s , const char * reject )
```

**Native result:** `size_t`.

**Call shape:**

```lm2
text\ea_libc\lmx_ea_strcspn(s := input_s; reject := input_reject)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L52)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4c096699a7ad0c90"></a>
## `lmx_ea_strdup`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `s` | `const char *` | Parameter of the source C declaration. |

```c
char * lmx_ea_strdup ( const char * s )
```

**Native result:** `char *`.

**Call shape:**

```lm2
text\ea_libc\lmx_ea_strdup(s := input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L56)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0dafa6ac0fc5efb1"></a>
## `lmx_ea_strlen`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `s` | `const char *` | Parameter of the source C declaration. |

```c
size_t lmx_ea_strlen ( const char * s )
```

**Native result:** `size_t`.

**Call shape:**

```lm2
text\ea_libc\lmx_ea_strlen(s := input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L41)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_893acb003324ce93"></a>
## `lmx_ea_strncmp`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const char *` | Parameter of the source C declaration. |
| `b` | `const char *` | Parameter of the source C declaration. |
| `n` | `size_t` | Parameter of the source C declaration. |

```c
int lmx_ea_strncmp ( const char * a , const char * b , size_t n )
```

**Native result:** `int`.

**Call shape:**

```lm2
text\ea_libc\lmx_ea_strncmp(a := input_a; b := input_b; n := input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L44)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_af70e9b7496fadeb"></a>
## `lmx_ea_strndup`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `s` | `const char *` | Parameter of the source C declaration. |
| `n` | `size_t` | Parameter of the source C declaration. |

```c
char * lmx_ea_strndup ( const char * s , size_t n )
```

**Native result:** `char *`.

**Call shape:**

```lm2
text\ea_libc\lmx_ea_strndup(s := input_s; n := input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L57)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b65c4b69b25773d0"></a>
## `lmx_ea_strnlen`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `s` | `const char *` | Parameter of the source C declaration. |
| `max_n` | `size_t` | Parameter of the source C declaration. |

```c
size_t lmx_ea_strnlen ( const char * s , size_t max_n )
```

**Native result:** `size_t`.

**Call shape:**

```lm2
text\ea_libc\lmx_ea_strnlen(s := input_s; max_n := input_max_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L42)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b87fbb57672d5fc6"></a>
## `lmx_ea_strnstr`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `s` | `const char *` | Parameter of the source C declaration. |
| `needle` | `const char *` | Parameter of the source C declaration. |
| `n` | `size_t` | Parameter of the source C declaration. |

```c
char * lmx_ea_strnstr ( const char * s , const char * needle , size_t n )
```

**Native result:** `char *`.

**Call shape:**

```lm2
text\ea_libc\lmx_ea_strnstr(s := input_s; needle := input_needle; n := input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L50)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a052a2f5cfd18d9c"></a>
## `lmx_ea_strpbrk`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `s` | `const char *` | Parameter of the source C declaration. |
| `accept` | `const char *` | Parameter of the source C declaration. |

```c
char * lmx_ea_strpbrk ( const char * s , const char * accept )
```

**Native result:** `char *`.

**Call shape:**

```lm2
text\ea_libc\lmx_ea_strpbrk(s := input_s; accept := input_accept)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L53)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_fe23867f572ba5f5"></a>
## `lmx_ea_strrchr`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `s` | `const char *` | Parameter of the source C declaration. |
| `c` | `int` | Parameter of the source C declaration. |

```c
char * lmx_ea_strrchr ( const char * s , int c )
```

**Native result:** `char *`.

**Call shape:**

```lm2
text\ea_libc\lmx_ea_strrchr(s := input_s; c := input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L48)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4727878fa1459595"></a>
## `lmx_ea_strspn`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `s` | `const char *` | Parameter of the source C declaration. |
| `accept` | `const char *` | Parameter of the source C declaration. |

```c
size_t lmx_ea_strspn ( const char * s , const char * accept )
```

**Native result:** `size_t`.

**Call shape:**

```lm2
text\ea_libc\lmx_ea_strspn(s := input_s; accept := input_accept)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L51)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_aed8f20708db2b49"></a>
## `lmx_ea_strstr`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `s` | `const char *` | Parameter of the source C declaration. |
| `needle` | `const char *` | Parameter of the source C declaration. |

```c
char * lmx_ea_strstr ( const char * s , const char * needle )
```

**Native result:** `char *`.

**Call shape:**

```lm2
text\ea_libc\lmx_ea_strstr(s := input_s; needle := input_needle)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L49)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c386dfe19cc64895"></a>
## `lmx_ea_strtok`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `s` | `char *` | Parameter of the source C declaration. |
| `delimiters` | `const char *` | Parameter of the source C declaration. |

```c
char * lmx_ea_strtok ( char * s , const char * delimiters )
```

**Native result:** `char *`.

**Call shape:**

```lm2
text\ea_libc\lmx_ea_strtok(s := input_s; delimiters := input_delimiters)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L54)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c9c6d0a2e021197d"></a>
## `lmx_ea_strtok_r`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `s` | `char *` | Parameter of the source C declaration. |
| `delimiters` | `const char *` | Parameter of the source C declaration. |
| `state` | `char * *` | Parameter of the source C declaration. |

```c
char * lmx_ea_strtok_r ( char * s , const char * delimiters , char * * state )
```

**Native result:** `char *`.

**Call shape:**

```lm2
text\ea_libc\lmx_ea_strtok_r(s := input_s; delimiters := input_delimiters; state := input_state)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L55)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_200a47fe616baea8"></a>
## `lmx_ea_strtoll`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `s` | `const char *` | Parameter of the source C declaration. |
| `end` | `char * *` | Parameter of the source C declaration. |
| `base` | `int` | Parameter of the source C declaration. |

```c
long long lmx_ea_strtoll ( const char * s , char * * end , int base )
```

**Native result:** `long long`.

**Call shape:**

```lm2
text\ea_libc\lmx_ea_strtoll(s := input_s; end := input_end; base := input_base)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L72)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6d1f6cefc50d5e7f"></a>
## `lmx_ea_strtoull`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `s` | `const char *` | Parameter of the source C declaration. |
| `end` | `char * *` | Parameter of the source C declaration. |
| `base` | `int` | Parameter of the source C declaration. |

```c
unsigned long long lmx_ea_strtoull ( const char * s , char * * end , int base )
```

**Native result:** `unsigned long long`.

**Call shape:**

```lm2
text\ea_libc\lmx_ea_strtoull(s := input_s; end := input_end; base := input_base)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L73)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_83bf3228014ee731"></a>
## `lmx_ea_toascii`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ch` | `int` | Parameter of the source C declaration. |

```c
int lmx_ea_toascii ( int ch )
```

**Native result:** `int`.

**Call shape:**

```lm2
text\ea_libc\lmx_ea_toascii(ch := input_ch)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L31)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5ade8e04ec5676be"></a>
## `lmx_ea_tolower`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ch` | `int` | Parameter of the source C declaration. |

```c
int lmx_ea_tolower ( int ch )
```

**Native result:** `int`.

**Call shape:**

```lm2
text\ea_libc\lmx_ea_tolower(ch := input_ch)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L32)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d2556c868cc855f7"></a>
## `lmx_ea_toupper`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ch` | `int` | Parameter of the source C declaration. |

```c
int lmx_ea_toupper ( int ch )
```

**Native result:** `int`.

**Call shape:**

```lm2
text\ea_libc\lmx_ea_toupper(ch := input_ch)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L33)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6802a02e168f542e"></a>
## `lmx_ea_towlower`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `codepoint` | `lmx_ea_wint_t` | Parameter of the source C declaration. |

```c
lmx_ea_wint_t lmx_ea_towlower ( lmx_ea_wint_t codepoint )
```

**Native result:** `lmx_ea_wint_t`.

**Call shape:**

```lm2
text\unicode\ea_libc\lmx_ea_towlower(codepoint := input_codepoint)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L94)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4f3011b6e5f53d8c"></a>
## `lmx_ea_towupper`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `codepoint` | `lmx_ea_wint_t` | Parameter of the source C declaration. |

```c
lmx_ea_wint_t lmx_ea_towupper ( lmx_ea_wint_t codepoint )
```

**Native result:** `lmx_ea_wint_t`.

**Call shape:**

```lm2
text\unicode\ea_libc\lmx_ea_towupper(codepoint := input_codepoint)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L95)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6afd8f3ab868a826"></a>
## `lmx_ea_wcswidth`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `text` | `const lmx_ea_wchar_t *` | Parameter of the source C declaration. |
| `count` | `size_t` | Parameter of the source C declaration. |

```c
int lmx_ea_wcswidth ( const lmx_ea_wchar_t * text , size_t count )
```

**Native result:** `int`.

**Call shape:**

```lm2
text\unicode\ea_libc\lmx_ea_wcswidth(text := input_text; count := input_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L97)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b60b4a06924be000"></a>
## `lmx_ea_wcwidth`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `codepoint` | `lmx_ea_wchar_t` | Parameter of the source C declaration. |

```c
int lmx_ea_wcwidth ( lmx_ea_wchar_t codepoint )
```

**Native result:** `int`.

**Call shape:**

```lm2
text\unicode\ea_libc\lmx_ea_wcwidth(codepoint := input_codepoint)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:96](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L96)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.
