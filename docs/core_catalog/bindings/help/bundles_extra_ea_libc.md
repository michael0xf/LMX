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
| `value` | `int` | Signed integer or floating-point value whose absolute magnitude is requested. † |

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

**C implementation:** [abs.c:32 (abs)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstdlib%2Fabs.c&lang=en#line-32)

Source: [lmx_ea_libc.h:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L64)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_582f7d6d42446691"></a>
## `lmx_ea_bsearch`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `key` | `const_void_ptr` | Key compared against sorted array elements. † |
| `base` | `const_void_ptr` | First element of the array being searched or sorted. † |
| `count` | `size_t` | Number of array elements participating in the operation. † |
| `size` | `size_t` | Size in bytes of one array element. † |
| `compare` | `comparator` | Comparison callback returning negative, zero or positive according to element ordering. † |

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

**C implementation:** [bsearch.c:49 (bsearch)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstdlib%2Fbsearch.c&lang=en#line-49)

Source: [lmx_ea_libc.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L59)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_1d19b0ee2943cd26"></a>
## `lmx_ea_calloc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `count` | `size_t` | Number of zero-initialized elements to allocate. † |
| `size` | `size_t` | Size of one allocated element in bytes. † |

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

**C implementation:** [calloc.c:11 (calloc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstdlib%2Fcalloc.c&lang=en#line-11)

Source: [lmx_ea_libc.h:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L58)

**Further reading:** [DevDocs: calloc (related C operation)](https://devdocs.io/c/memory/calloc) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_7a9c6b5ec7388ce2"></a>
## `lmx_ea_div`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `int` | Integer dividend used to calculate quotient and remainder. † |
| `b` | `int` | Nonzero integer divisor used to calculate quotient and remainder. † |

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

**C implementation:** [div.c:35 (div)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstdlib%2Fdiv.c&lang=en#line-35)

Source: [lmx_ea_libc.h:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L68)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_81358cc9833f4734"></a>
## `lmx_ea_fabs`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `double` | Signed integer or floating-point value whose absolute magnitude is requested. † |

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

**C implementation:** [fabs.c:4 (fabs)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fmath%2Ffabs.c&lang=en#line-4)

Source: [lmx_ea_libc.h:81](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L81)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_deabe52783243778"></a>
## `lmx_ea_fabsf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `float` | Signed integer or floating-point value whose absolute magnitude is requested. † |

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

**C implementation:** [fabsf.c:4 (fabsf)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fmath%2Ffabsf.c&lang=en#line-4)

Source: [lmx_ea_libc.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L80)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_f11f474f4e7dff2e"></a>
## `lmx_ea_fls`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `int` | Integer whose most significant set-bit position is located. † |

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

**C implementation — source variants:** [fls.c:36 (fls)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fsupport%2Ffls.c&lang=en#line-36) · [fls.c:66 (fls)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fsupport%2Ffls.c&lang=en#line-66)

Source: [lmx_ea_libc.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L77)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_2d108501493de904"></a>
## `lmx_ea_flsl`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `long` | Integer whose most significant set-bit position is located. † |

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

**C implementation — source variants:** [flsl.c:36 (flsl)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fsupport%2Fflsl.c&lang=en#line-36) · [flsl.c:66 (flsl)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fsupport%2Fflsl.c&lang=en#line-66)

Source: [lmx_ea_libc.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L78)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_e92da7a5a91c5453"></a>
## `lmx_ea_flsll`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `longlong` | Integer whose most significant set-bit position is located. † |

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

**C implementation — source variants:** [flsll.c:36 (flsll)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fsupport%2Fflsll.c&lang=en#line-36) · [flsll.c:66 (flsll)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fsupport%2Fflsll.c&lang=en#line-66)

Source: [lmx_ea_libc.h:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L79)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_5469bac945ea6632"></a>
## `lmx_ea_heapsort`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `base` | `@` | First element of the array being searched or sorted. † |
| `count` | `size_t` | Number of array elements participating in the operation. † |
| `size` | `size_t` | Size in bytes of one array element. † |
| `compare` | `comparator` | Comparison callback returning negative, zero or positive according to element ordering. † |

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

**C implementation:** [heapsort.c:142 (heapsort)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstdlib%2Fheapsort.c&lang=en#line-142)

Source: [lmx_ea_libc.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L62)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_4c1457398634b472"></a>
## `lmx_ea_heapsort_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `base` | `@` | First element of the array being searched or sorted. † |
| `count` | `size_t` | Number of array elements participating in the operation. † |
| `size` | `size_t` | Size in bytes of one array element. † |
| `context` | `@` | Application context passed as the first argument of the comparison callback. † |
| `compare` | `context_comparator` | Comparison callback returning negative, zero or positive according to element ordering. † |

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

**C implementation:** [heapsort_r.c:142 (heapsort_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstdlib%2Fheapsort_r.c&lang=en#line-142)

Source: [lmx_ea_libc.h:63](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L63)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_d2948e57fe591eb2"></a>
## `lmx_ea_imaxabs`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `intmax_t` | Signed integer or floating-point value whose absolute magnitude is requested. † |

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

**C implementation:** [imaxabs.c:29 (imaxabs)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstdlib%2Fimaxabs.c&lang=en#line-29)

Source: [lmx_ea_libc.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L67)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_23d06dff8a7bf394"></a>
## `lmx_ea_imaxdiv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `intmax_t` | Integer dividend used to calculate quotient and remainder. † |
| `b` | `intmax_t` | Nonzero integer divisor used to calculate quotient and remainder. † |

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

**C implementation:** [imaxdiv.c:30 (imaxdiv)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstdlib%2Fimaxdiv.c&lang=en#line-30)

Source: [lmx_ea_libc.h:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L71)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_e5bc4b24504078cb"></a>
## `lmx_ea_isalnum`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ch` | `int` | Input character value interpreted by the facade's ASCII classification and case rules. † |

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

**C implementation:** [isalnum.c:5 (isalnum)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fctype%2Fisalnum.c&lang=en#line-5)

Source: [lmx_ea_libc.h:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L18)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_3b4535afa504ce1c"></a>
## `lmx_ea_isalpha`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ch` | `int` | Input character value interpreted by the facade's ASCII classification and case rules. † |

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

**C implementation:** [isalpha.c:5 (isalpha)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fctype%2Fisalpha.c&lang=en#line-5)

Source: [lmx_ea_libc.h:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L19)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_cd2e82028847f303"></a>
## `lmx_ea_isascii`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ch` | `int` | Input character value interpreted by the facade's ASCII classification and case rules. † |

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

**C implementation:** [isascii.c:5 (isascii)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fctype%2Fisascii.c&lang=en#line-5)

Source: [lmx_ea_libc.h:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L20)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_387a25d37a5c0768"></a>
## `lmx_ea_isblank`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ch` | `int` | Input character value interpreted by the facade's ASCII classification and case rules. † |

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

**C implementation:** [isblank.c:5 (isblank)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fctype%2Fisblank.c&lang=en#line-5)

Source: [lmx_ea_libc.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L21)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_68c5efc446c2355c"></a>
## `lmx_ea_iscntrl`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ch` | `int` | Input character value interpreted by the facade's ASCII classification and case rules. † |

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

**C implementation:** [iscntrl.c:5 (iscntrl)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fctype%2Fiscntrl.c&lang=en#line-5)

Source: [lmx_ea_libc.h:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L22)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_9a2aed75c5c48fc4"></a>
## `lmx_ea_isdigit`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ch` | `int` | Input character value interpreted by the facade's ASCII classification and case rules. † |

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

**C implementation:** [isdigit.c:5 (isdigit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fctype%2Fisdigit.c&lang=en#line-5)

Source: [lmx_ea_libc.h:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L23)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_88d2a49b6601dc3d"></a>
## `lmx_ea_isgraph`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ch` | `int` | Input character value interpreted by the facade's ASCII classification and case rules. † |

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

**C implementation:** [isgraph.c:5 (isgraph)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fctype%2Fisgraph.c&lang=en#line-5)

Source: [lmx_ea_libc.h:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L24)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_dae5ed49158f2718"></a>
## `lmx_ea_islower`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ch` | `int` | Input character value interpreted by the facade's ASCII classification and case rules. † |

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

**C implementation:** [islower.c:5 (islower)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fctype%2Fislower.c&lang=en#line-5)

Source: [lmx_ea_libc.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L25)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_444249b92f83877b"></a>
## `lmx_ea_isprint`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ch` | `int` | Input character value interpreted by the facade's ASCII classification and case rules. † |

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

**C implementation:** [isprint.c:5 (isprint)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fctype%2Fisprint.c&lang=en#line-5)

Source: [lmx_ea_libc.h:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L26)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_4837bc69ae28d6db"></a>
## `lmx_ea_ispunct`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ch` | `int` | Input character value interpreted by the facade's ASCII classification and case rules. † |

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

**C implementation:** [ispunct.c:5 (ispunct)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fctype%2Fispunct.c&lang=en#line-5)

Source: [lmx_ea_libc.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L27)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_70b7e7aaec43040c"></a>
## `lmx_ea_isspace`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ch` | `int` | Input character value interpreted by the facade's ASCII classification and case rules. † |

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

**C implementation:** [isspace.c:5 (isspace)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fctype%2Fisspace.c&lang=en#line-5)

Source: [lmx_ea_libc.h:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L28)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_c06fee2119988cf1"></a>
## `lmx_ea_isupper`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ch` | `int` | Input character value interpreted by the facade's ASCII classification and case rules. † |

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

**C implementation:** [isupper.c:5 (isupper)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fctype%2Fisupper.c&lang=en#line-5)

Source: [lmx_ea_libc.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L29)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_6eeefe0602ba068d"></a>
## `lmx_ea_iswalnum`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `codepoint` | `lmx_ea_wint_t` | Wide-character value used for classification, case conversion or terminal-column width. † |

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

**C implementation:** [iswalnum.c:3 (iswalnum)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fwchar%2Fiswalnum.c&lang=en#line-3)

Source: [lmx_ea_libc.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L82)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_948646d5de508299"></a>
## `lmx_ea_iswalpha`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `codepoint` | `lmx_ea_wint_t` | Wide-character value used for classification, case conversion or terminal-column width. † |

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

**C implementation:** [iswalpha.c:7 (iswalpha)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fwchar%2Fiswalpha.c&lang=en#line-7)

Source: [lmx_ea_libc.h:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L83)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_6962c9adda983a8a"></a>
## `lmx_ea_iswblank`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `codepoint` | `lmx_ea_wint_t` | Wide-character value used for classification, case conversion or terminal-column width. † |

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

**C implementation:** [iswblank.c:4 (iswblank)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fwchar%2Fiswblank.c&lang=en#line-4)

Source: [lmx_ea_libc.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L84)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_4c4d278fdc6084fe"></a>
## `lmx_ea_iswcntrl`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `codepoint` | `lmx_ea_wint_t` | Wide-character value used for classification, case conversion or terminal-column width. † |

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

**C implementation:** [iswcntrl.c:3 (iswcntrl)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fwchar%2Fiswcntrl.c&lang=en#line-3)

Source: [lmx_ea_libc.h:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L85)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_925fe7e90e803d0c"></a>
## `lmx_ea_iswdigit`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `codepoint` | `lmx_ea_wint_t` | Wide-character value used for classification, case conversion or terminal-column width. † |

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

**C implementation:** [iswdigit.c:3 (iswdigit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fwchar%2Fiswdigit.c&lang=en#line-3)

Source: [lmx_ea_libc.h:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L86)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_2807173db2507c60"></a>
## `lmx_ea_iswgraph`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `codepoint` | `lmx_ea_wint_t` | Wide-character value used for classification, case conversion or terminal-column width. † |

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

**C implementation:** [iswgraph.c:3 (iswgraph)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fwchar%2Fiswgraph.c&lang=en#line-3)

Source: [lmx_ea_libc.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L87)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_6d928da308b2070e"></a>
## `lmx_ea_iswlower`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `codepoint` | `lmx_ea_wint_t` | Wide-character value used for classification, case conversion or terminal-column width. † |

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

**C implementation:** [iswlower.c:3 (iswlower)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fwchar%2Fiswlower.c&lang=en#line-3)

Source: [lmx_ea_libc.h:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L88)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_1829053fbb0edc07"></a>
## `lmx_ea_iswprint`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `codepoint` | `lmx_ea_wint_t` | Wide-character value used for classification, case conversion or terminal-column width. † |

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

**C implementation:** [iswprint.c:10 (iswprint)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fwchar%2Fiswprint.c&lang=en#line-10)

Source: [lmx_ea_libc.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L89)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_324696f2076e537b"></a>
## `lmx_ea_iswpunct`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `codepoint` | `lmx_ea_wint_t` | Wide-character value used for classification, case conversion or terminal-column width. † |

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

**C implementation:** [iswpunct.c:7 (iswpunct)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fwchar%2Fiswpunct.c&lang=en#line-7)

Source: [lmx_ea_libc.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L90)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_c343c25b57e928b5"></a>
## `lmx_ea_iswspace`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `codepoint` | `lmx_ea_wint_t` | Wide-character value used for classification, case conversion or terminal-column width. † |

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

**C implementation:** [iswspace.c:8 (iswspace)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fwchar%2Fiswspace.c&lang=en#line-8)

Source: [lmx_ea_libc.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L91)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_882686ad9b257eb6"></a>
## `lmx_ea_iswupper`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `codepoint` | `lmx_ea_wint_t` | Wide-character value used for classification, case conversion or terminal-column width. † |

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

**C implementation:** [iswupper.c:3 (iswupper)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fwchar%2Fiswupper.c&lang=en#line-3)

Source: [lmx_ea_libc.h:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L92)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_ba7b1015a91ce359"></a>
## `lmx_ea_iswxdigit`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `codepoint` | `lmx_ea_wint_t` | Wide-character value used for classification, case conversion or terminal-column width. † |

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

**C implementation:** [iswxdigit.c:3 (iswxdigit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fwchar%2Fiswxdigit.c&lang=en#line-3)

Source: [lmx_ea_libc.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L93)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_a0ad1e46f99deb5a"></a>
## `lmx_ea_isxdigit`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ch` | `int` | Input character value interpreted by the facade's ASCII classification and case rules. † |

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

**C implementation:** [isxdigit.c:5 (isxdigit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fctype%2Fisxdigit.c&lang=en#line-5)

Source: [lmx_ea_libc.h:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L30)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_b72175bf5ca4bcf3"></a>
## `lmx_ea_labs`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `long` | Signed integer or floating-point value whose absolute magnitude is requested. † |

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

**C implementation:** [labs.c:32 (labs)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstdlib%2Flabs.c&lang=en#line-32)

Source: [lmx_ea_libc.h:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L65)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_5988ffbe970a835a"></a>
## `lmx_ea_ldiv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `long` | Integer dividend used to calculate quotient and remainder. † |
| `b` | `long` | Nonzero integer divisor used to calculate quotient and remainder. † |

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

**C implementation:** [ldiv.c:35 (ldiv)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstdlib%2Fldiv.c&lang=en#line-35)

Source: [lmx_ea_libc.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L69)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_50165eb495cd789e"></a>
## `lmx_ea_llabs`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `longlong` | Signed integer or floating-point value whose absolute magnitude is requested. † |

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

**C implementation:** [llabs.c:29 (llabs)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstdlib%2Fllabs.c&lang=en#line-29)

Source: [lmx_ea_libc.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L66)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_8d958d9728488890"></a>
## `lmx_ea_lldiv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `longlong` | Integer dividend used to calculate quotient and remainder. † |
| `b` | `longlong` | Nonzero integer divisor used to calculate quotient and remainder. † |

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

**C implementation:** [lldiv.c:30 (lldiv)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstdlib%2Flldiv.c&lang=en#line-30)

Source: [lmx_ea_libc.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L70)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_3b3ba37911e6f72b"></a>
## `lmx_ea_memchr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `src` | `const_void_ptr` | Input memory region searched for a matching byte. † |
| `value` | `int` | Byte value to locate, obtained by unsigned-character conversion. † |
| `n` | `size_t` | Number of bytes to inspect, copy, move or fill. † |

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

**C implementation:** [memchr.c:13 (memchr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fmemchr.c&lang=en#line-13)

Source: [lmx_ea_libc.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L38)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_e3d3c92578b9a147"></a>
## `lmx_ea_memcmp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const_void_ptr` | One of the two memory regions compared lexicographically as unsigned bytes. † |
| `b` | `const_void_ptr` | One of the two memory regions compared lexicographically as unsigned bytes. † |
| `n` | `size_t` | Number of bytes to inspect, copy, move or fill. † |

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

**C implementation:** [memcmp.c:3 (memcmp)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fmemcmp.c&lang=en#line-3)

Source: [lmx_ea_libc.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L37)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_195a6386dbe920a8"></a>
## `lmx_ea_memcpy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dst` | `@` | Destination storage for the operation result. † |
| `src` | `const_void_ptr` | Source data used by the operation. † |
| `n` | `size_t` | Number of bytes to inspect, copy, move or fill. † |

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

**C implementation:** [memcpy.c:49 (memcpy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fmemcpy.c&lang=en#line-49)

Source: [lmx_ea_libc.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L34)

**Further reading:** [DevDocs: memcpy (related C operation)](https://devdocs.io/c/string/byte/memcpy) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_7d3aad6999a6938d"></a>
## `lmx_ea_memmem`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hay` | `const_void_ptr` | Bounded byte sequence in which the needle is sought. † |
| `hay_n` | `size_t` | Length of the searched memory region in bytes. † |
| `needle` | `const_void_ptr` | Byte pattern to locate within the searched memory. † |
| `needle_n` | `size_t` | Byte length of the searched-for pattern. † |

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

**C implementation:** [memmem.c:34 (memmem)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fmemmem.c&lang=en#line-34)

Source: [lmx_ea_libc.h:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L40)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_a801a34c83a6bb99"></a>
## `lmx_ea_memmove`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dst` | `@` | Destination storage for the operation result. † |
| `src` | `const_void_ptr` | Source data used by the operation. † |
| `n` | `size_t` | Number of bytes to inspect, copy, move or fill. † |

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

**C implementation:** [memmove.c:3 (memmove)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fmemmove.c&lang=en#line-3)

Source: [lmx_ea_libc.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L35)

**Further reading:** [DevDocs: memmove (related C operation)](https://devdocs.io/c/string/byte/memmove) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_9aec3123261ce331"></a>
## `lmx_ea_memrchr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `src` | `const_void_ptr` | Input memory region searched for a matching byte. † |
| `value` | `int` | Byte value to locate, obtained by unsigned-character conversion. † |
| `n` | `size_t` | Number of bytes to inspect, copy, move or fill. † |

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

**C implementation:** [memrchr.c:7 (__memrchr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fmemrchr.c&lang=en#line-7)

Source: [lmx_ea_libc.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L39)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_186cf5fad08173b8"></a>
## `lmx_ea_memset`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dst` | `@` | Destination memory region filled with the repeated byte. † |
| `value` | `int` | Value converted to an unsigned byte and written to every destination position. † |
| `n` | `size_t` | Number of bytes to inspect, copy, move or fill. † |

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

**C implementation:** [memset.c:7 (memset)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fmemset.c&lang=en#line-7)

Source: [lmx_ea_libc.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L36)

**Further reading:** [DevDocs: memset (related C operation)](https://devdocs.io/c/string/byte/memset) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_2b8cc9503a024faf"></a>
## `lmx_ea_qsort`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `base` | `@` | First element of the array being searched or sorted. † |
| `count` | `size_t` | Number of array elements participating in the operation. † |
| `size` | `size_t` | Size in bytes of one array element. † |
| `compare` | `comparator` | Comparison callback returning negative, zero or positive according to element ordering. † |

```c
void lmx_ea_qsort ( void * base , size_t count , size_t size , int ( * compare ) ( const void * , const void * ) )
```

**Native result:** `void`.

**Call shape [`lmx_ea_qsort`](../seq.lm2#L2336):**

```lm2
seq\ea_libc\lmx_ea_qsort(input_base input_count input_size input_compare)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [qsort.c:255 (qsort)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstdlib%2Fqsort.c&lang=en#line-255)

Source: [lmx_ea_libc.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L60)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_e095861ff5677b80"></a>
## `lmx_ea_qsort_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `base` | `@` | First element of the array being searched or sorted. † |
| `count` | `size_t` | Number of array elements participating in the operation. † |
| `size` | `size_t` | Size in bytes of one array element. † |
| `context` | `@` | Application context passed as the first argument of the comparison callback. † |
| `compare` | `context_comparator` | Comparison callback returning negative, zero or positive according to element ordering. † |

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

**C implementation:** [rand.c:85 (rand)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstdlib%2Frand.c&lang=en#line-85)

Source: [lmx_ea_libc.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L74)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_7f214dd7071225bf"></a>
## `lmx_ea_rand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `@uint` | In/out pseudorandom-generator state advanced for the next result. † |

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

**C implementation:** [rand.c:76 (rand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstdlib%2Frand.c&lang=en#line-76)

Source: [lmx_ea_libc.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L75)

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

**C implementation:** [rand.c:90 (srand)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstdlib%2Frand.c&lang=en#line-90)

Source: [lmx_ea_libc.h:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L76)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_3a6fd19398f31ffe"></a>
## `lmx_ea_strchr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const_char_ptr` | Zero-terminated source text to inspect, search or copy. † |
| `c` | `int` | Character value whose first or last occurrence is requested. † |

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

**C implementation:** [strchr.c:7 (strchr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fstrchr.c&lang=en#line-7)

Source: [lmx_ea_libc.h:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L46)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_0d5d07337858b7a6"></a>
## `lmx_ea_strchrnul`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const_char_ptr` | Zero-terminated source text to inspect, search or copy. † |
| `c` | `int` | Character value whose first or last occurrence is requested. † |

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

**C implementation:** [strchrnul.c:13 (__strchrnul)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fstrchrnul.c&lang=en#line-13)

Source: [lmx_ea_libc.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L47)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_f16b3223a7de23a8"></a>
## `lmx_ea_strcmp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const_char_ptr` | One of the two zero-terminated strings compared for ordering. † |
| `b` | `const_char_ptr` | One of the two zero-terminated strings compared for ordering. † |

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

**C implementation:** [strcmp.c:12 (strcmp)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fstrcmp.c&lang=en#line-12)

Source: [lmx_ea_libc.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L43)

**Further reading:** [DevDocs: strcmp (related C operation)](https://devdocs.io/c/string/byte/strcmp) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_b424c41a817776bd"></a>
## `lmx_ea_strcoll`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const_char_ptr` | One of the two zero-terminated strings compared for ordering. † |
| `b` | `const_char_ptr` | One of the two zero-terminated strings compared for ordering. † |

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

**C implementation:** [strcoll.c:3 (strcoll)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fstrcoll.c&lang=en#line-3)

Source: [lmx_ea_libc.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L45)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_4b4594aaf822e48b"></a>
## `lmx_ea_strcspn`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const_char_ptr` | Zero-terminated source text to inspect, search or copy. † |
| `reject` | `const_char_ptr` | Set of characters defining the rejected or accepted portion of the scan. † |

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

**C implementation:** [strcspn.c:8 (strcspn)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fstrcspn.c&lang=en#line-8)

Source: [lmx_ea_libc.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L52)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_4c096699a7ad0c90"></a>
## `lmx_ea_strdup`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const_char_ptr` | Zero-terminated source text to inspect, search or copy. † |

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

**C implementation:** [strdup.c:42 (strdup)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fstrdup.c&lang=en#line-42)

Source: [lmx_ea_libc.h:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L56)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_0dafa6ac0fc5efb1"></a>
## `lmx_ea_strlen`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const_char_ptr` | Zero-terminated source text to inspect, search or copy. † |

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

**C implementation:** [strlen.c:77 (strlen)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fstrlen.c&lang=en#line-77)

Source: [lmx_ea_libc.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L41)

**Further reading:** [DevDocs: strlen (related C operation)](https://devdocs.io/c/string/byte/strlen) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_893acb003324ce93"></a>
## `lmx_ea_strncmp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const_char_ptr` | One of the two zero-terminated strings compared for ordering. † |
| `b` | `const_char_ptr` | One of the two zero-terminated strings compared for ordering. † |
| `n` | `size_t` | Maximum number of character bytes to compare. † |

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

**C implementation:** [strncmp.c:12 (strncmp)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fstrncmp.c&lang=en#line-12)

Source: [lmx_ea_libc.h:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L44)

**Further reading:** [DevDocs: strncmp (related C operation)](https://devdocs.io/c/string/byte/strncmp) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_af70e9b7496fadeb"></a>
## `lmx_ea_strndup`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const_char_ptr` | Zero-terminated source text to inspect, search or copy. † |
| `n` | `size_t` | Maximum number of source bytes copied before appending a terminating zero. † |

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

**C implementation:** [strndup.c:41 (strndup)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fstrndup.c&lang=en#line-41)

Source: [lmx_ea_libc.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L57)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_b65c4b69b25773d0"></a>
## `lmx_ea_strnlen`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const_char_ptr` | Zero-terminated source text to inspect, search or copy. † |
| `max_n` | `size_t` | Maximum number of bytes inspected while measuring string length. † |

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

**C implementation:** [strnlen.c:21 (strnlen)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fstrnlen.c&lang=en#line-21)

Source: [lmx_ea_libc.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L42)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_b87fbb57672d5fc6"></a>
## `lmx_ea_strnstr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const_char_ptr` | Zero-terminated source text to inspect, search or copy. † |
| `needle` | `const_char_ptr` | Zero-terminated substring sought within the input string. † |
| `n` | `size_t` | Maximum number of input bytes searched for the substring. † |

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

**C implementation:** [strnstr.c:48 (strnstr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fstrnstr.c&lang=en#line-48)

Source: [lmx_ea_libc.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L50)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_a052a2f5cfd18d9c"></a>
## `lmx_ea_strpbrk`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const_char_ptr` | Zero-terminated source text to inspect, search or copy. † |
| `accept` | `const_char_ptr` | Set of characters defining the rejected or accepted portion of the scan. † |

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

**C implementation:** [strpbrk.c:3 (strpbrk)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fstrpbrk.c&lang=en#line-3)

Source: [lmx_ea_libc.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L53)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_fe23867f572ba5f5"></a>
## `lmx_ea_strrchr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const_char_ptr` | Zero-terminated source text to inspect, search or copy. † |
| `c` | `int` | Character value whose first or last occurrence is requested. † |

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

**C implementation:** [strrchr.c:7 (strrchr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fstrrchr.c&lang=en#line-7)

Source: [lmx_ea_libc.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L48)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_4727878fa1459595"></a>
## `lmx_ea_strspn`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const_char_ptr` | Zero-terminated source text to inspect, search or copy. † |
| `accept` | `const_char_ptr` | Set of characters defining the rejected or accepted portion of the scan. † |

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

**C implementation:** [strspn.c:7 (strspn)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fstrspn.c&lang=en#line-7)

Source: [lmx_ea_libc.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L51)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_aed8f20708db2b49"></a>
## `lmx_ea_strstr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const_char_ptr` | Zero-terminated source text to inspect, search or copy. † |
| `needle` | `const_char_ptr` | Zero-terminated substring sought within the input string. † |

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

**C implementation:** [strstr.c:38 (strstr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fstrstr.c&lang=en#line-38)

Source: [lmx_ea_libc.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L49)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_c386dfe19cc64895"></a>
## `lmx_ea_strtok`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `@char` | Mutable text to tokenize, or null to continue the previous scan. † |
| `delimiters` | `const_char_ptr` | Set of delimiter characters separating tokens. † |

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

**C implementation:** [strtok.c:103 (strtok)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fstrtok.c&lang=en#line-103)

Source: [lmx_ea_libc.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L54)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_c9c6d0a2e021197d"></a>
## `lmx_ea_strtok_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `@char` | Mutable text to tokenize, or null to continue the previous scan. † |
| `delimiters` | `const_char_ptr` | Set of delimiter characters separating tokens. † |
| `state` | `@@char` | In/out scan position retained between tokenization calls. † |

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

**C implementation:** [strtok.c:43 (__strtok_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fstrtok.c&lang=en#line-43)

Source: [lmx_ea_libc.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L55)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_200a47fe616baea8"></a>
## `lmx_ea_strtoll`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const_char_ptr` | Textual integer representation to parse. † |
| `end` | `@@char` | Receives a pointer to the first character not consumed by number parsing. † |
| `base` | `int` | Numeral radix from 2 to 36, or zero for prefix-based automatic detection. † |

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

**C implementation:** [strtoll.c:43 (strtoll)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstdlib%2Fstrtoll.c&lang=en#line-43)

Source: [lmx_ea_libc.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L72)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_6d1f6cefc50d5e7f"></a>
## `lmx_ea_strtoull`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const_char_ptr` | Textual integer representation to parse. † |
| `end` | `@@char` | Receives a pointer to the first character not consumed by number parsing. † |
| `base` | `int` | Numeral radix from 2 to 36, or zero for prefix-based automatic detection. † |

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

**C implementation:** [strtoull.c:44 (strtoull)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstdlib%2Fstrtoull.c&lang=en#line-44)

Source: [lmx_ea_libc.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L73)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_83bf3228014ee731"></a>
## `lmx_ea_toascii`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ch` | `int` | Input character value interpreted by the facade's ASCII classification and case rules. † |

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

**C implementation:** [toascii.c:5 (toascii)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fctype%2Ftoascii.c&lang=en#line-5)

Source: [lmx_ea_libc.h:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L31)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_5ade8e04ec5676be"></a>
## `lmx_ea_tolower`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ch` | `int` | Input character value interpreted by the facade's ASCII classification and case rules. † |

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

**C implementation:** [tolower.c:5 (tolower)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fctype%2Ftolower.c&lang=en#line-5)

Source: [lmx_ea_libc.h:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L32)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_d2556c868cc855f7"></a>
## `lmx_ea_toupper`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ch` | `int` | Input character value interpreted by the facade's ASCII classification and case rules. † |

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

**C implementation:** [toupper.c:5 (toupper)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fctype%2Ftoupper.c&lang=en#line-5)

Source: [lmx_ea_libc.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L33)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_6802a02e168f542e"></a>
## `lmx_ea_towlower`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `codepoint` | `lmx_ea_wint_t` | Wide-character value used for classification, case conversion or terminal-column width. † |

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

**C implementation:** [towlower.c:4 (towlower)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fwchar%2Ftowlower.c&lang=en#line-4)

Source: [lmx_ea_libc.h:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L94)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_4f3011b6e5f53d8c"></a>
## `lmx_ea_towupper`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `codepoint` | `lmx_ea_wint_t` | Wide-character value used for classification, case conversion or terminal-column width. † |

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

**C implementation:** [towupper.c:4 (towupper)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fwchar%2Ftowupper.c&lang=en#line-4)

Source: [lmx_ea_libc.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L95)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_6afd8f3ab868a826"></a>
## `lmx_ea_wcswidth`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `text` | `@const_lmx_ea_wchar_t` | Wide-character text whose terminal display width is measured. † |
| `count` | `size_t` | Maximum number of wide-character elements inspected. † |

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

**C implementation:** [wcswidth.c:3 (wcswidth)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fwchar%2Fwcswidth.c&lang=en#line-3)

Source: [lmx_ea_libc.h:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L97)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_b60b4a06924be000"></a>
## `lmx_ea_wcwidth`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `codepoint` | `lmx_ea_wchar_t` | Wide-character value used for classification, case conversion or terminal-column width. † |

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

**C implementation:** [wcwidth.c:14 (wcwidth)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fwchar%2Fwcwidth.c&lang=en#line-14)

Source: [lmx_ea_libc.h:96](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L96)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)
