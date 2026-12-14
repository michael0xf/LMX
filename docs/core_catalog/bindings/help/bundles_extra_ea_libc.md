# bundles_extra:ea_libc — method reference

Pinned source version: `snapshot 6f23cc0848d1`. License: MIT AND BSD-2-Clause AND BSD-3-Clause AND ISC AND TCL.

<a id="example"></a>
## LMX example · `lmx_ea_abs`

A point on a number line is at −17. Find its distance from the origin.

```lm2
DistanceFromOrigin:
    return: int
    run:
        int: coordinate := -17
        return: math.ea_libc\lmx_ea_abs(coordinate)
```

The absolute value is 17. A point at 17 has the same distance.

[`lmx_ea_abs`](#method-capi_611d815c6d5a9e84)

## Practical examples

- [Remove a prefix using overlapping memory ranges](#scenario-more_systems_ea_overlap_move)

## Function examples

[`lmx_ea_iswalnum`](#worked-capi_6eeefe0602ba068d)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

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
math.ea_libc\lmx_ea_abs(-17)
```

Expected result — `17`.

**Call shape [`lmx_ea_abs`](../math.lm2#L1331):**

```lm2
math.ea_libc\lmx_ea_abs(input_value)
```

**C implementation:** [abs.c:32 (abs)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstdlib%2Fabs.c&lang=en#line-32)

Source: [lmx_ea_libc.h:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=en#line-64) · [LMX adapter: math.lm2:1326](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1326)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_582f7d6d42446691"></a>
## `lmx_ea_bsearch`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `key` | `const: @` | Key compared against sorted array elements. † |
| `base` | `const: @` | First element of the array being searched or sorted. † |
| `count` | `size_t` | Number of array elements participating in the operation. † |
| `size` | `size_t` | Size in bytes of one array element. † |
| `compare` | `comparator` | Comparison callback returning negative, zero or positive according to element ordering. † |

**LMX result type:** `@`.

```c
void * lmx_ea_bsearch ( const void * key , const void * base , size_t count , size_t size , int ( * compare ) ( const void * , const void * ) )
```

**Native result:** `void *`.

**Call shape [`lmx_ea_bsearch`](../seq.lm2#L2325):**

```lm2
seq\ea_libc\lmx_ea_bsearch(input_key input_base input_count input_size input_compare)
```

**C implementation:** [bsearch.c:49 (bsearch)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstdlib%2Fbsearch.c&lang=en#line-49)

Source: [lmx_ea_libc.h:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=en#line-59) · [LMX adapter: seq.lm2:2313](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2313)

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

**Call shape [`lmx_ea_calloc`](../os.lm2#L4807):**

```lm2
os\memory\ea_libc\lmx_ea_calloc(input_count input_size)
```

**C implementation:** [calloc.c:11 (calloc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstdlib%2Fcalloc.c&lang=en#line-11)

Source: [lmx_ea_libc.h:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=en#line-58) · [LMX adapter: os.lm2:4801](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4801)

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

**Call shape [`lmx_ea_div`](../math.lm2#L1322):**

```lm2
math.ea_libc\lmx_ea_div(input_a input_b)
```

**C implementation:** [div.c:35 (div)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstdlib%2Fdiv.c&lang=en#line-35)

Source: [lmx_ea_libc.h:68](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=en#line-68) · [LMX adapter: math.lm2:1316](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1316)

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

**Call shape [`lmx_ea_fabs`](../math.lm2#L1289):**

```lm2
math.ea_libc\lmx_ea_fabs(input_value)
```

**C implementation:** [fabs.c:4 (fabs)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fmath%2Ffabs.c&lang=en#line-4)

Source: [lmx_ea_libc.h:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=en#line-81) · [LMX adapter: math.lm2:1284](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1284)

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

**Call shape [`lmx_ea_fabsf`](../math.lm2#L1299):**

```lm2
math.ea_libc\lmx_ea_fabsf(input_value)
```

**C implementation:** [fabsf.c:4 (fabsf)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fmath%2Ffabsf.c&lang=en#line-4)

Source: [lmx_ea_libc.h:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=en#line-80) · [LMX adapter: math.lm2:1294](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1294)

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

**Call shape [`lmx_ea_fls`](../math.lm2#L1336):**

```lm2
math.ea_libc\lmx_ea_fls(input_value)
```

**C implementation — source variants:** [fls.c:36 (fls)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fsupport%2Ffls.c&lang=en#line-36) · [fls.c:66 (fls)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fsupport%2Ffls.c&lang=en#line-66)

Source: [lmx_ea_libc.h:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=en#line-77) · [LMX adapter: math.lm2:1326](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1326)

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

**Call shape [`lmx_ea_flsl`](../math.lm2#L1385):**

```lm2
math.ea_libc\lmx_ea_flsl(input_value)
```

**C implementation — source variants:** [flsl.c:36 (flsl)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fsupport%2Fflsl.c&lang=en#line-36) · [flsl.c:66 (flsl)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fsupport%2Fflsl.c&lang=en#line-66)

Source: [lmx_ea_libc.h:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=en#line-78) · [LMX adapter: math.lm2:1380](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1380)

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

**Call shape [`lmx_ea_flsll`](../math.lm2#L1414):**

```lm2
math.ea_libc\lmx_ea_flsll(input_value)
```

**C implementation — source variants:** [flsll.c:36 (flsll)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fsupport%2Fflsll.c&lang=en#line-36) · [flsll.c:66 (flsll)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fsupport%2Fflsll.c&lang=en#line-66)

Source: [lmx_ea_libc.h:79](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=en#line-79) · [LMX adapter: math.lm2:1409](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1409)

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

**Call shape [`lmx_ea_heapsort`](../seq.lm2#L2341):**

```lm2
seq\ea_libc\lmx_ea_heapsort(input_base input_count input_size input_compare)
```

**C implementation:** [heapsort.c:142 (heapsort)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstdlib%2Fheapsort.c&lang=en#line-142)

Source: [lmx_ea_libc.h:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=en#line-62) · [LMX adapter: seq.lm2:2330](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2330)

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

**Call shape [`lmx_ea_heapsort_r`](../seq.lm2#L2373):**

```lm2
seq\ea_libc\lmx_ea_heapsort_r(input_base input_count input_size input_context input_compare)
```

**C implementation:** [heapsort_r.c:142 (heapsort_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstdlib%2Fheapsort_r.c&lang=en#line-142)

Source: [lmx_ea_libc.h:63](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=en#line-63) · [LMX adapter: seq.lm2:2360](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2360)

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

**Call shape [`lmx_ea_imaxabs`](../math.lm2#L1356):**

```lm2
math.ea_libc\lmx_ea_imaxabs(input_value)
```

**C implementation:** [imaxabs.c:29 (imaxabs)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstdlib%2Fimaxabs.c&lang=en#line-29)

Source: [lmx_ea_libc.h:67](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=en#line-67) · [LMX adapter: math.lm2:1351](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1351)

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

**Call shape [`lmx_ea_imaxdiv`](../math.lm2#L1347):**

```lm2
math.ea_libc\lmx_ea_imaxdiv(input_a input_b)
```

**C implementation:** [imaxdiv.c:30 (imaxdiv)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstdlib%2Fimaxdiv.c&lang=en#line-30)

Source: [lmx_ea_libc.h:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=en#line-71) · [LMX adapter: math.lm2:1341](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1341)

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

**Call shape [`lmx_ea_isalnum`](../text.lm2#L1452):**

```lm2
text\ea_libc\lmx_ea_isalnum(input_ch)
```

**C implementation:** [isalnum.c:5 (isalnum)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fctype%2Fisalnum.c&lang=en#line-5)

Source: [lmx_ea_libc.h:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=en#line-18) · [LMX adapter: text.lm2:1447](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1447)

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

**Call shape [`lmx_ea_isalpha`](../text.lm2#L1457):**

```lm2
text\ea_libc\lmx_ea_isalpha(input_ch)
```

**C implementation:** [isalpha.c:5 (isalpha)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fctype%2Fisalpha.c&lang=en#line-5)

Source: [lmx_ea_libc.h:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=en#line-19) · [LMX adapter: text.lm2:1447](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1447)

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

**Call shape [`lmx_ea_isascii`](../text.lm2#L1462):**

```lm2
text\ea_libc\lmx_ea_isascii(input_ch)
```

**C implementation:** [isascii.c:5 (isascii)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fctype%2Fisascii.c&lang=en#line-5)

Source: [lmx_ea_libc.h:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=en#line-20) · [LMX adapter: text.lm2:1447](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1447)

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

**Call shape [`lmx_ea_isblank`](../text.lm2#L1467):**

```lm2
text\ea_libc\lmx_ea_isblank(input_ch)
```

**C implementation:** [isblank.c:5 (isblank)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fctype%2Fisblank.c&lang=en#line-5)

Source: [lmx_ea_libc.h:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=en#line-21) · [LMX adapter: text.lm2:1447](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1447)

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

**Call shape [`lmx_ea_iscntrl`](../text.lm2#L1472):**

```lm2
text\ea_libc\lmx_ea_iscntrl(input_ch)
```

**C implementation:** [iscntrl.c:5 (iscntrl)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fctype%2Fiscntrl.c&lang=en#line-5)

Source: [lmx_ea_libc.h:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=en#line-22) · [LMX adapter: text.lm2:1447](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1447)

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

**Call shape [`lmx_ea_isdigit`](../text.lm2#L1477):**

```lm2
text\ea_libc\lmx_ea_isdigit(input_ch)
```

**C implementation:** [isdigit.c:5 (isdigit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fctype%2Fisdigit.c&lang=en#line-5)

Source: [lmx_ea_libc.h:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=en#line-23) · [LMX adapter: text.lm2:1447](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1447)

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

**Call shape [`lmx_ea_isgraph`](../text.lm2#L1482):**

```lm2
text\ea_libc\lmx_ea_isgraph(input_ch)
```

**C implementation:** [isgraph.c:5 (isgraph)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fctype%2Fisgraph.c&lang=en#line-5)

Source: [lmx_ea_libc.h:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=en#line-24) · [LMX adapter: text.lm2:1447](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1447)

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

**Call shape [`lmx_ea_islower`](../text.lm2#L1487):**

```lm2
text\ea_libc\lmx_ea_islower(input_ch)
```

**C implementation:** [islower.c:5 (islower)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fctype%2Fislower.c&lang=en#line-5)

Source: [lmx_ea_libc.h:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=en#line-25) · [LMX adapter: text.lm2:1447](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1447)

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

**Call shape [`lmx_ea_isprint`](../text.lm2#L1492):**

```lm2
text\ea_libc\lmx_ea_isprint(input_ch)
```

**C implementation:** [isprint.c:5 (isprint)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fctype%2Fisprint.c&lang=en#line-5)

Source: [lmx_ea_libc.h:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=en#line-26) · [LMX adapter: text.lm2:1447](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1447)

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

**Call shape [`lmx_ea_ispunct`](../text.lm2#L1497):**

```lm2
text\ea_libc\lmx_ea_ispunct(input_ch)
```

**C implementation:** [ispunct.c:5 (ispunct)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fctype%2Fispunct.c&lang=en#line-5)

Source: [lmx_ea_libc.h:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=en#line-27) · [LMX adapter: text.lm2:1447](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1447)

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

**Call shape [`lmx_ea_isspace`](../text.lm2#L1502):**

```lm2
text\ea_libc\lmx_ea_isspace(input_ch)
```

**C implementation:** [isspace.c:5 (isspace)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fctype%2Fisspace.c&lang=en#line-5)

Source: [lmx_ea_libc.h:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=en#line-28) · [LMX adapter: text.lm2:1447](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1447)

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

**Call shape [`lmx_ea_isupper`](../text.lm2#L1507):**

```lm2
text\ea_libc\lmx_ea_isupper(input_ch)
```

**C implementation:** [isupper.c:5 (isupper)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fctype%2Fisupper.c&lang=en#line-5)

Source: [lmx_ea_libc.h:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=en#line-29) · [LMX adapter: text.lm2:1447](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1447)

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

**Call shape [`lmx_ea_iswalnum`](../text.lm2#L9857):**

```lm2
text\unicode\ea_libc\lmx_ea_iswalnum(input_codepoint)
```

<a id="worked-capi_6eeefe0602ba068d"></a>
**LMX example · `lmx_ea_iswalnum`**

Test whether the digit “7” is allowed in a field limited to letters and digits. Its code point is 55.

```lm2
text\unicode\ea_libc\lmx_ea_wint_t: point := 55
int:
    classification := text\unicode\ea_libc\lmx_ea_iswalnum(point)
    allowed := classification != 0
```

The classification is nonzero for “7”, making `allowed` equal to 1. The classification itself need not equal 1.

**C implementation:** [iswalnum.c:3 (iswalnum)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fwchar%2Fiswalnum.c&lang=en#line-3)

Source: [lmx_ea_libc.h:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=en#line-82) · [LMX adapter: text.lm2:9851](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-9851)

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

**Call shape [`lmx_ea_iswalpha`](../text.lm2#L9863):**

```lm2
text\unicode\ea_libc\lmx_ea_iswalpha(input_codepoint)
```

**C implementation:** [iswalpha.c:7 (iswalpha)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fwchar%2Fiswalpha.c&lang=en#line-7)

Source: [lmx_ea_libc.h:83](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=en#line-83) · [LMX adapter: text.lm2:9851](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-9851)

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

**Call shape [`lmx_ea_iswblank`](../text.lm2#L9869):**

```lm2
text\unicode\ea_libc\lmx_ea_iswblank(input_codepoint)
```

**C implementation:** [iswblank.c:4 (iswblank)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fwchar%2Fiswblank.c&lang=en#line-4)

Source: [lmx_ea_libc.h:84](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=en#line-84) · [LMX adapter: text.lm2:9851](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-9851)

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

**Call shape [`lmx_ea_iswcntrl`](../text.lm2#L9875):**

```lm2
text\unicode\ea_libc\lmx_ea_iswcntrl(input_codepoint)
```

**C implementation:** [iswcntrl.c:3 (iswcntrl)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fwchar%2Fiswcntrl.c&lang=en#line-3)

Source: [lmx_ea_libc.h:85](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=en#line-85) · [LMX adapter: text.lm2:9851](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-9851)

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

**Call shape [`lmx_ea_iswdigit`](../text.lm2#L9881):**

```lm2
text\unicode\ea_libc\lmx_ea_iswdigit(input_codepoint)
```

**C implementation:** [iswdigit.c:3 (iswdigit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fwchar%2Fiswdigit.c&lang=en#line-3)

Source: [lmx_ea_libc.h:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=en#line-86) · [LMX adapter: text.lm2:9851](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-9851)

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

**Call shape [`lmx_ea_iswgraph`](../text.lm2#L9887):**

```lm2
text\unicode\ea_libc\lmx_ea_iswgraph(input_codepoint)
```

**C implementation:** [iswgraph.c:3 (iswgraph)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fwchar%2Fiswgraph.c&lang=en#line-3)

Source: [lmx_ea_libc.h:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=en#line-87) · [LMX adapter: text.lm2:9851](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-9851)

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

**Call shape [`lmx_ea_iswlower`](../text.lm2#L9893):**

```lm2
text\unicode\ea_libc\lmx_ea_iswlower(input_codepoint)
```

**C implementation:** [iswlower.c:3 (iswlower)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fwchar%2Fiswlower.c&lang=en#line-3)

Source: [lmx_ea_libc.h:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=en#line-88) · [LMX adapter: text.lm2:9851](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-9851)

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

**Call shape [`lmx_ea_iswprint`](../text.lm2#L9899):**

```lm2
text\unicode\ea_libc\lmx_ea_iswprint(input_codepoint)
```

**C implementation:** [iswprint.c:10 (iswprint)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fwchar%2Fiswprint.c&lang=en#line-10)

Source: [lmx_ea_libc.h:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=en#line-89) · [LMX adapter: text.lm2:9851](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-9851)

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

**Call shape [`lmx_ea_iswpunct`](../text.lm2#L9905):**

```lm2
text\unicode\ea_libc\lmx_ea_iswpunct(input_codepoint)
```

**C implementation:** [iswpunct.c:7 (iswpunct)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fwchar%2Fiswpunct.c&lang=en#line-7)

Source: [lmx_ea_libc.h:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=en#line-90) · [LMX adapter: text.lm2:9851](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-9851)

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

**Call shape [`lmx_ea_iswspace`](../text.lm2#L9911):**

```lm2
text\unicode\ea_libc\lmx_ea_iswspace(input_codepoint)
```

**C implementation:** [iswspace.c:8 (iswspace)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fwchar%2Fiswspace.c&lang=en#line-8)

Source: [lmx_ea_libc.h:91](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=en#line-91) · [LMX adapter: text.lm2:9851](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-9851)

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

**Call shape [`lmx_ea_iswupper`](../text.lm2#L9917):**

```lm2
text\unicode\ea_libc\lmx_ea_iswupper(input_codepoint)
```

**C implementation:** [iswupper.c:3 (iswupper)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fwchar%2Fiswupper.c&lang=en#line-3)

Source: [lmx_ea_libc.h:92](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=en#line-92) · [LMX adapter: text.lm2:9851](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-9851)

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

**Call shape [`lmx_ea_iswxdigit`](../text.lm2#L9923):**

```lm2
text\unicode\ea_libc\lmx_ea_iswxdigit(input_codepoint)
```

**C implementation:** [iswxdigit.c:3 (iswxdigit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fwchar%2Fiswxdigit.c&lang=en#line-3)

Source: [lmx_ea_libc.h:93](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=en#line-93) · [LMX adapter: text.lm2:9851](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-9851)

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

**Call shape [`lmx_ea_isxdigit`](../text.lm2#L1512):**

```lm2
text\ea_libc\lmx_ea_isxdigit(input_ch)
```

**C implementation:** [isxdigit.c:5 (isxdigit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fctype%2Fisxdigit.c&lang=en#line-5)

Source: [lmx_ea_libc.h:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=en#line-30) · [LMX adapter: text.lm2:1447](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1447)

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

**Call shape [`lmx_ea_labs`](../math.lm2#L1376):**

```lm2
math.ea_libc\lmx_ea_labs(input_value)
```

**C implementation:** [labs.c:32 (labs)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstdlib%2Flabs.c&lang=en#line-32)

Source: [lmx_ea_libc.h:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=en#line-65) · [LMX adapter: math.lm2:1371](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1371)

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

**Call shape [`lmx_ea_ldiv`](../math.lm2#L1367):**

```lm2
math.ea_libc\lmx_ea_ldiv(input_a input_b)
```

**C implementation:** [ldiv.c:35 (ldiv)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstdlib%2Fldiv.c&lang=en#line-35)

Source: [lmx_ea_libc.h:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=en#line-69) · [LMX adapter: math.lm2:1361](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1361)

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

**Call shape [`lmx_ea_llabs`](../math.lm2#L1405):**

```lm2
math.ea_libc\lmx_ea_llabs(input_value)
```

**C implementation:** [llabs.c:29 (llabs)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstdlib%2Fllabs.c&lang=en#line-29)

Source: [lmx_ea_libc.h:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=en#line-66) · [LMX adapter: math.lm2:1400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1400)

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

**Call shape [`lmx_ea_lldiv`](../math.lm2#L1396):**

```lm2
math.ea_libc\lmx_ea_lldiv(input_a input_b)
```

**C implementation:** [lldiv.c:30 (lldiv)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstdlib%2Flldiv.c&lang=en#line-30)

Source: [lmx_ea_libc.h:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=en#line-70) · [LMX adapter: math.lm2:1390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-1390)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_3b3ba37911e6f72b"></a>
## `lmx_ea_memchr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `src` | `const: @` | Input memory region searched for a matching byte. † |
| `value` | `int` | Byte value to locate, obtained by unsigned-character conversion. † |
| `n` | `size_t` | Number of bytes to inspect, copy, move or fill. † |

**LMX result type:** `@`.

```c
void * lmx_ea_memchr ( const void * src , int value , size_t n )
```

**Native result:** `void *`.

**Call shape [`lmx_ea_memchr`](../os.lm2#L4738):**

```lm2
os\memory\ea_libc\lmx_ea_memchr(input_src input_value input_n)
```

**C implementation:** [memchr.c:13 (memchr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fmemchr.c&lang=en#line-13)

Source: [lmx_ea_libc.h:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=en#line-38) · [LMX adapter: os.lm2:4729](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4729)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_e3d3c92578b9a147"></a>
## `lmx_ea_memcmp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @` | One of the two memory regions compared lexicographically as unsigned bytes. † |
| `b` | `const: @` | One of the two memory regions compared lexicographically as unsigned bytes. † |
| `n` | `size_t` | Number of bytes to inspect, copy, move or fill. † |

**LMX result type:** `int`.

```c
int lmx_ea_memcmp ( const void * a , const void * b , size_t n )
```

**Native result:** `int`.

**Call shape [`lmx_ea_memcmp`](../os.lm2#L4724):**

```lm2
os\memory\ea_libc\lmx_ea_memcmp(input_a input_b input_n)
```

**C implementation:** [memcmp.c:3 (memcmp)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fmemcmp.c&lang=en#line-3)

Source: [lmx_ea_libc.h:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=en#line-37) · [LMX adapter: os.lm2:4716](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4716)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_195a6386dbe920a8"></a>
## `lmx_ea_memcpy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dst` | `@` | Destination storage for the operation result. † |
| `src` | `const: @` | Source data used by the operation. † |
| `n` | `size_t` | Number of bytes to inspect, copy, move or fill. † |

**LMX result type:** `@`.

```c
void * lmx_ea_memcpy ( void * dst , const void * src , size_t n )
```

**Native result:** `void *`.

**Call shape [`lmx_ea_memcpy`](../os.lm2#L4775):**

```lm2
os\memory\ea_libc\lmx_ea_memcpy(input_dst input_src input_n)
```

**C implementation:** [memcpy.c:49 (memcpy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fmemcpy.c&lang=en#line-49)

Source: [lmx_ea_libc.h:34](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=en#line-34) · [LMX adapter: os.lm2:4766](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4766)

**Further reading:** [DevDocs: memcpy (related C operation)](https://devdocs.io/c/string/byte/memcpy) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_7d3aad6999a6938d"></a>
## `lmx_ea_memmem`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hay` | `const: @` | Bounded byte sequence in which the needle is sought. † |
| `hay_n` | `size_t` | Length of the searched memory region in bytes. † |
| `needle` | `const: @` | Byte pattern to locate within the searched memory. † |
| `needle_n` | `size_t` | Byte length of the searched-for pattern. † |

**LMX result type:** `@`.

```c
void * lmx_ea_memmem ( const void * hay , size_t hay_n , const void * needle , size_t needle_n )
```

**Native result:** `void *`.

**Call shape [`lmx_ea_memmem`](../os.lm2#L4761):**

```lm2
os\memory\ea_libc\lmx_ea_memmem(input_hay input_hay_n input_needle input_needle_n)
```

**C implementation:** [memmem.c:34 (memmem)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fmemmem.c&lang=en#line-34)

Source: [lmx_ea_libc.h:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=en#line-40) · [LMX adapter: os.lm2:4750](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4750)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_a801a34c83a6bb99"></a>
## `lmx_ea_memmove`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dst` | `@` | Destination storage for the operation result. † |
| `src` | `const: @` | Source data used by the operation. † |
| `n` | `size_t` | Number of bytes to inspect, copy, move or fill. † |

**LMX result type:** `@`.

```c
void * lmx_ea_memmove ( void * dst , const void * src , size_t n )
```

**Native result:** `void *`.

**Call shape [`lmx_ea_memmove`](../os.lm2#L4782):**

```lm2
os\memory\ea_libc\lmx_ea_memmove(input_dst input_src input_n)
```

**C implementation:** [memmove.c:3 (memmove)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fmemmove.c&lang=en#line-3)

Source: [lmx_ea_libc.h:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=en#line-35) · [LMX adapter: os.lm2:4766](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4766)

**Further reading:** [DevDocs: memmove (related C operation)](https://devdocs.io/c/string/byte/memmove) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_9aec3123261ce331"></a>
## `lmx_ea_memrchr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `src` | `const: @` | Input memory region searched for a matching byte. † |
| `value` | `int` | Byte value to locate, obtained by unsigned-character conversion. † |
| `n` | `size_t` | Number of bytes to inspect, copy, move or fill. † |

**LMX result type:** `@`.

```c
void * lmx_ea_memrchr ( const void * src , int value , size_t n )
```

**Native result:** `void *`.

**Call shape [`lmx_ea_memrchr`](../os.lm2#L4745):**

```lm2
os\memory\ea_libc\lmx_ea_memrchr(input_src input_value input_n)
```

**C implementation:** [memrchr.c:7 (__memrchr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fmemrchr.c&lang=en#line-7)

Source: [lmx_ea_libc.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=en#line-39) · [LMX adapter: os.lm2:4729](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4729)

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

**Call shape [`lmx_ea_memset`](../os.lm2#L4796):**

```lm2
os\memory\ea_libc\lmx_ea_memset(input_dst input_value input_n)
```

**C implementation:** [memset.c:7 (memset)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fmemset.c&lang=en#line-7)

Source: [lmx_ea_libc.h:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=en#line-36) · [LMX adapter: os.lm2:4787](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4787)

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

**Call shape [`lmx_ea_qsort`](../seq.lm2#L2355):**

```lm2
seq\ea_libc\lmx_ea_qsort(input_base input_count input_size input_compare)
```

**C implementation:** [qsort.c:255 (qsort)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstdlib%2Fqsort.c&lang=en#line-255)

Source: [lmx_ea_libc.h:60](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=en#line-60) · [LMX adapter: seq.lm2:2345](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2345)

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

**Call shape [`lmx_ea_qsort_r`](../seq.lm2#L2389):**

```lm2
seq\ea_libc\lmx_ea_qsort_r(input_base input_count input_size input_context input_compare)
```

Source: [lmx_ea_libc.h:61](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=en#line-61) · [LMX adapter: seq.lm2:2377](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2377)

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

**Call shape [`lmx_ea_rand`](../random.lm2#L291):**

```lm2
random\ea_libc\lmx_ea_rand()
```

**C implementation:** [rand.c:85 (rand)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstdlib%2Frand.c&lang=en#line-85)

Source: [lmx_ea_libc.h:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=en#line-74) · [LMX adapter: random.lm2:286](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-286)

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

**Call shape [`lmx_ea_rand_r`](../random.lm2#L301):**

```lm2
random\ea_libc\lmx_ea_rand_r(input_state)
```

**C implementation:** [rand.c:76 (rand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstdlib%2Frand.c&lang=en#line-76)

Source: [lmx_ea_libc.h:75](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=en#line-75) · [LMX adapter: random.lm2:296](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-296)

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

**Call shape [`lmx_ea_srand`](../random.lm2#L310):**

```lm2
random\ea_libc\lmx_ea_srand(input_seed)
```

**C implementation:** [rand.c:90 (srand)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstdlib%2Frand.c&lang=en#line-90)

Source: [lmx_ea_libc.h:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=en#line-76) · [LMX adapter: random.lm2:306](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-306)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_3a6fd19398f31ffe"></a>
## `lmx_ea_strchr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const: @char` | Zero-terminated source text to inspect, search or copy. † |
| `c` | `int` | Character value whose first or last occurrence is requested. † |

**LMX result type:** `@char`.

```c
char * lmx_ea_strchr ( const char * s , int c )
```

**Native result:** `char *`.

**Call shape [`lmx_ea_strchr`](../text.lm2#L1564):**

```lm2
text\ea_libc\lmx_ea_strchr(input_s input_c)
```

**C implementation:** [strchr.c:7 (strchr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fstrchr.c&lang=en#line-7)

Source: [lmx_ea_libc.h:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=en#line-46) · [LMX adapter: text.lm2:1557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1557)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_0d5d07337858b7a6"></a>
## `lmx_ea_strchrnul`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const: @char` | Zero-terminated source text to inspect, search or copy. † |
| `c` | `int` | Character value whose first or last occurrence is requested. † |

**LMX result type:** `@char`.

```c
char * lmx_ea_strchrnul ( const char * s , int c )
```

**Native result:** `char *`.

**Call shape [`lmx_ea_strchrnul`](../text.lm2#L1570):**

```lm2
text\ea_libc\lmx_ea_strchrnul(input_s input_c)
```

**C implementation:** [strchrnul.c:13 (__strchrnul)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fstrchrnul.c&lang=en#line-13)

Source: [lmx_ea_libc.h:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=en#line-47) · [LMX adapter: text.lm2:1557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1557)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_f16b3223a7de23a8"></a>
## `lmx_ea_strcmp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @char` | One of the two zero-terminated strings compared for ordering. † |
| `b` | `const: @char` | One of the two zero-terminated strings compared for ordering. † |

**LMX result type:** `int`.

```c
int lmx_ea_strcmp ( const char * a , const char * b )
```

**Native result:** `int`.

**Call shape [`lmx_ea_strcmp`](../text.lm2#L1378):**

```lm2
text\ea_libc\lmx_ea_strcmp(input_a input_b)
```

**C implementation:** [strcmp.c:12 (strcmp)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fstrcmp.c&lang=en#line-12)

Source: [lmx_ea_libc.h:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=en#line-43) · [LMX adapter: text.lm2:1372](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1372)

**Further reading:** [DevDocs: strcmp (related C operation)](https://devdocs.io/c/string/byte/strcmp) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_b424c41a817776bd"></a>
## `lmx_ea_strcoll`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @char` | One of the two zero-terminated strings compared for ordering. † |
| `b` | `const: @char` | One of the two zero-terminated strings compared for ordering. † |

**LMX result type:** `int`.

```c
int lmx_ea_strcoll ( const char * a , const char * b )
```

**Native result:** `int`.

**Call shape [`lmx_ea_strcoll`](../text.lm2#L1384):**

```lm2
text\ea_libc\lmx_ea_strcoll(input_a input_b)
```

**C implementation:** [strcoll.c:3 (strcoll)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fstrcoll.c&lang=en#line-3)

Source: [lmx_ea_libc.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=en#line-45) · [LMX adapter: text.lm2:1372](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1372)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_4b4594aaf822e48b"></a>
## `lmx_ea_strcspn`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const: @char` | Zero-terminated source text to inspect, search or copy. † |
| `reject` | `const: @char` | Set of characters defining the rejected or accepted portion of the scan. † |

**LMX result type:** `size_t`.

```c
size_t lmx_ea_strcspn ( const char * s , const char * reject )
```

**Native result:** `size_t`.

**Call shape [`lmx_ea_strcspn`](../text.lm2#L1424):**

```lm2
text\ea_libc\lmx_ea_strcspn(input_s input_reject)
```

**C implementation:** [strcspn.c:8 (strcspn)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fstrcspn.c&lang=en#line-8)

Source: [lmx_ea_libc.h:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=en#line-52) · [LMX adapter: text.lm2:1418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1418)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)

<a id="scenario-more_systems_ea_overlap_move"></a>
**Remove a prefix using overlapping memory ranges**

Find the colon in “prefix:value” and move the value to the beginning. memmove handles overlapping source and destination ranges.

```lm3
include: "../bindings/os.lm2"
include: "../bindings/text.lm2"
include: "../bindings/standard.lm2"

MoreSystemsEaOverlapMove:
    return: int
    run:
        []char: buffer := "prefix:value"
        size_t: prefix := text\ea_libc\lmx_ea_strcspn(@buffer[0] ":")
        Standard\assert(prefix = 6)
        size_t: remaining := text\ea_libc\lmx_ea_strlen(@buffer[0]) - prefix
        Standard\assert(os\memory\ea_libc\lmx_ea_memmove(@buffer[0] @buffer[prefix + 1] remaining) = @buffer[0])
        Standard\assert(text\ea_libc\lmx_ea_strlen(@buffer[0]) = 5 && Standard\strcmp(@buffer[0] "value") = 0)
        Standard\puts("overlapping move: prefix:value -> value")
        return: 0
```

The result is “value”, five bytes long. Move the terminating zero byte together with the content.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_ea_overlap_move.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_ea_overlap_move.lm3&lang=en&ref=main#line-1)


<a id="method-capi_4c096699a7ad0c90"></a>
## `lmx_ea_strdup`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const: @char` | Zero-terminated source text to inspect, search or copy. † |

**LMX result type:** `@char`.

```c
char * lmx_ea_strdup ( const char * s )
```

**Native result:** `char *`.

**Call shape [`lmx_ea_strdup`](../text.lm2#L1433):**

```lm2
text\ea_libc\lmx_ea_strdup(input_s)
```

**C implementation:** [strdup.c:42 (strdup)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fstrdup.c&lang=en#line-42)

Source: [lmx_ea_libc.h:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=en#line-56) · [LMX adapter: text.lm2:1428](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1428)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_0dafa6ac0fc5efb1"></a>
## `lmx_ea_strlen`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const: @char` | Zero-terminated source text to inspect, search or copy. † |

**LMX result type:** `size_t`.

```c
size_t lmx_ea_strlen ( const char * s )
```

**Native result:** `size_t`.

**Call shape [`lmx_ea_strlen`](../text.lm2#L1442):**

```lm2
text\ea_libc\lmx_ea_strlen(input_s)
```

**C implementation:** [strlen.c:77 (strlen)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fstrlen.c&lang=en#line-77)

Source: [lmx_ea_libc.h:41](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=en#line-41) · [LMX adapter: text.lm2:1437](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1437)

**Further reading:** [DevDocs: strlen (related C operation)](https://devdocs.io/c/string/byte/strlen) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_893acb003324ce93"></a>
## `lmx_ea_strncmp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @char` | One of the two zero-terminated strings compared for ordering. † |
| `b` | `const: @char` | One of the two zero-terminated strings compared for ordering. † |
| `n` | `size_t` | Maximum number of character bytes to compare. † |

**LMX result type:** `int`.

```c
int lmx_ea_strncmp ( const char * a , const char * b , size_t n )
```

**Native result:** `int`.

**Call shape [`lmx_ea_strncmp`](../text.lm2#L1540):**

```lm2
text\ea_libc\lmx_ea_strncmp(input_a input_b input_n)
```

**C implementation:** [strncmp.c:12 (strncmp)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fstrncmp.c&lang=en#line-12)

Source: [lmx_ea_libc.h:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=en#line-44) · [LMX adapter: text.lm2:1532](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1532)

**Further reading:** [DevDocs: strncmp (related C operation)](https://devdocs.io/c/string/byte/strncmp) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_af70e9b7496fadeb"></a>
## `lmx_ea_strndup`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const: @char` | Zero-terminated source text to inspect, search or copy. † |
| `n` | `size_t` | Maximum number of source bytes copied before appending a terminating zero. † |

**LMX result type:** `@char`.

```c
char * lmx_ea_strndup ( const char * s , size_t n )
```

**Native result:** `char *`.

**Call shape [`lmx_ea_strndup`](../text.lm2#L1626):**

```lm2
text\ea_libc\lmx_ea_strndup(input_s input_n)
```

**C implementation:** [strndup.c:41 (strndup)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fstrndup.c&lang=en#line-41)

Source: [lmx_ea_libc.h:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=en#line-57) · [LMX adapter: text.lm2:1619](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1619)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_b65c4b69b25773d0"></a>
## `lmx_ea_strnlen`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const: @char` | Zero-terminated source text to inspect, search or copy. † |
| `max_n` | `size_t` | Maximum number of bytes inspected while measuring string length. † |

**LMX result type:** `size_t`.

```c
size_t lmx_ea_strnlen ( const char * s , size_t max_n )
```

**Native result:** `size_t`.

**Call shape [`lmx_ea_strnlen`](../text.lm2#L1615):**

```lm2
text\ea_libc\lmx_ea_strnlen(input_s input_max_n)
```

**C implementation:** [strnlen.c:21 (strnlen)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fstrnlen.c&lang=en#line-21)

Source: [lmx_ea_libc.h:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=en#line-42) · [LMX adapter: text.lm2:1608](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1608)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_b87fbb57672d5fc6"></a>
## `lmx_ea_strnstr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const: @char` | Zero-terminated source text to inspect, search or copy. † |
| `needle` | `const: @char` | Zero-terminated substring sought within the input string. † |
| `n` | `size_t` | Maximum number of input bytes searched for the substring. † |

**LMX result type:** `@char`.

```c
char * lmx_ea_strnstr ( const char * s , const char * needle , size_t n )
```

**Native result:** `char *`.

**Call shape [`lmx_ea_strnstr`](../text.lm2#L1552):**

```lm2
text\ea_libc\lmx_ea_strnstr(input_s input_needle input_n)
```

**C implementation:** [strnstr.c:48 (strnstr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fstrnstr.c&lang=en#line-48)

Source: [lmx_ea_libc.h:50](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=en#line-50) · [LMX adapter: text.lm2:1544](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1544)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_a052a2f5cfd18d9c"></a>
## `lmx_ea_strpbrk`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const: @char` | Zero-terminated source text to inspect, search or copy. † |
| `accept` | `const: @char` | Set of characters defining the rejected or accepted portion of the scan. † |

**LMX result type:** `@char`.

```c
char * lmx_ea_strpbrk ( const char * s , const char * accept )
```

**Native result:** `char *`.

**Call shape [`lmx_ea_strpbrk`](../text.lm2#L1394):**

```lm2
text\ea_libc\lmx_ea_strpbrk(input_s input_accept)
```

**C implementation:** [strpbrk.c:3 (strpbrk)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fstrpbrk.c&lang=en#line-3)

Source: [lmx_ea_libc.h:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=en#line-53) · [LMX adapter: text.lm2:1388](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1388)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_fe23867f572ba5f5"></a>
## `lmx_ea_strrchr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const: @char` | Zero-terminated source text to inspect, search or copy. † |
| `c` | `int` | Character value whose first or last occurrence is requested. † |

**LMX result type:** `@char`.

```c
char * lmx_ea_strrchr ( const char * s , int c )
```

**Native result:** `char *`.

**Call shape [`lmx_ea_strrchr`](../text.lm2#L1576):**

```lm2
text\ea_libc\lmx_ea_strrchr(input_s input_c)
```

**C implementation:** [strrchr.c:7 (strrchr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fstrrchr.c&lang=en#line-7)

Source: [lmx_ea_libc.h:48](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=en#line-48) · [LMX adapter: text.lm2:1557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1557)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_4727878fa1459595"></a>
## `lmx_ea_strspn`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const: @char` | Zero-terminated source text to inspect, search or copy. † |
| `accept` | `const: @char` | Set of characters defining the rejected or accepted portion of the scan. † |

**LMX result type:** `size_t`.

```c
size_t lmx_ea_strspn ( const char * s , const char * accept )
```

**Native result:** `size_t`.

**Call shape [`lmx_ea_strspn`](../text.lm2#L1404):**

```lm2
text\ea_libc\lmx_ea_strspn(input_s input_accept)
```

**C implementation:** [strspn.c:7 (strspn)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fstrspn.c&lang=en#line-7)

Source: [lmx_ea_libc.h:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=en#line-51) · [LMX adapter: text.lm2:1398](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1398)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_aed8f20708db2b49"></a>
## `lmx_ea_strstr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const: @char` | Zero-terminated source text to inspect, search or copy. † |
| `needle` | `const: @char` | Zero-terminated substring sought within the input string. † |

**LMX result type:** `@char`.

```c
char * lmx_ea_strstr ( const char * s , const char * needle )
```

**Native result:** `char *`.

**Call shape [`lmx_ea_strstr`](../text.lm2#L1414):**

```lm2
text\ea_libc\lmx_ea_strstr(input_s input_needle)
```

**C implementation:** [strstr.c:38 (strstr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fstrstr.c&lang=en#line-38)

Source: [lmx_ea_libc.h:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=en#line-49) · [LMX adapter: text.lm2:1408](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1408)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_c386dfe19cc64895"></a>
## `lmx_ea_strtok`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `@char` | Mutable text to tokenize, or null to continue the previous scan. † |
| `delimiters` | `const: @char` | Set of delimiter characters separating tokens. † |

**LMX result type:** `@char`.

```c
char * lmx_ea_strtok ( char * s , const char * delimiters )
```

**Native result:** `char *`.

**Call shape [`lmx_ea_strtok`](../text.lm2#L1638):**

```lm2
text\ea_libc\lmx_ea_strtok(input_s input_delimiters)
```

**C implementation:** [strtok.c:103 (strtok)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fstrtok.c&lang=en#line-103)

Source: [lmx_ea_libc.h:54](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=en#line-54) · [LMX adapter: text.lm2:1631](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1631)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_c9c6d0a2e021197d"></a>
## `lmx_ea_strtok_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `@char` | Mutable text to tokenize, or null to continue the previous scan. † |
| `delimiters` | `const: @char` | Set of delimiter characters separating tokens. † |
| `state` | `@@char` | In/out scan position retained between tokenization calls. † |

**LMX result type:** `@char`.

```c
char * lmx_ea_strtok_r ( char * s , const char * delimiters , char * * state )
```

**Native result:** `char *`.

**Call shape [`lmx_ea_strtok_r`](../text.lm2#L1652):**

```lm2
text\ea_libc\lmx_ea_strtok_r(input_s input_delimiters input_state)
```

**C implementation:** [strtok.c:43 (__strtok_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fstrtok.c&lang=en#line-43)

Source: [lmx_ea_libc.h:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=en#line-55) · [LMX adapter: text.lm2:1643](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1643)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_200a47fe616baea8"></a>
## `lmx_ea_strtoll`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const: @char` | Textual integer representation to parse. † |
| `end` | `@@char` | Receives a pointer to the first character not consumed by number parsing. † |
| `base` | `int` | Numeral radix from 2 to 36, or zero for prefix-based automatic detection. † |

**LMX result type:** `longlong`.

```c
long long lmx_ea_strtoll ( const char * s , char * * end , int base )
```

**Native result:** `long long`.

**Call shape [`lmx_ea_strtoll`](../text.lm2#L1590):**

```lm2
text\ea_libc\lmx_ea_strtoll(input_s input_end input_base)
```

**C implementation:** [strtoll.c:43 (strtoll)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstdlib%2Fstrtoll.c&lang=en#line-43)

Source: [lmx_ea_libc.h:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=en#line-72) · [LMX adapter: text.lm2:1581](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1581)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_6d1f6cefc50d5e7f"></a>
## `lmx_ea_strtoull`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const: @char` | Textual integer representation to parse. † |
| `end` | `@@char` | Receives a pointer to the first character not consumed by number parsing. † |
| `base` | `int` | Numeral radix from 2 to 36, or zero for prefix-based automatic detection. † |

**LMX result type:** `ulonglong`.

```c
unsigned long long lmx_ea_strtoull ( const char * s , char * * end , int base )
```

**Native result:** `unsigned long long`.

**Call shape [`lmx_ea_strtoull`](../text.lm2#L1603):**

```lm2
text\ea_libc\lmx_ea_strtoull(input_s input_end input_base)
```

**C implementation:** [strtoull.c:44 (strtoull)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstdlib%2Fstrtoull.c&lang=en#line-44)

Source: [lmx_ea_libc.h:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=en#line-73) · [LMX adapter: text.lm2:1594](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1594)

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

**Call shape [`lmx_ea_toascii`](../text.lm2#L1517):**

```lm2
text\ea_libc\lmx_ea_toascii(input_ch)
```

**C implementation:** [toascii.c:5 (toascii)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fctype%2Ftoascii.c&lang=en#line-5)

Source: [lmx_ea_libc.h:31](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=en#line-31) · [LMX adapter: text.lm2:1447](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1447)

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

**Call shape [`lmx_ea_tolower`](../text.lm2#L1522):**

```lm2
text\ea_libc\lmx_ea_tolower(input_ch)
```

**C implementation:** [tolower.c:5 (tolower)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fctype%2Ftolower.c&lang=en#line-5)

Source: [lmx_ea_libc.h:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=en#line-32) · [LMX adapter: text.lm2:1447](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1447)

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

**Call shape [`lmx_ea_toupper`](../text.lm2#L1527):**

```lm2
text\ea_libc\lmx_ea_toupper(input_ch)
```

**C implementation:** [toupper.c:5 (toupper)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fctype%2Ftoupper.c&lang=en#line-5)

Source: [lmx_ea_libc.h:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=en#line-33) · [LMX adapter: text.lm2:1447](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-1447)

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

**Call shape [`lmx_ea_towlower`](../text.lm2#L9841):**

```lm2
text\unicode\ea_libc\lmx_ea_towlower(input_codepoint)
```

**C implementation:** [towlower.c:4 (towlower)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fwchar%2Ftowlower.c&lang=en#line-4)

Source: [lmx_ea_libc.h:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=en#line-94) · [LMX adapter: text.lm2:9835](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-9835)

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

**Call shape [`lmx_ea_towupper`](../text.lm2#L9847):**

```lm2
text\unicode\ea_libc\lmx_ea_towupper(input_codepoint)
```

**C implementation:** [towupper.c:4 (towupper)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fwchar%2Ftowupper.c&lang=en#line-4)

Source: [lmx_ea_libc.h:95](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=en#line-95) · [LMX adapter: text.lm2:9835](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-9835)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_6afd8f3ab868a826"></a>
## `lmx_ea_wcswidth`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `text` | `const: @lmx_ea_wchar_t` | Wide-character text whose terminal display width is measured. † |
| `count` | `size_t` | Maximum number of wide-character elements inspected. † |

**LMX result type:** `int`.

```c
int lmx_ea_wcswidth ( const lmx_ea_wchar_t * text , size_t count )
```

**Native result:** `int`.

**Call shape [`lmx_ea_wcswidth`](../text.lm2#L9935):**

```lm2
text\unicode\ea_libc\lmx_ea_wcswidth(input_text input_count)
```

**C implementation:** [wcswidth.c:3 (wcswidth)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fwchar%2Fwcswidth.c&lang=en#line-3)

Source: [lmx_ea_libc.h:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=en#line-97) · [LMX adapter: text.lm2:9928](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-9928)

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

**Call shape [`lmx_ea_wcwidth`](../text.lm2#L9818):**

```lm2
text\unicode\ea_libc\lmx_ea_wcwidth(input_codepoint)
```

**C implementation:** [wcwidth.c:14 (wcwidth)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fwchar%2Fwcwidth.c&lang=en#line-14)

Source: [lmx_ea_libc.h:96](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=en#line-96) · [LMX adapter: text.lm2:9812](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-9812)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)
