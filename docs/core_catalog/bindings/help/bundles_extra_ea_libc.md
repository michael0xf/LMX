# bundles_extra:ea_libc — method reference

Pinned source version: `snapshot 6f23cc0848d1`. License: MIT AND BSD-2-Clause AND BSD-3-Clause AND ISC AND TCL.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a reviewed interpretation from the argument name, type and function context; supporting sources appear with the function.

<a id="method-capi_611d815c6d5a9e84"></a>
## `lmx_ea_abs`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `int` | — |

**LMX result type:** `int`.

```c
int lmx_ea_abs ( int value )
```

**Native result:** `int`.

**LMX example:**

```lm2
math\ea_libc\lmx_ea_abs(-17)
```

Source-grounded example from the component help. Expected result: 17. Execution: NOT_RUN.

**Call shape [`lmx_ea_abs`](../math.lm2#L1327):**

```lm2
math\ea_libc\lmx_ea_abs(input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L64)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_582f7d6d42446691"></a>
## `lmx_ea_bsearch`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `key` | `const_void_ptr` | — |
| `base` | `const_void_ptr` | — |
| `count` | `size_t` | — |
| `size` | `size_t` | — |
| `compare` | `comparator` | — |

**LMX result type:** `@`.

```c
void * lmx_ea_bsearch ( const void * key , const void * base , size_t count , size_t size , int ( * compare ) ( const void * , const void * ) )
```

**Native result:** `void *`.

**Call shape [`lmx_ea_bsearch`](../seq.lm2#L2306):**

```lm2
seq\ea_libc\lmx_ea_bsearch(input_key input_base input_count input_size input_compare)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L59)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_1d19b0ee2943cd26"></a>
## `lmx_ea_calloc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `count` | `size_t` | — |
| `size` | `size_t` | — |

**LMX result type:** `@`.

```c
void * lmx_ea_calloc ( size_t count , size_t size )
```

**Native result:** `void *`.

**Call shape [`lmx_ea_calloc`](../os.lm2#L4664):**

```lm2
os\memory\ea_libc\lmx_ea_calloc(input_count input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L58)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: calloc (related C operation)](https://devdocs.io/c/memory/calloc) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_7a9c6b5ec7388ce2"></a>
## `lmx_ea_div`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `int` | — |
| `b` | `int` | — |

**LMX result type:** `div_t`.

```c
div_t lmx_ea_div ( int a , int b )
```

**Native result:** `div_t`.

**Call shape [`lmx_ea_div`](../math.lm2#L1318):**

```lm2
math\ea_libc\lmx_ea_div(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L68)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_81358cc9833f4734"></a>
## `lmx_ea_fabs`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `double` | — |

**LMX result type:** `double`.

```c
double lmx_ea_fabs ( double value )
```

**Native result:** `double`.

**Call shape [`lmx_ea_fabs`](../math.lm2#L1286):**

```lm2
math\ea_libc\lmx_ea_fabs(input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:81](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L81)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_deabe52783243778"></a>
## `lmx_ea_fabsf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `float` | — |

**LMX result type:** `float`.

```c
float lmx_ea_fabsf ( float value )
```

**Native result:** `float`.

**Call shape [`lmx_ea_fabsf`](../math.lm2#L1296):**

```lm2
math\ea_libc\lmx_ea_fabsf(input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L80)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_f11f474f4e7dff2e"></a>
## `lmx_ea_fls`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `int` | — |

**LMX result type:** `int`.

```c
int lmx_ea_fls ( int value )
```

**Native result:** `int`.

**Call shape [`lmx_ea_fls`](../math.lm2#L1332):**

```lm2
math\ea_libc\lmx_ea_fls(input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L77)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_2d108501493de904"></a>
## `lmx_ea_flsl`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `long` | — |

**LMX result type:** `int`.

```c
int lmx_ea_flsl ( long value )
```

**Native result:** `int`.

**Call shape [`lmx_ea_flsl`](../math.lm2#L1383):**

```lm2
math\ea_libc\lmx_ea_flsl(input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L78)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_e92da7a5a91c5453"></a>
## `lmx_ea_flsll`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `longlong` | — |

**LMX result type:** `int`.

```c
int lmx_ea_flsll ( long long value )
```

**Native result:** `int`.

**Call shape [`lmx_ea_flsll`](../math.lm2#L1413):**

```lm2
math\ea_libc\lmx_ea_flsll(input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L79)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_5469bac945ea6632"></a>
## `lmx_ea_heapsort`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `base` | `@` | — |
| `count` | `size_t` | — |
| `size` | `size_t` | — |
| `compare` | `comparator` | — |

**LMX result type:** `int`.

```c
int lmx_ea_heapsort ( void * base , size_t count , size_t size , int ( * compare ) ( const void * , const void * ) )
```

**Native result:** `int`.

**Call shape [`lmx_ea_heapsort`](../seq.lm2#L2322):**

```lm2
seq\ea_libc\lmx_ea_heapsort(input_base input_count input_size input_compare)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L62)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_4c1457398634b472"></a>
## `lmx_ea_heapsort_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `base` | `@` | — |
| `count` | `size_t` | — |
| `size` | `size_t` | — |
| `context` | `@` | — |
| `compare` | `context_comparator` | — |

**LMX result type:** `int`.

```c
int lmx_ea_heapsort_r ( void * base , size_t count , size_t size , void * context , int ( * compare ) ( void * , const void * , const void * ) )
```

**Native result:** `int`.

**Call shape [`lmx_ea_heapsort_r`](../seq.lm2#L2354):**

```lm2
seq\ea_libc\lmx_ea_heapsort_r(input_base input_count input_size input_context input_compare)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:63](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L63)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_d2948e57fe591eb2"></a>
## `lmx_ea_imaxabs`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `intmax_t` | — |

**LMX result type:** `intmax_t`.

```c
intmax_t lmx_ea_imaxabs ( intmax_t value )
```

**Native result:** `intmax_t`.

**Call shape [`lmx_ea_imaxabs`](../math.lm2#L1353):**

```lm2
math\ea_libc\lmx_ea_imaxabs(input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L67)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_23d06dff8a7bf394"></a>
## `lmx_ea_imaxdiv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `intmax_t` | — |
| `b` | `intmax_t` | — |

**LMX result type:** `imaxdiv_t`.

```c
imaxdiv_t lmx_ea_imaxdiv ( intmax_t a , intmax_t b )
```

**Native result:** `imaxdiv_t`.

**Call shape [`lmx_ea_imaxdiv`](../math.lm2#L1344):**

```lm2
math\ea_libc\lmx_ea_imaxdiv(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L71)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_e5bc4b24504078cb"></a>
## `lmx_ea_isalnum`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ch` | `int` | — |

**LMX result type:** `int`.

```c
int lmx_ea_isalnum ( int ch )
```

**Native result:** `int`.

**Call shape [`lmx_ea_isalnum`](../text.lm2#L1446):**

```lm2
text\ea_libc\lmx_ea_isalnum(input_ch)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L18)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_3b4535afa504ce1c"></a>
## `lmx_ea_isalpha`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ch` | `int` | — |

**LMX result type:** `int`.

```c
int lmx_ea_isalpha ( int ch )
```

**Native result:** `int`.

**Call shape [`lmx_ea_isalpha`](../text.lm2#L1451):**

```lm2
text\ea_libc\lmx_ea_isalpha(input_ch)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L19)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_cd2e82028847f303"></a>
## `lmx_ea_isascii`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ch` | `int` | — |

**LMX result type:** `int`.

```c
int lmx_ea_isascii ( int ch )
```

**Native result:** `int`.

**Call shape [`lmx_ea_isascii`](../text.lm2#L1456):**

```lm2
text\ea_libc\lmx_ea_isascii(input_ch)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L20)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_387a25d37a5c0768"></a>
## `lmx_ea_isblank`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ch` | `int` | — |

**LMX result type:** `int`.

```c
int lmx_ea_isblank ( int ch )
```

**Native result:** `int`.

**Call shape [`lmx_ea_isblank`](../text.lm2#L1461):**

```lm2
text\ea_libc\lmx_ea_isblank(input_ch)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L21)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_68c5efc446c2355c"></a>
## `lmx_ea_iscntrl`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ch` | `int` | — |

**LMX result type:** `int`.

```c
int lmx_ea_iscntrl ( int ch )
```

**Native result:** `int`.

**Call shape [`lmx_ea_iscntrl`](../text.lm2#L1466):**

```lm2
text\ea_libc\lmx_ea_iscntrl(input_ch)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L22)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_9a2aed75c5c48fc4"></a>
## `lmx_ea_isdigit`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ch` | `int` | — |

**LMX result type:** `int`.

```c
int lmx_ea_isdigit ( int ch )
```

**Native result:** `int`.

**Call shape [`lmx_ea_isdigit`](../text.lm2#L1471):**

```lm2
text\ea_libc\lmx_ea_isdigit(input_ch)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L23)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_88d2a49b6601dc3d"></a>
## `lmx_ea_isgraph`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ch` | `int` | — |

**LMX result type:** `int`.

```c
int lmx_ea_isgraph ( int ch )
```

**Native result:** `int`.

**Call shape [`lmx_ea_isgraph`](../text.lm2#L1476):**

```lm2
text\ea_libc\lmx_ea_isgraph(input_ch)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L24)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_dae5ed49158f2718"></a>
## `lmx_ea_islower`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ch` | `int` | — |

**LMX result type:** `int`.

```c
int lmx_ea_islower ( int ch )
```

**Native result:** `int`.

**Call shape [`lmx_ea_islower`](../text.lm2#L1481):**

```lm2
text\ea_libc\lmx_ea_islower(input_ch)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L25)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_444249b92f83877b"></a>
## `lmx_ea_isprint`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ch` | `int` | — |

**LMX result type:** `int`.

```c
int lmx_ea_isprint ( int ch )
```

**Native result:** `int`.

**Call shape [`lmx_ea_isprint`](../text.lm2#L1486):**

```lm2
text\ea_libc\lmx_ea_isprint(input_ch)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L26)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_4837bc69ae28d6db"></a>
## `lmx_ea_ispunct`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ch` | `int` | — |

**LMX result type:** `int`.

```c
int lmx_ea_ispunct ( int ch )
```

**Native result:** `int`.

**Call shape [`lmx_ea_ispunct`](../text.lm2#L1491):**

```lm2
text\ea_libc\lmx_ea_ispunct(input_ch)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L27)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_70b7e7aaec43040c"></a>
## `lmx_ea_isspace`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ch` | `int` | — |

**LMX result type:** `int`.

```c
int lmx_ea_isspace ( int ch )
```

**Native result:** `int`.

**Call shape [`lmx_ea_isspace`](../text.lm2#L1496):**

```lm2
text\ea_libc\lmx_ea_isspace(input_ch)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L28)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_c06fee2119988cf1"></a>
## `lmx_ea_isupper`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ch` | `int` | — |

**LMX result type:** `int`.

```c
int lmx_ea_isupper ( int ch )
```

**Native result:** `int`.

**Call shape [`lmx_ea_isupper`](../text.lm2#L1501):**

```lm2
text\ea_libc\lmx_ea_isupper(input_ch)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L29)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_6eeefe0602ba068d"></a>
## `lmx_ea_iswalnum`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `codepoint` | `lmx_ea_wint_t` | — |

**LMX result type:** `int`.

```c
int lmx_ea_iswalnum ( lmx_ea_wint_t codepoint )
```

**Native result:** `int`.

**Call shape [`lmx_ea_iswalnum`](../text.lm2#L9840):**

```lm2
text\unicode\ea_libc\lmx_ea_iswalnum(input_codepoint)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L82)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_948646d5de508299"></a>
## `lmx_ea_iswalpha`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `codepoint` | `lmx_ea_wint_t` | — |

**LMX result type:** `int`.

```c
int lmx_ea_iswalpha ( lmx_ea_wint_t codepoint )
```

**Native result:** `int`.

**Call shape [`lmx_ea_iswalpha`](../text.lm2#L9845):**

```lm2
text\unicode\ea_libc\lmx_ea_iswalpha(input_codepoint)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L83)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_6962c9adda983a8a"></a>
## `lmx_ea_iswblank`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `codepoint` | `lmx_ea_wint_t` | — |

**LMX result type:** `int`.

```c
int lmx_ea_iswblank ( lmx_ea_wint_t codepoint )
```

**Native result:** `int`.

**Call shape [`lmx_ea_iswblank`](../text.lm2#L9850):**

```lm2
text\unicode\ea_libc\lmx_ea_iswblank(input_codepoint)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L84)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_4c4d278fdc6084fe"></a>
## `lmx_ea_iswcntrl`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `codepoint` | `lmx_ea_wint_t` | — |

**LMX result type:** `int`.

```c
int lmx_ea_iswcntrl ( lmx_ea_wint_t codepoint )
```

**Native result:** `int`.

**Call shape [`lmx_ea_iswcntrl`](../text.lm2#L9855):**

```lm2
text\unicode\ea_libc\lmx_ea_iswcntrl(input_codepoint)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L85)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_925fe7e90e803d0c"></a>
## `lmx_ea_iswdigit`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `codepoint` | `lmx_ea_wint_t` | — |

**LMX result type:** `int`.

```c
int lmx_ea_iswdigit ( lmx_ea_wint_t codepoint )
```

**Native result:** `int`.

**Call shape [`lmx_ea_iswdigit`](../text.lm2#L9860):**

```lm2
text\unicode\ea_libc\lmx_ea_iswdigit(input_codepoint)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L86)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_2807173db2507c60"></a>
## `lmx_ea_iswgraph`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `codepoint` | `lmx_ea_wint_t` | — |

**LMX result type:** `int`.

```c
int lmx_ea_iswgraph ( lmx_ea_wint_t codepoint )
```

**Native result:** `int`.

**Call shape [`lmx_ea_iswgraph`](../text.lm2#L9865):**

```lm2
text\unicode\ea_libc\lmx_ea_iswgraph(input_codepoint)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L87)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_6d928da308b2070e"></a>
## `lmx_ea_iswlower`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `codepoint` | `lmx_ea_wint_t` | — |

**LMX result type:** `int`.

```c
int lmx_ea_iswlower ( lmx_ea_wint_t codepoint )
```

**Native result:** `int`.

**Call shape [`lmx_ea_iswlower`](../text.lm2#L9870):**

```lm2
text\unicode\ea_libc\lmx_ea_iswlower(input_codepoint)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L88)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_1829053fbb0edc07"></a>
## `lmx_ea_iswprint`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `codepoint` | `lmx_ea_wint_t` | — |

**LMX result type:** `int`.

```c
int lmx_ea_iswprint ( lmx_ea_wint_t codepoint )
```

**Native result:** `int`.

**Call shape [`lmx_ea_iswprint`](../text.lm2#L9875):**

```lm2
text\unicode\ea_libc\lmx_ea_iswprint(input_codepoint)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L89)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_324696f2076e537b"></a>
## `lmx_ea_iswpunct`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `codepoint` | `lmx_ea_wint_t` | — |

**LMX result type:** `int`.

```c
int lmx_ea_iswpunct ( lmx_ea_wint_t codepoint )
```

**Native result:** `int`.

**Call shape [`lmx_ea_iswpunct`](../text.lm2#L9880):**

```lm2
text\unicode\ea_libc\lmx_ea_iswpunct(input_codepoint)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L90)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_c343c25b57e928b5"></a>
## `lmx_ea_iswspace`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `codepoint` | `lmx_ea_wint_t` | — |

**LMX result type:** `int`.

```c
int lmx_ea_iswspace ( lmx_ea_wint_t codepoint )
```

**Native result:** `int`.

**Call shape [`lmx_ea_iswspace`](../text.lm2#L9885):**

```lm2
text\unicode\ea_libc\lmx_ea_iswspace(input_codepoint)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L91)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_882686ad9b257eb6"></a>
## `lmx_ea_iswupper`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `codepoint` | `lmx_ea_wint_t` | — |

**LMX result type:** `int`.

```c
int lmx_ea_iswupper ( lmx_ea_wint_t codepoint )
```

**Native result:** `int`.

**Call shape [`lmx_ea_iswupper`](../text.lm2#L9890):**

```lm2
text\unicode\ea_libc\lmx_ea_iswupper(input_codepoint)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L92)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_ba7b1015a91ce359"></a>
## `lmx_ea_iswxdigit`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `codepoint` | `lmx_ea_wint_t` | — |

**LMX result type:** `int`.

```c
int lmx_ea_iswxdigit ( lmx_ea_wint_t codepoint )
```

**Native result:** `int`.

**Call shape [`lmx_ea_iswxdigit`](../text.lm2#L9895):**

```lm2
text\unicode\ea_libc\lmx_ea_iswxdigit(input_codepoint)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L93)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_a0ad1e46f99deb5a"></a>
## `lmx_ea_isxdigit`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ch` | `int` | — |

**LMX result type:** `int`.

```c
int lmx_ea_isxdigit ( int ch )
```

**Native result:** `int`.

**Call shape [`lmx_ea_isxdigit`](../text.lm2#L1506):**

```lm2
text\ea_libc\lmx_ea_isxdigit(input_ch)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L30)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_b72175bf5ca4bcf3"></a>
## `lmx_ea_labs`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `long` | — |

**LMX result type:** `long`.

```c
long lmx_ea_labs ( long value )
```

**Native result:** `long`.

**Call shape [`lmx_ea_labs`](../math.lm2#L1374):**

```lm2
math\ea_libc\lmx_ea_labs(input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L65)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_5988ffbe970a835a"></a>
## `lmx_ea_ldiv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `long` | — |
| `b` | `long` | — |

**LMX result type:** `ldiv_t`.

```c
ldiv_t lmx_ea_ldiv ( long a , long b )
```

**Native result:** `ldiv_t`.

**Call shape [`lmx_ea_ldiv`](../math.lm2#L1365):**

```lm2
math\ea_libc\lmx_ea_ldiv(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L69)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_50165eb495cd789e"></a>
## `lmx_ea_llabs`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `longlong` | — |

**LMX result type:** `longlong`.

```c
long long lmx_ea_llabs ( long long value )
```

**Native result:** `long long`.

**Call shape [`lmx_ea_llabs`](../math.lm2#L1404):**

```lm2
math\ea_libc\lmx_ea_llabs(input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L66)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_8d958d9728488890"></a>
## `lmx_ea_lldiv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `longlong` | — |
| `b` | `longlong` | — |

**LMX result type:** `lldiv_t`.

```c
lldiv_t lmx_ea_lldiv ( long long a , long long b )
```

**Native result:** `lldiv_t`.

**Call shape [`lmx_ea_lldiv`](../math.lm2#L1395):**

```lm2
math\ea_libc\lmx_ea_lldiv(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L70)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_3b3ba37911e6f72b"></a>
## `lmx_ea_memchr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `src` | `const_void_ptr` | — |
| `value` | `int` | — |
| `n` | `size_t` | — |

**LMX result type:** `@`.

```c
void * lmx_ea_memchr ( const void * src , int value , size_t n )
```

**Native result:** `void *`.

**Call shape [`lmx_ea_memchr`](../os.lm2#L4594):**

```lm2
os\memory\ea_libc\lmx_ea_memchr(input_src input_value input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L38)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_e3d3c92578b9a147"></a>
## `lmx_ea_memcmp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const_void_ptr` | — |
| `b` | `const_void_ptr` | — |
| `n` | `size_t` | — |

**LMX result type:** `int`.

```c
int lmx_ea_memcmp ( const void * a , const void * b , size_t n )
```

**Native result:** `int`.

**Call shape [`lmx_ea_memcmp`](../os.lm2#L4580):**

```lm2
os\memory\ea_libc\lmx_ea_memcmp(input_a input_b input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L37)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_195a6386dbe920a8"></a>
## `lmx_ea_memcpy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dst` | `@` | Destination storage for the operation result. † |
| `src` | `const_void_ptr` | Source data used by the operation. † |
| `n` | `size_t` | — |

**LMX result type:** `@`.

```c
void * lmx_ea_memcpy ( void * dst , const void * src , size_t n )
```

**Native result:** `void *`.

**Call shape [`lmx_ea_memcpy`](../os.lm2#L4631):**

```lm2
os\memory\ea_libc\lmx_ea_memcpy(input_dst input_src input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L34)

**Further reading:** [DevDocs: memcpy (related C operation)](https://devdocs.io/c/string/byte/memcpy) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_7d3aad6999a6938d"></a>
## `lmx_ea_memmem`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hay` | `const_void_ptr` | — |
| `hay_n` | `size_t` | — |
| `needle` | `const_void_ptr` | — |
| `needle_n` | `size_t` | — |

**LMX result type:** `@`.

```c
void * lmx_ea_memmem ( const void * hay , size_t hay_n , const void * needle , size_t needle_n )
```

**Native result:** `void *`.

**Call shape [`lmx_ea_memmem`](../os.lm2#L4617):**

```lm2
os\memory\ea_libc\lmx_ea_memmem(input_hay input_hay_n input_needle input_needle_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L40)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_a801a34c83a6bb99"></a>
## `lmx_ea_memmove`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dst` | `@` | Destination storage for the operation result. † |
| `src` | `const_void_ptr` | Source data used by the operation. † |
| `n` | `size_t` | — |

**LMX result type:** `@`.

```c
void * lmx_ea_memmove ( void * dst , const void * src , size_t n )
```

**Native result:** `void *`.

**Call shape [`lmx_ea_memmove`](../os.lm2#L4638):**

```lm2
os\memory\ea_libc\lmx_ea_memmove(input_dst input_src input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L35)

**Further reading:** [DevDocs: memmove (related C operation)](https://devdocs.io/c/string/byte/memmove) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_9aec3123261ce331"></a>
## `lmx_ea_memrchr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `src` | `const_void_ptr` | — |
| `value` | `int` | — |
| `n` | `size_t` | — |

**LMX result type:** `@`.

```c
void * lmx_ea_memrchr ( const void * src , int value , size_t n )
```

**Native result:** `void *`.

**Call shape [`lmx_ea_memrchr`](../os.lm2#L4601):**

```lm2
os\memory\ea_libc\lmx_ea_memrchr(input_src input_value input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L39)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_186cf5fad08173b8"></a>
## `lmx_ea_memset`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dst` | `@` | — |
| `value` | `int` | — |
| `n` | `size_t` | — |

**LMX result type:** `@`.

```c
void * lmx_ea_memset ( void * dst , int value , size_t n )
```

**Native result:** `void *`.

**Call shape [`lmx_ea_memset`](../os.lm2#L4652):**

```lm2
os\memory\ea_libc\lmx_ea_memset(input_dst input_value input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L36)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: memset (related C operation)](https://devdocs.io/c/string/byte/memset) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_2b8cc9503a024faf"></a>
## `lmx_ea_qsort`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `base` | `@` | — |
| `count` | `size_t` | — |
| `size` | `size_t` | — |
| `compare` | `comparator` | — |

```c
void lmx_ea_qsort ( void * base , size_t count , size_t size , int ( * compare ) ( const void * , const void * ) )
```

**Native result:** `void`.

**Call shape [`lmx_ea_qsort`](../seq.lm2#L2336):**

```lm2
seq\ea_libc\lmx_ea_qsort(input_base input_count input_size input_compare)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L60)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_e095861ff5677b80"></a>
## `lmx_ea_qsort_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `base` | `@` | — |
| `count` | `size_t` | — |
| `size` | `size_t` | — |
| `context` | `@` | — |
| `compare` | `context_comparator` | — |

```c
void lmx_ea_qsort_r ( void * base , size_t count , size_t size , void * context , int ( * compare ) ( void * , const void * , const void * ) )
```

**Native result:** `void`.

**Call shape [`lmx_ea_qsort_r`](../seq.lm2#L2370):**

```lm2
seq\ea_libc\lmx_ea_qsort_r(input_base input_count input_size input_context input_compare)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L61)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_8a0f7e5dfb168d21"></a>
## `lmx_ea_rand`

### Arguments

No arguments.

**LMX result type:** `int`.

```c
int lmx_ea_rand ( void )
```

**Native result:** `int`.

**Call shape [`lmx_ea_rand`](../random.lm2#L287):**

```lm2
random\ea_libc\lmx_ea_rand()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [lmx_ea_libc.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L74)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_7f214dd7071225bf"></a>
## `lmx_ea_rand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `@uint` | — |

**LMX result type:** `int`.

```c
int lmx_ea_rand_r ( unsigned int * state )
```

**Native result:** `int`.

**Call shape [`lmx_ea_rand_r`](../random.lm2#L297):**

```lm2
random\ea_libc\lmx_ea_rand_r(input_state)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L75)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_477788641df03cf1"></a>
## `lmx_ea_srand`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `seed` | `uint` | Seed used to initialize the pseudorandom-number state. † |

```c
void lmx_ea_srand ( unsigned int seed )
```

**Native result:** `void`.

**Call shape [`lmx_ea_srand`](../random.lm2#L306):**

```lm2
random\ea_libc\lmx_ea_srand(input_seed)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L76)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_3a6fd19398f31ffe"></a>
## `lmx_ea_strchr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const_char_ptr` | — |
| `c` | `int` | — |

**LMX result type:** `@char`.

```c
char * lmx_ea_strchr ( const char * s , int c )
```

**Native result:** `char *`.

**Call shape [`lmx_ea_strchr`](../text.lm2#L1560):**

```lm2
text\ea_libc\lmx_ea_strchr(input_s input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L46)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_0d5d07337858b7a6"></a>
## `lmx_ea_strchrnul`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const_char_ptr` | — |
| `c` | `int` | — |

**LMX result type:** `@char`.

```c
char * lmx_ea_strchrnul ( const char * s , int c )
```

**Native result:** `char *`.

**Call shape [`lmx_ea_strchrnul`](../text.lm2#L1566):**

```lm2
text\ea_libc\lmx_ea_strchrnul(input_s input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L47)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_f16b3223a7de23a8"></a>
## `lmx_ea_strcmp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const_char_ptr` | — |
| `b` | `const_char_ptr` | — |

**LMX result type:** `int`.

```c
int lmx_ea_strcmp ( const char * a , const char * b )
```

**Native result:** `int`.

**Call shape [`lmx_ea_strcmp`](../text.lm2#L1368):**

```lm2
text\ea_libc\lmx_ea_strcmp(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L43)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: strcmp (related C operation)](https://devdocs.io/c/string/byte/strcmp) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_b424c41a817776bd"></a>
## `lmx_ea_strcoll`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const_char_ptr` | — |
| `b` | `const_char_ptr` | — |

**LMX result type:** `int`.

```c
int lmx_ea_strcoll ( const char * a , const char * b )
```

**Native result:** `int`.

**Call shape [`lmx_ea_strcoll`](../text.lm2#L1374):**

```lm2
text\ea_libc\lmx_ea_strcoll(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L45)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_4b4594aaf822e48b"></a>
## `lmx_ea_strcspn`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const_char_ptr` | — |
| `reject` | `const_char_ptr` | — |

**LMX result type:** `size_t`.

```c
size_t lmx_ea_strcspn ( const char * s , const char * reject )
```

**Native result:** `size_t`.

**Call shape [`lmx_ea_strcspn`](../text.lm2#L1418):**

```lm2
text\ea_libc\lmx_ea_strcspn(input_s input_reject)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L52)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_4c096699a7ad0c90"></a>
## `lmx_ea_strdup`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const_char_ptr` | — |

**LMX result type:** `@char`.

```c
char * lmx_ea_strdup ( const char * s )
```

**Native result:** `char *`.

**Call shape [`lmx_ea_strdup`](../text.lm2#L1427):**

```lm2
text\ea_libc\lmx_ea_strdup(input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L56)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_0dafa6ac0fc5efb1"></a>
## `lmx_ea_strlen`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const_char_ptr` | — |

**LMX result type:** `size_t`.

```c
size_t lmx_ea_strlen ( const char * s )
```

**Native result:** `size_t`.

**Call shape [`lmx_ea_strlen`](../text.lm2#L1436):**

```lm2
text\ea_libc\lmx_ea_strlen(input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L41)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: strlen (related C operation)](https://devdocs.io/c/string/byte/strlen) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_893acb003324ce93"></a>
## `lmx_ea_strncmp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const_char_ptr` | — |
| `b` | `const_char_ptr` | — |
| `n` | `size_t` | — |

**LMX result type:** `int`.

```c
int lmx_ea_strncmp ( const char * a , const char * b , size_t n )
```

**Native result:** `int`.

**Call shape [`lmx_ea_strncmp`](../text.lm2#L1535):**

```lm2
text\ea_libc\lmx_ea_strncmp(input_a input_b input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L44)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: strncmp (related C operation)](https://devdocs.io/c/string/byte/strncmp) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_af70e9b7496fadeb"></a>
## `lmx_ea_strndup`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const_char_ptr` | — |
| `n` | `size_t` | — |

**LMX result type:** `@char`.

```c
char * lmx_ea_strndup ( const char * s , size_t n )
```

**Native result:** `char *`.

**Call shape [`lmx_ea_strndup`](../text.lm2#L1622):**

```lm2
text\ea_libc\lmx_ea_strndup(input_s input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L57)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_b65c4b69b25773d0"></a>
## `lmx_ea_strnlen`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const_char_ptr` | — |
| `max_n` | `size_t` | — |

**LMX result type:** `size_t`.

```c
size_t lmx_ea_strnlen ( const char * s , size_t max_n )
```

**Native result:** `size_t`.

**Call shape [`lmx_ea_strnlen`](../text.lm2#L1611):**

```lm2
text\ea_libc\lmx_ea_strnlen(input_s input_max_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L42)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_b87fbb57672d5fc6"></a>
## `lmx_ea_strnstr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const_char_ptr` | — |
| `needle` | `const_char_ptr` | — |
| `n` | `size_t` | — |

**LMX result type:** `@char`.

```c
char * lmx_ea_strnstr ( const char * s , const char * needle , size_t n )
```

**Native result:** `char *`.

**Call shape [`lmx_ea_strnstr`](../text.lm2#L1548):**

```lm2
text\ea_libc\lmx_ea_strnstr(input_s input_needle input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L50)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_a052a2f5cfd18d9c"></a>
## `lmx_ea_strpbrk`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const_char_ptr` | — |
| `accept` | `const_char_ptr` | — |

**LMX result type:** `@char`.

```c
char * lmx_ea_strpbrk ( const char * s , const char * accept )
```

**Native result:** `char *`.

**Call shape [`lmx_ea_strpbrk`](../text.lm2#L1385):**

```lm2
text\ea_libc\lmx_ea_strpbrk(input_s input_accept)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L53)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_fe23867f572ba5f5"></a>
## `lmx_ea_strrchr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const_char_ptr` | — |
| `c` | `int` | — |

**LMX result type:** `@char`.

```c
char * lmx_ea_strrchr ( const char * s , int c )
```

**Native result:** `char *`.

**Call shape [`lmx_ea_strrchr`](../text.lm2#L1572):**

```lm2
text\ea_libc\lmx_ea_strrchr(input_s input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L48)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_4727878fa1459595"></a>
## `lmx_ea_strspn`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const_char_ptr` | — |
| `accept` | `const_char_ptr` | — |

**LMX result type:** `size_t`.

```c
size_t lmx_ea_strspn ( const char * s , const char * accept )
```

**Native result:** `size_t`.

**Call shape [`lmx_ea_strspn`](../text.lm2#L1396):**

```lm2
text\ea_libc\lmx_ea_strspn(input_s input_accept)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L51)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_aed8f20708db2b49"></a>
## `lmx_ea_strstr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const_char_ptr` | — |
| `needle` | `const_char_ptr` | — |

**LMX result type:** `@char`.

```c
char * lmx_ea_strstr ( const char * s , const char * needle )
```

**Native result:** `char *`.

**Call shape [`lmx_ea_strstr`](../text.lm2#L1407):**

```lm2
text\ea_libc\lmx_ea_strstr(input_s input_needle)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L49)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_c386dfe19cc64895"></a>
## `lmx_ea_strtok`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `@char` | — |
| `delimiters` | `const_char_ptr` | — |

**LMX result type:** `@char`.

```c
char * lmx_ea_strtok ( char * s , const char * delimiters )
```

**Native result:** `char *`.

**Call shape [`lmx_ea_strtok`](../text.lm2#L1634):**

```lm2
text\ea_libc\lmx_ea_strtok(input_s input_delimiters)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L54)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_c9c6d0a2e021197d"></a>
## `lmx_ea_strtok_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `@char` | — |
| `delimiters` | `const_char_ptr` | — |
| `state` | `@@char` | — |

**LMX result type:** `@char`.

```c
char * lmx_ea_strtok_r ( char * s , const char * delimiters , char * * state )
```

**Native result:** `char *`.

**Call shape [`lmx_ea_strtok_r`](../text.lm2#L1648):**

```lm2
text\ea_libc\lmx_ea_strtok_r(input_s input_delimiters input_state)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L55)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_200a47fe616baea8"></a>
## `lmx_ea_strtoll`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const_char_ptr` | — |
| `end` | `@@char` | — |
| `base` | `int` | — |

**LMX result type:** `longlong`.

```c
long long lmx_ea_strtoll ( const char * s , char * * end , int base )
```

**Native result:** `long long`.

**Call shape [`lmx_ea_strtoll`](../text.lm2#L1586):**

```lm2
text\ea_libc\lmx_ea_strtoll(input_s input_end input_base)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L72)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_6d1f6cefc50d5e7f"></a>
## `lmx_ea_strtoull`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const_char_ptr` | — |
| `end` | `@@char` | — |
| `base` | `int` | — |

**LMX result type:** `ulonglong`.

```c
unsigned long long lmx_ea_strtoull ( const char * s , char * * end , int base )
```

**Native result:** `unsigned long long`.

**Call shape [`lmx_ea_strtoull`](../text.lm2#L1599):**

```lm2
text\ea_libc\lmx_ea_strtoull(input_s input_end input_base)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L73)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_83bf3228014ee731"></a>
## `lmx_ea_toascii`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ch` | `int` | — |

**LMX result type:** `int`.

```c
int lmx_ea_toascii ( int ch )
```

**Native result:** `int`.

**Call shape [`lmx_ea_toascii`](../text.lm2#L1511):**

```lm2
text\ea_libc\lmx_ea_toascii(input_ch)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L31)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_5ade8e04ec5676be"></a>
## `lmx_ea_tolower`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ch` | `int` | — |

**LMX result type:** `int`.

```c
int lmx_ea_tolower ( int ch )
```

**Native result:** `int`.

**Call shape [`lmx_ea_tolower`](../text.lm2#L1516):**

```lm2
text\ea_libc\lmx_ea_tolower(input_ch)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L32)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_d2556c868cc855f7"></a>
## `lmx_ea_toupper`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ch` | `int` | — |

**LMX result type:** `int`.

```c
int lmx_ea_toupper ( int ch )
```

**Native result:** `int`.

**Call shape [`lmx_ea_toupper`](../text.lm2#L1521):**

```lm2
text\ea_libc\lmx_ea_toupper(input_ch)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L33)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_6802a02e168f542e"></a>
## `lmx_ea_towlower`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `codepoint` | `lmx_ea_wint_t` | — |

**LMX result type:** `lmx_ea_wint_t`.

```c
lmx_ea_wint_t lmx_ea_towlower ( lmx_ea_wint_t codepoint )
```

**Native result:** `lmx_ea_wint_t`.

**Call shape [`lmx_ea_towlower`](../text.lm2#L9826):**

```lm2
text\unicode\ea_libc\lmx_ea_towlower(input_codepoint)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L94)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_4f3011b6e5f53d8c"></a>
## `lmx_ea_towupper`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `codepoint` | `lmx_ea_wint_t` | — |

**LMX result type:** `lmx_ea_wint_t`.

```c
lmx_ea_wint_t lmx_ea_towupper ( lmx_ea_wint_t codepoint )
```

**Native result:** `lmx_ea_wint_t`.

**Call shape [`lmx_ea_towupper`](../text.lm2#L9831):**

```lm2
text\unicode\ea_libc\lmx_ea_towupper(input_codepoint)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L95)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_6afd8f3ab868a826"></a>
## `lmx_ea_wcswidth`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `text` | `@const_lmx_ea_wchar_t` | — |
| `count` | `size_t` | — |

**LMX result type:** `int`.

```c
int lmx_ea_wcswidth ( const lmx_ea_wchar_t * text , size_t count )
```

**Native result:** `int`.

**Call shape [`lmx_ea_wcswidth`](../text.lm2#L9907):**

```lm2
text\unicode\ea_libc\lmx_ea_wcswidth(input_text input_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L97)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_b60b4a06924be000"></a>
## `lmx_ea_wcwidth`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `codepoint` | `lmx_ea_wchar_t` | — |

**LMX result type:** `int`.

```c
int lmx_ea_wcwidth ( lmx_ea_wchar_t codepoint )
```

**Native result:** `int`.

**Call shape [`lmx_ea_wcwidth`](../text.lm2#L9806):**

```lm2
text\unicode\ea_libc\lmx_ea_wcwidth(input_codepoint)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_ea_libc.h:96](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L96)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)
